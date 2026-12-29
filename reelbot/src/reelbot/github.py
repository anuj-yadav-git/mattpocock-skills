from collections.abc import Callable
from typing import Any
from urllib.error import HTTPError
from urllib.request import Request, urlopen


class GitHubRepositoryLookup:
    """RepositoryLookup adapter using the public GitHub REST API."""

    def __init__(self, open_url: Callable[..., Any] = urlopen):
        self._open_url = open_url

    def is_repository(self, full_name: str) -> bool:
        request = Request(
            f"https://api.github.com/repos/{full_name}",
            headers={
                "Accept": "application/vnd.github+json",
                "User-Agent": "reelbot",
            },
        )
        try:
            with self._open_url(request, timeout=10):
                return True
        except HTTPError as error:
            if error.code == 404:
                return False
            raise
