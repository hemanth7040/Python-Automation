# Project 02 - S3 File Backup

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white&labelColor=grey)
![AWS](https://img.shields.io/badge/AWS-S3-E05D44?logo=amazons3&logoColor=white&labelColor=grey)
![boto3](https://img.shields.io/badge/boto3-SDK-D4A72C?labelColor=grey)
![License](https://img.shields.io/badge/License-MIT-3DA639?labelColor=grey)

## Overview

This project is a Python-based automation tool that uploads files from a local backup directory to an Amazon S3 bucket.

It demonstrates how DevOps engineers can automate backups of configuration files, reports, logs, and other important artifacts using Python and the AWS SDK (boto3).

---

## Features

- Upload all files from a local directory to Amazon S3
- Uses boto3 S3 client
- Production-style logging
- Exception handling using `ClientError`
- Clean project structure
- Modular Python design
- Reusable functions

---

## Project Structure

```
02-s3-file-backup/
│
├── backup/
│   ├── inventory.csv
│   ├── nginx.conf
│   └── sample.txt
│
├── logs/
│   └── backup.log
│
├── src/
│   ├── logger.py
│   ├── main.py
│   └── s3_backup.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Technologies Used

- Python 3
- boto3
- AWS S3
- Logging
- pathlib

---

## AWS Service

- Amazon S3

---

## boto3 Methods Used

| boto3 Method | Purpose |
|--------------|---------|
| `boto3.client("s3")` | Creates the S3 client |
| `upload_file()` | Uploads files to S3 |

---

## AWS API Used

Although the project uses the boto3 helper method `upload_file()`, internally boto3 uses the Amazon S3 **PutObject API** (and multipart upload APIs automatically for large files).

---

## Workflow

1. Start
2. Create S3 Client
3. Read Local Backup Directory
4. Iterate Through Files
5. Upload Each File
6. Log Success / Failure
7. End

---

## How to Run

### Clone Repository

```bash
git clone https://github.com/hemanth7040/Python-Automation.git
```

### Change Directory

```bash
cd /02-s3-file-backup
```


### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure AWS Credentials

```bash
aws configure
```

Configure:

- AWS Access Key
- AWS Secret Key
- Default Region

---

### Run

```bash
python3 src/main.py
```

---

## Sample Output

```
Starting S3 Backup

Uploading inventory.csv
Uploading nginx.conf
Uploading sample.txt

Backup completed successfully.
```

---

## Skills Demonstrated

- Python Functions
- Exception Handling
- Logging
- File Handling
- pathlib
- AWS SDK (boto3)
- Amazon S3 Automation
- Modular Programming
- Single Responsibility Principle (SRP)

---

## Real-World Use Cases

This project can be extended to automate:

- Configuration backups
- Terraform state backups
- Kubernetes manifest backups
- Jenkins artifact backups
- Log archival
- Database dump uploads
- Daily report uploads

---

## Future Improvements

- Upload subdirectories recursively
- Upload only modified files
- Compress files before uploading
- Upload with timestamps
- Server-side encryption
- Progress bar
- Parallel uploads
- Configuration file support
- Unit tests

---

## Key Learnings

During this project, I learned:

- How to create an S3 client using boto3
- Difference between boto3 helper methods and AWS APIs
- Difference between `upload_file()` and `put_object()`
- Exception handling using `ClientError`
- How `raise` propagates exceptions
- Production-style logging
- Working with `pathlib`
- Writing modular and reusable Python code

---

## Author

**Hemanth**

DevOps Engineer | AWS | Terraform | Kubernetes | Python Automation