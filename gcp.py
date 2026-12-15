import os
from google.cloud import storage


def list_buckets(project_id: str):
    """
    Fetches and prints all bucket names in the specified project.
    """

    client = storage.Client(project=project_id)

    print(f"Buckets in project {project_id}:")

    for bucket in client.list_buckets():
        print(f" - {bucket.name}")


if __name__ == "__main__":

    project = "mythic-aloe-457912-d5"
