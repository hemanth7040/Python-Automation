# Project 02 – S3 File Backup

## Purpose

This document contains my personal learning notes while building the S3 File Backup project. It explains the design decisions, Python concepts, AWS concepts, and interview notes.

---

## Project Design

Before writing code, identify the building blocks.

1. Connect to AWS
2. Read local files
3. Upload files to S3
4. Handle AWS errors
5. Log success/failure

Each building block becomes an individual function.

**Example:**

```python
create_s3_client()
upload_file()
upload_directory()
```

This follows the **Single Responsibility Principle (SRP)**.

---

## New Python Concepts in this Project

Compared to **Project 1 (EC2 Inventory)**, I learned the following concepts:

| New Concept | Why? |
|-------------|------|
| `pathlib.Path` | Modern file handling |
| `iterdir()` | Loop through directory |
| `is_file()` | Ignore subdirectories |
| `upload_file()` | Upload files to Amazon S3 |
| `ClientError` | Catch AWS API errors |

---

## boto3 Helper Method vs AWS API

### boto3 Helper Method

```python
s3.upload_file()
```

- Reads the local file automatically
- Handles retries
- Handles multipart uploads automatically
- Recommended for uploading files from disk

Internally it uses the **Amazon S3 PutObject API**.

---

### AWS API

```python
s3.put_object()
```

Used when the data already exists in memory.

**Example:**

```python
s3.put_object(
    Bucket="reports",
    Key="report.json",
    Body=json.dumps(data)
)
```

---

## `upload_file()` vs `put_object()`

| `upload_file()` | `put_object()` |
|---------------|--------------|
| boto3 helper method | AWS API |
| Uploads local files | Uploads data already in memory |
| Automatically opens the file | Developer provides the file content |
| Handles multipart uploads | Manual upload |
| Recommended for DevOps backups | Used for generated content |

---

## Understanding `upload_file()`

```python
s3_client.upload_file(
    Filename=str(file_path),
    Bucket=bucket_name,
    Key=file_path.name
)
```

### Filename

Location of the file on the **local machine**.

**Example:** `backup/inventory.csv`

---

### Bucket

Destination S3 bucket.

**Example:** `devops-backup`

---

### Key

Object name inside S3.

```python
Key=file_path.name
```

**Example:** `inventory.csv`

If you specify:

```python
Key="configs/nginx.conf"
```

The AWS Console displays:

```
configs/
    nginx.conf
```

**Important:** S3 doesn't actually create directories. The object key is simply `configs/nginx.conf`. The AWS Console displays it as a folder hierarchy.

---

## `ClientError`

```python
from botocore.exceptions import ClientError
```

`ClientError` is a **botocore exception** that represents an error returned by an AWS service.

It is **not** used for general Python errors.

**Example:**

```python
try:
    s3_client.upload_file(
        Filename="test.txt",
        Bucket="my-bucket",
        Key="test.txt"
    )

except ClientError as e:
    print(e)
```

Examples of AWS errors:

- Bucket doesn't exist (`NoSuchBucket`)
- Access denied (`AccessDenied`)
- Invalid AWS credentials (`InvalidAccessKeyId`)
- Object not found
- Permission denied
- Invalid AWS request

---

## `raise`

### Create a new exception

```python
raise ValueError("Cannot divide by zero")
```

Python creates a new exception object.

---

### Re-raise an existing exception

```python
except ClientError as e:
    logger.error(e)
    raise
```

The existing exception continues to propagate to the calling function.

This preserves:

- Exception type
- Exception message
- Stack trace

---

## `return` vs `raise`

| return | raise |
|---------|-------|
| Returns a value | Raises an exception |
| Normal program flow | Error handling |
| Continues execution | Propagates the exception |

---

## Exception Propagation

**Example:**

```python
def divide(a, b):

    if b == 0:
        raise ValueError("Cannot divide by zero")
```

Called by:

```python
try:
    divide(10, 0)

except ValueError as e:
    print(e)
```

**Flow:**

1. `main()`
2. `divide()`
3. `raise ValueError`
4. Exception propagates
5. `except ValueError`
6. `print(e)`

The `except` block must catch the correct exception type.

**Example:**

```python
raise ValueError(...)
```

Must be caught by:

```python
except ValueError:
```

Not:

```python
except TypeError:
```

---

## Why use `raise` instead of `exit()`?

**`raise`**

- Propagates the exception
- Allows the caller to decide how to handle it
- Recommended for reusable functions

**`exit()`**

- Terminates the program immediately
- Usually used only in `main.py`

---

## Why log before raise?

**Example:**

```python
except ClientError as e:
    logger.error(f"Failed to upload '{file_path.name}': {e}")
    raise
```

Purpose:

- Record the error
- Preserve the original exception
- Allow the calling function to handle it

---

## `__name__`

```python
if __name__ == "__main__":
    main()
```

Meaning: Execute `main()` only when this file is run directly.

If the file is imported by another module, `main()` will **not** execute automatically.

---

## Interview Notes

### Why create separate functions?

Instead of writing everything inside `main.py`, each function has one responsibility.

**Example:**

```python
create_s3_client()
upload_file()
upload_directory()
```

Benefits:

- Reusable
- Easy to test
- Easy to maintain
- Follows Single Responsibility Principle (SRP)

---

### Why use `upload_file()` instead of `put_object()`?

Because:

- Files already exist on disk
- Simpler API
- Handles multipart uploads
- Automatically retries failed uploads
- Production-ready

---

### Why use `ClientError`?

Because it specifically represents AWS service errors returned by boto3.

Examples:

- `NoSuchBucket`
- `AccessDenied`
- `InvalidAccessKeyId`

---

### Why use `raise`?

To propagate the original exception to the calling function instead of terminating the application immediately.

---

## Key Learnings

- boto3 S3 client
- `upload_file()`
- `put_object()`
- `ClientError`
- Exception propagation
- `raise`
- Logging
- `pathlib`
- S3 Object Keys
- Single Responsibility Principle (SRP)
- Modular Python programming