from google.cloud import storage
from google.oauth2 import service_account
from .buckets import BucketHandler
from .blobs import BlobHandler
from .uploads import UploadHandler
from .downloads import DownloadHandler


class CloudStorageClient:
    """
    A client wrapper for Google Cloud Storage operations.

    This class provides common methods to interact with Google Cloud Storage,
    uploading, downloading, listing, and deleting objects.
    """

    def __init__(self, project_id: str, credentials_path: str = None):
        """
        Initialize the CloudStorageClient.

        Args:
            project_id (str): The Google Cloud project ID.
            credentials_path (str, optional): Path to the service account JSON credentials file.
                                              If None, will use default authentication.
        """
        if credentials_path:
            credentials = service_account.Credentials.from_service_account_file(credentials_path)
            self.client = storage.Client(project=project_id, credentials=credentials)
        else:
            self.client = storage.Client(project=project_id)

        self.buckets = BucketHandler(self.client)
        self.blobs = BlobHandler(self.client)
        self.uploads = UploadHandler(self.client)
        self.downloads = DownloadHandler(self.client)
