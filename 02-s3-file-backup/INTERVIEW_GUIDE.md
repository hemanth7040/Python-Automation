# Project 02 – S3 File Backup

## Project Summary

This project automates the process of uploading files from a local backup directory to an Amazon S3 bucket using Python and boto3.

The application demonstrates production-style Python development by following a modular structure, implementing centralized logging, handling AWS exceptions, and separating responsibilities into reusable functions.

---

## Business Requirement

In a real DevOps environment, engineers frequently need to back up:

- Application logs
- Configuration files
- Terraform state backups
- Kubernetes manifests
- Jenkins artifacts
- Database dumps

Instead of uploading files manually through the AWS Console, this project automates the process.

---

## Project Architecture

```
Local Machine
    backup/
    ├── inventory.csv
    ├── nginx.conf
    └── sample.txt
        │
        ▼
   Python Script
        │
        ▼
  Amazon S3 Bucket
```

---

## Project Structure

```
02-s3-file-backup/
├── backup/
├── logs/
├── src/
│   ├── logger.py
│   ├── main.py
│   └── s3_backup.py
├── README.md
├── NOTES.md
├── INTERVIEW_GUIDE.md
└── requirements.txt
```

---

## Flow of Execution

1. `main.py` starts execution
2. Create S3 Client
3. Read Backup Directory
4. Loop Through Files
5. Upload Each File
6. Log Success
7. Exit

---

## Functions Explained

### `create_s3_client()`

**Purpose:** Creates and returns an S3 client.

**Why?** Keeps AWS client creation centralized and reusable.

---

### `upload_file()`

**Purpose:** Uploads a single file to Amazon S3.

**Why?** Follows the Single Responsibility Principle (SRP).

Instead of mixing directory traversal and upload logic, this function is responsible for uploading only one file.

---

### `upload_directory()`

**Purpose:** Reads all files inside the backup directory and uploads them one by one.

**Why?** Separates directory traversal from upload logic.

Internally it calls `upload_file()` for every file.

---

## AWS Service Used

**Amazon S3**

---

## boto3 Methods Used

| boto3 Method | Purpose |
|--------------|---------|
| `boto3.client("s3")` | Creates S3 client |
| `upload_file()` | Upload local file to S3 |

---

## AWS API Used

Although the project uses `upload_file()`, internally boto3 invokes the **PutObject** API.

For larger files, it automatically performs **Multipart Upload**.

---

## Python Concepts Used

- Functions
- Exception Handling
- Logging
- `pathlib`
- Loops
- File Handling
- Modular Programming

---

## Exception Handling

```
try
  ↓
AWS API
  ↓
ClientError
  ↓
Log Error
  ↓
raise
  ↓
main.py
```

The exception is logged and propagated to the caller.

---

## Why `ClientError`?

`ClientError` represents errors returned by AWS services.

Examples:

- `NoSuchBucket`
- `AccessDenied`
- `InvalidAccessKeyId`

Instead of catching every Python exception, we catch only AWS-related exceptions.

---

## Why use `raise`?

Instead of terminating the application inside a helper function, we re-raise the exception so that the calling function decides how to handle it.

This makes the code reusable.

---

## Why `upload_file()` instead of `put_object()`?

Because:

- Files already exist on disk.
- Automatically handles multipart uploads.
- Automatically retries failed uploads.
- Simpler implementation.
- Recommended for DevOps automation.

---

## Filename vs Bucket vs Key

| Parameter | Meaning |
|-----------|---------|
| Filename | Local file path |
| Bucket | Destination S3 bucket |
| Key | Object name inside S3 |

**Example**

```
Filename = backup/nginx.conf
Bucket   = devops-backup
Key      = nginx.conf
```

---

## Design Decisions

Instead of writing everything in `main.py`:

1. Connect
2. Read Directory
3. Upload
4. Log

...the project separates each responsibility into individual functions.

**Benefits:**

- Reusable
- Easier testing
- Easier maintenance
- Cleaner code

---

## Interview Questions

### Q1. Explain this project.

> This project automates uploading files from a local backup directory to Amazon S3 using Python and boto3. The application follows a modular design with separate functions for creating the S3 client, uploading individual files, and processing an entire directory. It also implements centralized logging and AWS-specific exception handling using `ClientError`.

---

### Q2. Why did you choose `upload_file()` instead of `put_object()`?

> `upload_file()` is a boto3 helper method designed for uploading files from disk. It automatically opens the file, handles retries, and performs multipart uploads for large files. Since my project uploads existing files, `upload_file()` was the appropriate choice.

---

### Q3. Which AWS API did your project use?

> The project uses boto3's `upload_file()` helper method, which internally invokes the Amazon S3 `PutObject` API (and multipart upload APIs when required).

---

### Q4. Why did you create separate functions?

> Each function has a single responsibility. This improves readability, reusability, and maintainability while following the Single Responsibility Principle.

---

### Q5. Why did you catch `ClientError`?

> `ClientError` represents AWS service errors returned by boto3. Catching this specific exception allows the application to handle expected AWS failures without hiding unrelated Python programming errors.

---

### Q6. Why did you use `raise`?

> I logged the error and then re-raised the exception so that the calling function could decide how to handle the failure. This keeps helper functions reusable and avoids terminating the program prematurely.

---

## Key Takeaways

- Modular Python programming
- Amazon S3 automation
- boto3
- Exception propagation
- `ClientError`
- Logging
- `pathlib`
- Single Responsibility Principle
- Production-style project structure

---

## One-Line Interview Summary

> "I built a Python automation tool that uploads local backup files to Amazon S3 using boto3. The project follows a modular architecture, uses centralized logging, handles AWS-specific exceptions with `ClientError`, and demonstrates production-style Python development."