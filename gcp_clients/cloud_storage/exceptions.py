class CloudStorageClientError(Exception):
    pass


class CloudStorageBucketError(CloudStorageClientError):
    """Exception raised for bucket operations failures."""
    pass


class CloudStorageBlobError(CloudStorageClientError):
    """Exception raised for blob operations failures."""
    pass


class CloudStorageUploadError(CloudStorageClientError):
    """Exception raised when upload to GCS fails."""
    pass


class CloudStorageDownloadError(CloudStorageClientError):
    """Exception raised when download from GCS fails."""
    pass


class CloudStorageListError(CloudStorageClientError):
    """Exception raised when listing GCS blobs fails."""
    pass
