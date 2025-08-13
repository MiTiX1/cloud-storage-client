from typing import Any
from google.cloud.storage import Client
from gcp_clients.cloud_storage.exceptions import CloudStorageDownloadError
from gcp_clients.cloud_storage.utils import handle_gcs_errors


class DownloadHandler:
    def __init__(self, client: Client):
        self.client = client

    @handle_gcs_errors("download blob to file", CloudStorageDownloadError)
    def download_to_file(self, bucket_name: str, source_blob_name: str, destination: str) -> None:
        """
        Download a GCS blob to a local file.

        Args:
            bucket_name (str): The name of the bucket.
            source_blob_name (str): The name of the blob in the bucket.
            destination (str): The local file path to save the downloaded data.

        Raises:
            CloudStorageDownloadError: If download fails.
        """
        bucket = self.client.bucket(bucket_name)
        blob = bucket.blob(source_blob_name)
        blob.download_to_filename(destination)

    @handle_gcs_errors("download blob as bytes", CloudStorageDownloadError)
    def download_as_bytes(self, bucket_name: str, source_blob_name: str) -> bytes:
        """
        Download a GCS blob as bytes.

        Args:
            bucket_name (str): The name of the bucket.
            source_blob_name (str): The name of the blob in the bucket.

        Returns:
            bytes: The downloaded data.

        Raises:
            CloudStorageDownloadError: If download fails.
        """
        bucket = self.client.bucket(bucket_name)
        blob = bucket.blob(source_blob_name)
        return blob.download_as_bytes()

    @handle_gcs_errors("download blob to file-like object", CloudStorageDownloadError)
    def download_to_fileobj(self, bucket_name: str, source_blob_name: str, file_obj: Any) -> None:
        """
        Download a GCS blob into a file-like object.

        Args:
            bucket_name (str): The name of the bucket.
            source_blob_name (str): The name of the blob in the bucket.
            file_obj: A writable file-like object.

        Raises:
            CloudStorageDownloadError: If download fails.
        """
        bucket = self.client.bucket(bucket_name)
        blob = bucket.blob(source_blob_name)
        blob.download_to_file(file_obj)
