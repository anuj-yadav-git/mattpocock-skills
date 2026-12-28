"""Ticket #2, slice S4: download a resolved repository into the destination folder."""

from reelbot.download import download_repo


class FakeRepoCloner:
    def __init__(self):
        self.calls = []

    def clone(self, repo_url: str, target_dir: str) -> None:
        self.calls.append((repo_url, target_dir))


def test_download_repo_clones_the_repo_into_its_own_subfolder_named_after_the_repo(tmp_path):
    cloner = FakeRepoCloner()
    result = download_repo("foo/bar", str(tmp_path), cloner)
    assert result is True
    assert cloner.calls == [("https://github.com/foo/bar", str(tmp_path / "bar"))]
