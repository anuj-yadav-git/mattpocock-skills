import os

from reelbot.domain import OutcomeStatus, RepositoryCloner


def download_repository(
    repository_full_name: str, destination: str, clone: RepositoryCloner
) -> OutcomeStatus:
    """Download a repository into <destination>/<repository-name>/ unless already present.

    Returns OutcomeStatus.SKIPPED if the repository folder already exists, otherwise
    clones it via the clone adapter and returns OutcomeStatus.DOWNLOADED.
    """
    repository_name = repository_full_name.split("/")[-1]
    target_dir = os.path.join(destination, repository_name)
    if os.path.isdir(target_dir):
        return OutcomeStatus.SKIPPED
    clone.clone(f"https://github.com/{repository_full_name}", target_dir)
    return OutcomeStatus.DOWNLOADED
