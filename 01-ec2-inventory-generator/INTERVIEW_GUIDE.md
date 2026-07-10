# EC2 Inventory Generator

## Overview

“I developed a Python-based EC2 Inventory Generator to automate the collection of EC2 instance details across an AWS region. The script uses the AWS SDK for Python (boto3) to call the EC2 DescribeInstances API, extracts the required instance metadata, and exports it into a CSV report. I also implemented centralized logging to track execution status and exceptions.”

## Workflow

Start

1. Initialize Logger
2. Create EC2 Client
3. Call DescribeInstances API
4. Receive AWS Response (Dictionary)
5. Loop through Reservations
6. Loop through Instances
7. Extract Required Fields
8. Extract Tags (Name, Environment, Owner)
9. Write CSV
10. Log Success

## Frequently Asked Questions

### Q1: How did you extract the Name tag?
Ans: get_tag()

### Q2: Why did you create the get_tag() function?
Ans: “AWS returns tags as a list of dictionaries instead of a key-value dictionary. Since I needed multiple tags such as Name, Environment, and Owner, I created a reusable helper function to avoid duplicating the same search logic throughout the code.”

### Q3: Why two loops?
Ans: “The DescribeInstances API returns a nested structure. The response contains a list of Reservations, and each Reservation contains a list of Instances. Since the response has two nested lists, I used nested loops to iterate through every instance.”

### Q4: Why use .get() instead of indexing?
Ans: AWS API responses can have optional fields. Using .get() prevents KeyError exceptions if a key is missing, making the script more robust.

### Q5: Why separate main.py and aws_inventory.py?
Ans: I wanted to separate the application flow from the business logic. main.py acts as the entry point, while aws_inventory.py contains the EC2 inventory implementation. This makes the project easier to maintain and extend.

### Q6: Why did you use logging?
Ans: Instead of relying on print() statements, I used Python’s logging module to record execution progress and exceptions. In production, log files are much more useful for troubleshooting and auditing.

### Q7: Why CSV?
Ans: Operations teams often need inventory reports that can be opened in Excel or imported into other reporting tools. CSV is a lightweight and widely supported format.