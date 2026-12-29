"""Ticket #2, slice S4: download a resolved repository into the destination folder."""

from reelbot.domain import OutcomeStatus
from reelbot.download import download_repository, _repository_dir_name

from urllib.parse import quote


class FakeRepositoryCloner:
    def __init__(self):
        self.calls = []

    def clone(self, repository_url: str, target_dir: str) -> None:
        self.calls.append((repository_url, target_dir))


def test_download_repository_clones_into_its_own_subfolder_named_after_the_repository(tmp_path):
    cloner = FakeRepositoryCloner()
    status = download_repository("foo/bar", str(tmp_path), cloner)
    assert cloner.calls == [("https://github.com/foo/bar", str(tmp_path / "foo_bar"))]
    assert status is OutcomeStatus.DOWNLOADED


def test_download_repository_skips_a_repository_already_present_in_the_destination(tmp_path):
    (tmp_path / "foo_bar").mkdir(parents=True)
    cloner = FakeRepositoryCloner()
    status = download_repository("foo/bar", str(tmp_path), cloner)
    assert cloner.calls == []
    assert status is OutcomeStatus.SKIPPED


def test_download_repository_dir_name_plain_repo_with_no_owner(tmp_path):
    """A repo full name without a slash uses the name as-is for the directory."""
    cloner = FakeRepositoryCloner()
    status = download_repository("bar", str(tmp_path), cloner)
    assert cloner.calls == [("https://github.com/bar", str(tmp_path / "bar"))]
    assert status is OutcomeStatus.DOWNLOADED


def test_download_repository_different_owners_same_name_no_collision(tmp_path):
    """Two repos with the same short name but different owners use distinct directories."""
    cloner = FakeRepositoryCloner()
    status = download_repository("foo/tool", str(tmp_path), cloner)
    assert cloner.calls == [("https://github.com/foo/tool", str(tmp_path / "foo_tool"))]
    assert status is OutcomeStatus.DOWNLOADED

    status2 = download_repository("bar/tool", str(tmp_path), cloner)
    # foo_tool and bar_tool are different directories, so the second downloads
    assert status2 is OutcomeStatus.DOWNLOADED
    assert cloner.calls == [
        ("https://github.com/foo/tool", str(tmp_path / "foo_tool")),
        ("https://github.com/bar/tool", str(tmp_path / "bar_tool")),
    ]
