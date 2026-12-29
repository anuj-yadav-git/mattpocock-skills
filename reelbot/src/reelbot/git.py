import subprocess


class GitRepositoryCloner:
    """RepositoryCloner adapter using a full git clone."""

    def clone(self, repository_url: str, target_dir: str) -> None:
        result = subprocess.run(
            ["git", "clone", repository_url, target_dir],
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            raise RuntimeError(
                f"git clone failed for {repository_url}: {result.stderr.strip()}"
            )
