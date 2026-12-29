"""Ticket #2, slice S4: download a resolved repository into the destination folder."""

from reelbot.domain import OutcomeStatus
from reelbot.download import download_repository


class FakeRepositoryCloner:
    def __init__(self):
        self.calls = []

    def clone(self, repository_url: str, target_dir: str) -> None:
        self.calls.append((repository_url, target_dir))


def test_download_repository_clones_into_its_own_subfolder_named_after_the_repository(tmp_path):
    cloner = FakeRepositoryCloner()
    status = download_repository("foo/bar", str(tmp_path), cloner)
    assert cloner.calls == [("https://github.com/foo/bar", str(tmp_path / "bar"))]
    assert status is OutcomeStatus.DOWNLOADED


def test_download_repository_skips_a_repository_already_present_in_the_destination(tmp_path):
    (tmp_path / "bar").mkdir()
    cloner = FakeRepositoryCloner()
    status = download_repository("foo/bar", str(tmp_path), cloner)
    assert cloner.calls == []
    assert status is OutcomeStatus.SKIPPED
