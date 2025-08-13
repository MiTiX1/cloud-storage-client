from setuptools import setup, find_packages

setup(
    name="cloud-storage-client",
    version="1.0.0",
    author="BB",
    description="A helper library for Google Cloud Storage operations (upload, download, blob, bucket handling)",
    packages=find_packages(),
    include_package_data=True,
    python_requires=">=3.12.0",
    install_requires=[
        "google-cloud-storage>=3.3.0"
    ],
)
