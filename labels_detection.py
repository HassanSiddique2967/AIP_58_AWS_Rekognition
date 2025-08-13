import json
import csv
import boto3
import os

# ---- Configuration ----
bucket_name = "rekognition-labels-demo-bucket"
region = "us-east-1"

s3 = boto3.client("s3", region_name=region)

rekognition = boto3.client("rekognition", region_name=region)

# Create result folders if they don't exist
csv_folder = "csv_results"
json_folder = "json_results"
os.makedirs(csv_folder, exist_ok=True)
os.makedirs(json_folder, exist_ok=True)

# List objects in 'images/' folder
objects = s3.list_objects_v2(Bucket=bucket_name, Prefix="images/").get("Contents", [])

results = []

for obj in objects:
    key = obj["Key"]
    if key.endswith((".jpg", ".jpeg", ".png")):
        response = rekognition.detect_labels(
            Image={"S3Object": {"Bucket": bucket_name, "Name": key}},
        )
        
        for label in response["Labels"]:
            results.append({
                "Image": key,
                "Label": label["Name"],
                "Confidence": round(label["Confidence"], 2)
            })

        # Save full JSON for each image in json_results/
        json_filename = os.path.join(json_folder, f"{os.path.splitext(os.path.basename(key))[0]}_labels.json")
        with open(json_filename, "w") as jf:
            json.dump(response, jf, indent=2)

# Save CSV of labels in csv_results/
csv_path = os.path.join(csv_folder, "labels.csv")
with open(csv_path, "w", newline="") as csvfile:
    fieldnames = ["Image", "Label", "Confidence"]
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(results)

print(f"Labels saved to {csv_path} and JSON files saved in {json_folder}/")

# Upload results back to S3
s3.upload_file(csv_path, bucket_name, "results/labels.csv")

for obj in os.listdir(json_folder):
    if obj.endswith("_labels.json"):
        local_json_path = os.path.join(json_folder, obj)  # full local path
        s3.upload_file(local_json_path, bucket_name, f"results/{obj}")

print("✅ Results uploaded to S3 in 'results/' folder.")