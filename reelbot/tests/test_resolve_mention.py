"""Ticket #2, slice S3: resolve an extracted mention to a GitHub repository (or None)."""

from reelbot.domain import RepoLookup
from reelbot.resolve import resolve_mention


class FakeRepoLookup:
    def is_repo(self, full_name: str) -> bool:
        return full_name == "foo/bar"


def test_resolve_mention_resolves_only_mentions_the_lookup_knows_are_repos():
    lookup = FakeRepoLookup()
    assert resolve_mention("foo/bar", lookup) == "foo/bar"
    assert resolve_mention("nope/nothing", lookup) is None
