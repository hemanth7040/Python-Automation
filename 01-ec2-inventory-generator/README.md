# EC2 Inventory Generator

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-EC2-orange?logo=amazonaws&logoColor=white)
![Boto3](https://img.shields.io/badge/boto3-SDK-yellow)
![License](https://img.shields.io/badge/License-MIT-green)

A Python-based AWS automation project that generates an inventory of EC2 instances in a specified AWS region and exports the details into a CSV report.

This project demonstrates how to use the AWS SDK for Python (`boto3`) to interact with the EC2 API, process API responses, and generate infrastructure inventory reports.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Technologies Used](#technologies-used)
- [AWS API Used](#aws-api-used)
- [Inventory Fields](#inventory-fields)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Run the Project](#run-the-project)
- [Sample Output](#sample-output)
- [Workflow](#workflow)
- [Key Python Concepts Used](#key-python-concepts-used)
- [Future Enhancements](#future-enhancements)
- [Learning Outcome](#learning-outcome)
- [Author](#author)

---

## Project Overview

Managing cloud infrastructure manually becomes difficult as the number of EC2 instances increases. This project automates the process of collecting EC2 instance metadata and exporting it into a CSV report for auditing and reporting purposes.

The script performs the following tasks:

- Connects to AWS using `boto3`
- Calls the EC2 **DescribeInstances** API
- Retrieves EC2 instance metadata
- Extracts required fields
- Generates a CSV inventory report
- Logs execution details for troubleshooting

---

## Features

- Generate EC2 inventory in CSV format
- Fetch instance tags (Name, Environment, Owner)
- Export networking details
- Centralized logging
- Exception handling
- Modular project structure

---

## Project Structure

```text
ec2-inventory/
│
├── main.py                  # Application entry point
├── aws_inventory.py         # EC2 inventory business logic
├── logger.py                # Logging configuration
├── requirements.txt         # Project dependencies
├── output/
│   └── inventory.csv
├── logs/
│   └── inventory.log
└── README.md
```

---

## Technologies Used

- Python 3
- boto3
- AWS EC2
- CSV Module
- Logging Module

---

## AWS API Used

| AWS Service | API Operation |
|-------------|----------------|
| EC2 | `DescribeInstances` |

---

## Inventory Fields

The generated report contains the following information:

| Field |
|-------|
| Name |
| Instance ID |
| State |
| Instance Type |
| Private IP |
| Public IP |
| Availability Zone |
| VPC ID |
| Subnet ID |
| Launch Time |
| Environment Tag |
| Owner Tag |

---

## Prerequisites

- Python 3.x
- AWS CLI configured
- Valid AWS credentials
- IAM permission:

```text
ec2:DescribeInstances
```

Configure AWS credentials:

```bash
aws configure
```

---

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/<your-username>/ec2-inventory.git
```

**2. Navigate to the project**

```bash
cd ec2-inventory
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

> If `requirements.txt` isn't present yet, install boto3 directly: `pip install boto3`

---

## Run the Project

```bash
python3 main.py
```

The generated report will be available inside the `output/` directory.

---

## Sample Output

**Console / log output**

```text
2026-07-09 20:56:07 | INFO | Starting EC2 Inventory Generation
2026-07-09 20:56:07 | INFO | Inventory successfully generated
2026-07-09 20:56:07 | INFO | Completed Successfully
```

**Generated report**

```text
output/inventory.csv
```

---

## Workflow

```text
Start
  │
  ▼
Initialize Logger
  │
  ▼
Create EC2 Client
  │
  ▼
Call DescribeInstances API
  │
  ▼
Receive AWS Response
  │
  ▼
Extract Required Fields
  │
  ▼
Generate CSV Report
  │
  ▼
Write Logs
  │
  ▼
End
```

---

## Key Python Concepts Used

- Functions
- Modules
- Exception Handling
- Logging
- File Handling
- CSV Processing
- Dictionaries
- Lists
- Loops
- Helper Functions
- AWS SDK (boto3)

---

## Future Enhancements

- [ ] Multi-region inventory generation
- [ ] Export to JSON
- [ ] Export to Excel (.xlsx)
- [ ] Upload reports to Amazon S3
- [ ] Email inventory reports
- [ ] Slack notifications
- [ ] Command-line arguments using `argparse`

---

## Learning Outcome

This project demonstrates:

- AWS automation using Python
- Working with AWS APIs through boto3
- Parsing nested API responses
- Writing modular Python applications
- Generating infrastructure reports
- Production-style logging and error handling

---

## Author

**Hemanth**
DevOps Engineer | AWS | Kubernetes | Terraform | Python Automation

Feel free to connect or reach out if you'd like to discuss AWS automation, DevOps tooling, or this project.