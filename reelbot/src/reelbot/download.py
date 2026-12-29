import os
from urllib.parse import quote

from reelbot.domain import OutcomeStatus, RepositoryCloner


def _repository_dir_name(repository_full_name: str) -> str:
    """Directory name for a repository, using owner_repo_name to avoid collisions.

    Example: ``foo/bar`` → ``foo_bar``; ``tool`` → ``tool`` (no owner).
    """
    parts = repository_full_name.split("/")
    if len(parts) == 2:
        return f"{parts[0]}_{parts[1]}"
    return repository_full_name


def download_repository(
    repository_full_name: str, destination: str, clone: RepositoryCloner
) -> OutcomeStatus:
    """Download a repository into ``<destination>/<dir_name>`` unless already present.

    Returns ``OutcomeStatus.SKIPPED`` if the repository folder already exists,
    otherwise clones it via the clone adapter and returns ``OutcomeStatus.DOWNLOADED``.

    The directory name uses ``owner_repo_name`` form (``foo/bar`` → ``foo_bar``)
    to prevent two different repositories with the same short name from colliding.
    """
    target_dir = os.path.join(destination, _repository_dir_name(repository_full_name))
    if os.path.isdir(target_dir):
        return OutcomeStatus.SKIPPED
    clone.clone(f"https://github.com/{repository_full_name}", target_dir)
    return OutcomeStatus.DOWNLOADED
