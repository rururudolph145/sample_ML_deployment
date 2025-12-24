"""
S3 utilities for downloading and uploading models.
"""
import os
import sys
from pathlib import Path

import boto3
import botocore

sys.path.insert(0, str(Path(__file__).parent.parent))

from shared.config import (
    AWS_BUCKET_NAME,
    AWS_REGION,
    LOCAL_MODEL_PATH,
    S3_MODEL_PREFIX
)


def download_s3_folder(bucket_name, region_name, s3_folder, local_dir):
    """
    Download model files from S3 using a manifest file.

    This approach doesn't require s3:ListBucket permission.

    Args:
        bucket_name (str): S3 bucket name
        region_name (str): AWS region
        s3_folder (str): S3 folder prefix
        local_dir (str or Path): Local directory to save to
    """
    my_config = botocore.config.Config(region_name=region_name)
    client = boto3.client('s3', config=my_config)

    print(f"Downloading from s3://{bucket_name}/{s3_folder} to {local_dir}")
    print("Note: Using manifest-based download (no ListBucket required)")

    # Create local directory
    os.makedirs(local_dir, exist_ok=True)

    # Step 1: Download the manifest file
    manifest_s3_key = f"{s3_folder}/files.txt"
    manifest_local_path = os.path.join(local_dir, "files.txt")

    try:
        print(f"\n1. Downloading manifest: {manifest_s3_key}")
        client.download_file(bucket_name, manifest_s3_key, manifest_local_path)
        print("   Manifest downloaded")
    except botocore.exceptions.ClientError as e:
        error_code = e.response['Error']['Code']
        if error_code == "404":
            print(f"   Manifest file not found at {manifest_s3_key}")
            print("   Please ensure the model was uploaded with the manifest file.")
            raise FileNotFoundError(f"Manifest file not found: {manifest_s3_key}")
        else:
            raise

    # Step 2: Read the manifest to get list of files
    with open(manifest_local_path, 'r') as f:
        files_to_download = [line.strip() for line in f if line.strip()]

    print(f"\n2. Found {len(files_to_download)} files in manifest")

    # Step 3: Download each file
    print("\n3. Downloading files:")
    downloaded_count = 0
    failed_files = []

    for relative_path in files_to_download:
        s3_key = f"{s3_folder}/{relative_path}"
        local_file_path = os.path.join(local_dir, relative_path)

        # Create subdirectories if needed
        os.makedirs(os.path.dirname(local_file_path), exist_ok=True)

        try:
            print(f"   Downloading {relative_path}...")
            client.download_file(bucket_name, s3_key, local_file_path)
            downloaded_count += 1
        except botocore.exceptions.ClientError as e:
            error_code = e.response['Error']['Code']
            if error_code == "404":
                print(f"   File not found: {s3_key} (skipping)")
                failed_files.append(relative_path)
            else:
                print(f"   Error downloading {s3_key}: {e}")
                failed_files.append(relative_path)

    # Step 4: Clean up manifest file
    os.remove(manifest_local_path)

    # Summary
    print(f"\n{'=' * 50}")
    print("Download complete!")
    print(f"  Successfully downloaded: {downloaded_count}/{len(files_to_download)} files")
    if failed_files:
        print(f"  Failed to download: {len(failed_files)} files")
        for failed in failed_files:
            print(f"    - {failed}")
    print("=" * 50)


def main():
    """Download model from S3."""
    print("=" * 50)
    print("Downloading model from S3")
    print("=" * 50)

    LOCAL_MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)

    download_s3_folder(
        AWS_BUCKET_NAME,
        AWS_REGION,
        s3_folder=S3_MODEL_PREFIX,
        local_dir=str(LOCAL_MODEL_PATH)
    )

    print("\nModel downloaded successfully!")


if __name__ == "__main__":
    main()
