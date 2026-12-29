"""Ticket #9: GitHub repository existence lookup adapter."""

from io import BytesIO
from urllib.error import HTTPError
from urllib.request import Request

import pytest

from reelbot.github import GitHubRepositoryLookup


class FakeResponse:
    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


def test_github_repository_lookup_reports_existing_repository():
    requests = []

    def open_url(request: Request, timeout: int):
        requests.append((request, timeout))
        return FakeResponse()

    lookup = GitHubRepositoryLookup(open_url=open_url)

    assert lookup.is_repository("foo/bar") is True
    assert requests[0][0].full_url == "https://api.github.com/repos/foo/bar"
    assert "application/vnd.github+json" in requests[0][0].headers["Accept"]


def test_github_repository_lookup_reports_missing_repository_on_404():
    def open_url(request: Request, timeout: int):
        raise HTTPError(request.full_url, 404, "Not Found", hdrs=None, fp=BytesIO())

    lookup = GitHubRepositoryLookup(open_url=open_url)

    assert lookup.is_repository("foo/missing") is False


def test_github_repository_lookup_propagates_non_404_http_errors():
    def open_url(request: Request, timeout: int):
        raise HTTPError(request.full_url, 403, "Forbidden", hdrs=None, fp=BytesIO())

    lookup = GitHubRepositoryLookup(open_url=open_url)

    with pytest.raises(HTTPError):
        lookup.is_repository("foo/bar")
