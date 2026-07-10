from aws_inventory import generate_inventory
import logging, logger

logger = logging.getLogger(__name__)

REGION = "ap-south-2"

try:
    logger.info("Starting EC2 Inventory Generation")

    generate_inventory(REGION)

    logger.info("Completed Successfully")

except Exception as error:
    logger.exception(f"Script Failed : {error}")