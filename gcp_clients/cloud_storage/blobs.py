from datetime import timedelta
from google.cloud.storage import Client
from google.cloud.storage.blob import Blob
from gcp_clients.cloud_storage.utils import handle_gcs_errors
from gcp_clients.cloud_storage.exceptions import CloudStorageBlobError


class BlobHandler:
    def __init__(self, client: Client):
        self.client = client

    @handle_gcs_errors("check existence of the blob", CloudStorageBlobError)
    def blob_exists(self, bucket_name: str, blob_name: str) -> bool:
        """
        Check if a blob exists in a Google Cloud Storage bucket.

        Args:
            bucket_name (str): The name of the bucket.
            blob_name (str): The name of the blob to check.

        Returns:
            bool: True if the blob exists, False otherwise.

        Raises:
            CloudStorageBlobError
        """
        bucket = self.client.bucket(bucket_name)
        blob = bucket.blob(blob_name)
        return blob.exists()

    @handle_gcs_errors("retrieve blob metadata", CloudStorageBlobError)
    def get_blob(self, bucket_name: str, blob_name: str) -> Blob:
        """
        Retrieve a specific blob.

        Args:
            bucket_name (str): The name of the bucket.
            blob_name (str): The name of the blob.

        Returns:
            google.cloud.storage.blob.Blob: The blob object.

        Raises:
            CloudStorageBlobError
        """
        bucket = self.client.bucket(bucket_name)
        return bucket.get_blob(blob_name)

    @handle_gcs_errors("copy the blob", CloudStorageBlobError)
    def copy_blob(
        self,
        source_bucket_name: str,
        source_blob_name: str,
        destination_bucket_name: str,
        destination_blob_name: str
    ) -> Blob:
        """
        Copy a blob to another bucket or location.

        Args:
            source_bucket_name (str): The name of the source bucket.
            source_blob_name (str): The name of the source blob.
            destination_bucket_name (str): The name of the destination bucket.
            destination_blob_name (str): The name of the destination blob.

        Returns:
            google.cloud.storage.blob.Blob: The new blob in the destination.

        Raises:
            CloudStorageBlobError
        """
        source_bucket = self.client.bucket(source_bucket_name)
        source_blob = source_bucket.blob(source_blob_name)
        destination_bucket = self.client.bucket(destination_bucket_name)
        return source_bucket.copy_blob(source_blob, destination_bucket, destination_blob_name)

    @handle_gcs_errors("rename the blob", CloudStorageBlobError)
    def rename_blob(self, bucket_name: str, blob_name: str, new_name: str) -> Blob:
        """
        Rename a blob in the same bucket.

        Args:
            bucket_name (str): The name of the bucket.
            blob_name (str): The current name of the blob.
            new_name (str): The new name for the blob.

        Returns:
            google.cloud.storage.blob.Blob: The renamed blob.

        Raises:
            CloudStorageBlobError
        """
        bucket = self.client.bucket(bucket_name)
        blob = bucket.blob(blob_name)
        return bucket.rename_blob(blob, new_name)

    @handle_gcs_errors("delete blob", CloudStorageBlobError)
    def delete_blob(self, bucket_name: str, blob_name: str) -> None:
        """
        Delete a blob from a Google Cloud Storage bucket.

        Args:
            bucket_name (str): The name of the bucket.
            blob_name (str): The name of the blob to delete.

        Raises:
            CloudStorageDeleteError: If deletion fails.
        """
        bucket = self.client.bucket(bucket_name)
        blob = bucket.blob(blob_name)
        blob.delete()

    @handle_gcs_errors("generate signed URL for the blob", CloudStorageBlobError)
    def generate_signed_url(
        self, bucket_name: str, blob_name: str, expiration_minutes: int = 60
    ) -> str:
        """
        Generate a signed URL for temporary access to a blob.

        Args:
            bucket_name (str): The name of the bucket.
            blob_name (str): The name of the blob.
            expiration_minutes (int, optional): Minutes until the URL expires. Defaults to 60.

        Returns:
            str: The signed URL.

        Raises:
            CloudStorageBlobError
        """
        bucket = self.client.bucket(bucket_name)
        blob = bucket.blob(blob_name)
        return blob.generate_signed_url(expiration=timedelta(minutes=expiration_minutes))
