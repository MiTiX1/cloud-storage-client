# Cloud Storage Client

A helper library for simplifying **Google Cloud Storage** operations such as uploads, downloads, blob handling, and bucket management.

## Features

- **Upload** from bytes, file-like objects, or files.
- **Download** as bytes, to a file, or to a file-like object.
- **Blob operations**: check existence, copy, rename, generate signed URLs.
- **Bucket operations**: create, delete, list, and get metadata.
- Central `CloudStorageClient` for unified access.

---

## Example

```python
from gcp_clients.cloud_storage.client import CloudStorageClient

# Initialize client
client = CloudStorageClient()

# Upload from bytes
uri = client.uploads.upload_bytes(
    bucket_name="my-bucket",
    data=b"Hello GCS!",
    destination="folder/hello.txt"
)
print("Uploaded to:", uri)

# Download as bytes
content = client.downloads.download_as_bytes(
    bucket_name="my-bucket",
    source_blob_name="folder/hello.txt"
)
print("Downloaded content:", content.decode())

# Generate signed URL
url = client.blobs.generate_signed_url(
    bucket_name="my-bucket",
    blob_name="folder/hello.txt",
    expiration_minutes=15
)
print("Signed URL:", url)
```