AWS Rekognition Label Detection Project

This project demonstrates an end-to-end workflow for detecting and visualizing image labels using AWS Rekognition, S3, and Python.

Requirements
------------
- Python 3.x
- AWS CLI configured (`aws configure`)
- IAM permissions for S3 and Rekognition
- Python packages:
    pip install boto3 Pillow

Project Structure
-----------------

create_bucket.py        # Create an S3 bucket
delete_bucket.py        # Delete an S3 bucket
upload_images.py        # Upload images to S3 (with corruption check)
labels_detection.py     # Detect labels, save CSV/JSON, upload results
draw_labels.py          # Annotate images with bounding boxes
images/                 # Local images
csv_results/            # CSV label results
json_results/           # Full Rekognition JSON responses
labelled_images/        # Annotated images

Usage
-----
1. Run `create_bucket.py` to create a new S3 bucket (edit the bucket name if needed).
2. Place your images in the `images/` folder.
3. Run `upload_images.py` to upload images to S3. Only valid images are uploaded.
4. Run `labels_detection.py` to detect labels, save results locally (CSV/JSON), and upload results to S3.
5. Run `draw_labels.py` to annotate images with bounding boxes using the JSON results.
6. Run `delete_bucket.py` to delete the S3 bucket when finished (edit the bucket name if needed).

Notes
-----
- Rekognition bounding boxes are normalized (0–1); the scripts convert them to pixel coordinates.
- Only labels with detected instances will have boxes drawn.
- The S3 bucket name must be globally unique.

Outputs
-------
- `csv_results/labels.csv`: Summary of detected labels and confidence scores
- `json_results/*.json`: Full Rekognition responses
- `labelled_images/`: Annotated images with bounding boxes and label text
