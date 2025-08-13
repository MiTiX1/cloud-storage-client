from typing import Any
from google.cloud.storage import Client
from gcp_clients.cloud_storage.exceptions import CloudStorageUploadError
from gcp_clients.cloud_storage.utils import handle_gcs_errors


class UploadHandler:
    def __init__(self, client: Client):
        self.client = client

    @handle_gcs_errors("upload bytes to blob", CloudStorageUploadError)
    def upload_bytes(self, bucket_name: str, data: bytes, destination: str) -> str:
        """
        Upload bytes data to a Google Cloud Storage bucket.

        Returns:
            str: The GCS URI of the uploaded blob.

        Raises:
            CloudStorageUploadError: If upload fails.
        """
        bucket = self.client.bucket(bucket_name)
        blob = bucket.blob(destination)
        blob.upload_from_string(data)
        return f"gs://{bucket_name}/{destination}"

    @handle_gcs_errors("upload from file-like object to blob", CloudStorageUploadError)
    def upload_from_fileobj(self, bucket_name: str, file_obj: Any, destination: str) -> str:
        """
        Upload data from a file-like object to a Google Cloud Storage bucket.

        Returns:
            str: The GCS URI of the uploaded blob.

        Raises:
            CloudStorageUploadError: If upload fails.
        """
        bucket = self.client.bucket(bucket_name)
        blob = bucket.blob(destination)
        blob.upload_from_file(file_obj)
        return f"gs://{bucket_name}/{destination}"

    @handle_gcs_errors("upload file to blob", CloudStorageUploadError)
    def upload_file(self, bucket_name: str, source_file_path: str, destination: str) -> str:
        """
        Upload a local file to a Google Cloud Storage bucket.

        Returns:
            str: The GCS URI of the uploaded blob.

        Raises:
            CloudStorageUploadError: If upload fails.
        """
        bucket = self.client.bucket(bucket_name)
        blob = bucket.blob(destination)
        blob.upload_from_filename(source_file_path)
        return f"gs://{bucket_name}/{destination}"
