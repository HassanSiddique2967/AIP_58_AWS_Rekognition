import boto3
import os
from PIL import Image

# ---- Configuration ----
bucket_name = "rekognition-labels-demo-bucket"
region = "us-east-1"
local_folder = r"E:\Courses\AWS AI\AIP_58_Aws_Rekognition/images"  # change to your folder path

# Create S3 client
s3 = boto3.client("s3", region_name=region)

def is_image_valid(file_path):

    try:
        with Image.open(file_path) as img:
            img.verify()  # Verify integrity
        return True
    except Exception as e:
        print(f"Skipping '{file_path}': Corrupted or unreadable ({e})")
        return False

# Loop through all files in the folder
for filename in os.listdir(local_folder):
    if filename.lower().endswith((".jpg", ".jpeg", ".png")):
        file_path = os.path.join(local_folder, filename)

        if is_image_valid(file_path):
            key = f"images/{filename}"
            try:
                s3.upload_file(file_path, bucket_name, key)
                print(f"Uploaded {file_path} to s3://{bucket_name}/{key}")
            except Exception as e:
                print(f"Failed to upload {file_path}: {e}")
