import boto3

# ---- Configuration ----
bucket_name = "rekognition-labels-demo-bucket-12345"  # must be globally unique
region = "us-east-1"

# Create S3 client
s3 = boto3.client("s3", region_name=region)

# Delete the bucket
try:
    s3.delete_bucket(Bucket=bucket_name)
    print(f"Bucket '{bucket_name}' deleted.")
except Exception as e:
    print(f"Error deleting bucket: {e}")
