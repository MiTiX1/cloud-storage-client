from functools import wraps
from google.api_core.exceptions import GoogleAPIError
from gcp_clients.cloud_storage.exceptions import CloudStorageBlobError


def handle_gcs_errors(action: str, exception_class: type[Exception]):
    """
    Generic decorator to handle Google Cloud Storage errors.

    Args:
        action (str): Description of the operation being performed, 
                      used in error messages.
        exception_class (Exception): The custom exception class to raise.
    """
    def decorator(func):
        @wraps(func)
        def wrapper(self, *args, **kwargs):
            try:
                return func(self, *args, **kwargs)
            except GoogleAPIError as e:
                raise exception_class(
                    f"Failed to {action}: {e}"
                ) from e
            except Exception as e:
                raise exception_class(
                    f"Unexpected error while trying to {action}: {e}"
                ) from e
        return wrapper
    return decorator
