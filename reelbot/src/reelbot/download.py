import os

from reelbot.domain import RepoCloner


def download_repo(repo_full_name: str, destination: str, clone: RepoCloner) -> bool:
    """Clone a GitHub repository into <destination>/<repo-name>/ via the clone adapter."""
    repo_name = repo_full_name.split("/")[-1]
    target_dir = os.path.join(destination, repo_name)
    clone.clone(f"https://github.com/{repo_full_name}", target_dir)
    return True
