import boto3
import logging
from pathlib import Path
from botocore.exceptions import ClientError

logger = logging.getLogger(__name__)


def create_s3_client():
    """
    Creates and returns an Amazon S3 client.
    """
    return boto3.client("s3")


def upload_file(s3_client, bucket_name, file_path):
    """
    Uploads a single file to an S3 bucket.
    """

    try:
        s3_client.upload_file(
            Filename=str(file_path),
            Bucket=bucket_name,
            Key=file_path.name
        )

        logger.info(f"Uploaded: {file_path.name}")

    except ClientError as e:
        logger.error(f"Failed to upload '{file_path.name}': {e}")
        raise


def upload_directory(s3_client, bucket_name, backup_directory):
    """
    Uploads all files from the backup directory to S3.
    """

    backup_path = Path(backup_directory)

    if not backup_path.exists():
        raise FileNotFoundError(f"{backup_directory} does not exist.")

    if not backup_path.is_dir():
        raise NotADirectoryError(f"{backup_directory} is not a directory.")

    files = list(backup_path.iterdir())

    if not files:
        logger.warning("Backup directory is empty.")
        return

    for file in files:

        if file.is_file():
            upload_file(s3_client, bucket_name, file)

    logger.info("All files uploaded successfully.")