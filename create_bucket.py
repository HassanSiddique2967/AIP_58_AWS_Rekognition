import boto3

# ---- Configuration ----
bucket_name = "rekognition-labels-demo-bucket"  # must be globally unique
region = "us-east-1"

# Create S3 client
s3 = boto3.client("s3", region_name=region)

try:
    if region == "us-east-1":
        s3.create_bucket(Bucket=bucket_name)
    else:
        s3.create_bucket(
            Bucket=bucket_name,
            CreateBucketConfiguration={"LocationConstraint": region}
        )
    print(f"Bucket '{bucket_name}' created in {region}")
except s3.exceptions.BucketAlreadyOwnedByYou:
    print(f"Bucket '{bucket_name}' already exists and is owned by you.")
except Exception as e:
    print(f"Error creating bucket: {e}")
