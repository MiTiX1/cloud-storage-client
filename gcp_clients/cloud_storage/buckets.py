from typing import Iterator, Optional
from google.cloud.storage import Client
from google.cloud.storage.bucket import Bucket
from gcp_clients.cloud_storage.exceptions import CloudStorageBucketError
from gcp_clients.cloud_storage.utils import handle_gcs_errors


class BucketHandler:
    def __init__(self, client: Client):
        self.client = client

    @handle_gcs_errors("check if the bucket exists", CloudStorageBucketError)
    def bucket_exists(self, bucket_name: str) -> bool:
        """
        Check if a bucket exists in Google Cloud Storage.

        Args:
            bucket_name (str): The name of the bucket.

        Returns:
            bool: True if the bucket exists, False otherwise.

        Raises:
            CloudStorageBucketError
        """
        bucket = self.client.lookup_bucket(bucket_name)
        return bucket is not None

    @handle_gcs_errors("create the bucket", CloudStorageBucketError)
    def create_bucket(self, bucket_name: str, location) -> Bucket:
        """
        Create a new bucket in Google Cloud Storage.

        Args:
            bucket_name (str): The name of the new bucket.
            location (str, optional): The location for the bucket. Defaults to "US".

        Returns:
            google.cloud.storage.bucket.Bucket: The created bucket.

        Raises:
            CloudStorageBucketError
        """
        bucket = self.client.bucket(bucket_name)
        return self.client.create_bucket(bucket, location=location)

    @handle_gcs_errors("delete the bucket", CloudStorageBucketError)
    def delete_bucket(self, bucket_name: str, force: bool = False) -> None:
        """
        Delete a bucket from Google Cloud Storage.

        Args:
            bucket_name (str): The name of the bucket to delete.
            force (bool, optional): Whether to delete all objects inside the bucket before deletion.

        Raises:
            CloudStorageBucketError
        """
        bucket = self.client.bucket(bucket_name)
        if force:
            blobs = bucket.list_blobs()
            for blob in blobs:
                blob.delete()
        bucket.delete()

    @handle_gcs_errors("get bucket metadata", CloudStorageBucketError)
    def get_bucket(self, bucket_name: str) -> Bucket:
        """
        Retrieve metadata for a specific bucket.

        Args:
            bucket_name (str): The name of the bucket.

        Returns:
            google.cloud.storage.bucket.Bucket: The bucket object with metadata.

        Raises:
            CloudStorageBucketError
        """
        return self.client.get_bucket(bucket_name)

    @handle_gcs_errors("list all buckets", CloudStorageBucketError)
    def list_buckets(self) -> Iterator:
        """
        List all buckets in the authenticated project.

        Returns:
            Iterator[google.cloud.storage.bucket.Bucket]: An iterator over the buckets.

        Raises:
            CloudStorageBucketError
        """
        return self.client.list_buckets()

    @handle_gcs_errors("list all blobs", CloudStorageBucketError)
    def list_blobs(self, bucket_name: str, prefix: Optional[str] = None) -> Iterator:
        """
        List blobs in a Google Cloud Storage bucket.

        Args:
            bucket_name (str): The name of the bucket.
            prefix (Optional[str]): Filter results to blobs whose names begin with this prefix.

        Returns:
            Iterator: An iterator over `google.cloud.storage.blob.Blob` objects.

        Raises:
            CloudStorageBucketError
        """
        bucket = self.client.bucket(bucket_name)
        return bucket.list_blobs(prefix=prefix)
