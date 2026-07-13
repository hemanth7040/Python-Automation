import logging

from logger import setup_logger
from s3_backup import create_s3_client, upload_directory

logger = logging.getLogger(__name__)

def main():
    setup_logger()

    try:
        client = create_s3_client()

        upload_directory(
            s3_client=client,
            bucket_name="mhk-backup-bucket-6010",
            backup_directory="../backup"
        )

        logger.info("Backup completed successfully.")

    except Exception as e:
        logger.exception(f"Backup failed: {e}")
        raise

if __name__ == "__main__":
    main()