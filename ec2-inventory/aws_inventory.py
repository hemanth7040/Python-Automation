import boto3
import csv
import os
import logging, logger

logger = logging.getLogger(__name__)

OUTPUT_DIR = "output"
os.makedirs(OUTPUT_DIR, exist_ok=True)


def get_tag(tags, key):
    """
    Returns the value of a tag if it exists.
    """
    if not tags:
        return ""

    for tag in tags:
        if tag["Key"] == key:
            return tag["Value"]

    return ""


def generate_inventory(region_name="ap-south-2"):
    ec2 = boto3.client("ec2", region_name=region_name)

    response = ec2.describe_instances()

    csv_file = f"{OUTPUT_DIR}/inventory.csv"

    with open(csv_file, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Name",
            "InstanceId",
            "State",
            "InstanceType",
            "PrivateIP",
            "PublicIP",
            "AvailabilityZone",
            "VPC",
            "Subnet",
            "LaunchTime",
            "Environment",
            "Owner"
        ])

        for reservation in response["Reservations"]:
            for instance in reservation["Instances"]:

                writer.writerow([
                    get_tag(instance.get("Tags"), "Name"),
                    instance.get("InstanceId"),
                    instance.get("State", {}).get("Name"),
                    instance.get("InstanceType"),
                    instance.get("PrivateIpAddress", ""),
                    instance.get("PublicIpAddress", ""),
                    instance.get("Placement", {}).get("AvailabilityZone"),
                    instance.get("VpcId"),
                    instance.get("SubnetId"),
                    instance.get("LaunchTime"),
                    get_tag(instance.get("Tags"), "Environment"),
                    get_tag(instance.get("Tags"), "Owner")
                ])

    logger.info(f"Inventory successfully generated: {csv_file}")