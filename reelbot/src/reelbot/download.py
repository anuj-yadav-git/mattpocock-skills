import os

from reelbot.domain import RepositoryCloner


def download_repository(
    repository_full_name: str, destination: str, clone: RepositoryCloner
) -> None:
    """Clone a GitHub repository into <destination>/<repository-name>/ via the clone adapter."""
    repository_name = repository_full_name.split("/")[-1]
    target_dir = os.path.join(destination, repository_name)
    clone.clone(f"https://github.com/{repository_full_name}", target_dir)
