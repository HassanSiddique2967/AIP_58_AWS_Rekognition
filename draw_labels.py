import os
import json
from PIL import Image, ImageDraw, ImageFont

# Folders
images_folder = "images"
json_folder = "json_results"
output_folder = "labelled_images"

os.makedirs(output_folder, exist_ok=True)

# Optional: Try to load a nicer font if available, fallback to default
try:
    font = ImageFont.truetype("arial.ttf", 16)
except:
    font = ImageFont.load_default()

for json_file in os.listdir(json_folder):
    if json_file.endswith(".json"):
        json_path = os.path.join(json_folder, json_file)
        
        # Load Rekognition JSON
        with open(json_path, "r") as f:
            data = json.load(f)

        # Match image name
        image_name = json_file.replace("_labels.json", "")
        possible_extensions = [".jpg", ".jpeg", ".png"]
        image_path = None
        for ext in possible_extensions:
            test_path = os.path.join(images_folder, image_name + ext)
            if os.path.exists(test_path):
                image_path = test_path
                break

        if not image_path:
            print(f"Image for {json_file} not found in {images_folder}")
            continue

        # Open image
        img = Image.open(image_path).convert("RGB")
        draw = ImageDraw.Draw(img)
        img_width, img_height = img.size

        # Draw bounding boxes for all instances
        for label in data.get("Labels", []):
            label_name = label["Name"]
            for instance in label.get("Instances", []):
                box = instance.get("BoundingBox")
                if box:
                    left = box["Left"] * img_width
                    top = box["Top"] * img_height
                    width = box["Width"] * img_width
                    height = box["Height"] * img_height
                    right = left + width
                    bottom = top + height

                    # Draw rectangle
                    draw.rectangle([left, top, right, bottom], outline="red", width=3)
                    
                    # Draw label text
                    text = f"{label_name} ({instance['Confidence']:.1f}%)"
                    bbox = draw.textbbox((0, 0), text, font=font)
                    text_width = bbox[2] - bbox[0]
                    text_height = bbox[3] - bbox[1]
                    draw.rectangle(
                        [left, top - text_height - 4, left + text_width, top],
                        fill="red"
                    )
                    draw.text((left, top - text_height - 2), text, fill="white", font=font)

        # Save annotated image
        output_path = os.path.join(output_folder, os.path.basename(image_path))
        img.save(output_path)
        print(f"Saved labelled image: {output_path}")
