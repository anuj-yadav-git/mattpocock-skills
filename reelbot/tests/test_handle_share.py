"""Tickets #3 and #4: handle a Share that mentions multiple repositories."""

from reelbot.domain import OutcomeStatus, RepositoryOutcome, Share
from reelbot.handle import handle_share
from reelbot.reply import summary_reply


class RecordingRepositoryLookup:
    def __init__(self, known_repositories, events):
        self.known_repositories = known_repositories
        self.events = events

    def is_repository(self, full_name: str) -> bool:
        self.events.append(("lookup", full_name))
        return full_name in self.known_repositories


class RecordingRepositoryCloner:
    def __init__(self, events):
        self.events = events
        self.calls = []

    def clone(self, repository_url: str, target_dir: str) -> None:
        self.events.append(("clone", repository_url, target_dir))
        self.calls.append((repository_url, target_dir))


def _share_with_mentions(*mentions: str) -> Share:
    return Share(
        media_url="https://example.com/reel.mp4",
        caption=" ".join(mentions),
    )


def test_handle_share_downloads_multiple_repositories_in_first_mention_order_one_at_a_time(
    tmp_path,
):
    events = []
    lookup = RecordingRepositoryLookup({"alpha/one", "beta/two"}, events)
    cloner = RecordingRepositoryCloner(events)
    share = _share_with_mentions(
        "github.com/alpha/one", "github.com/beta/two"
    )

    outcomes = handle_share(share, str(tmp_path), lookup, cloner)

    assert outcomes == [
        RepositoryOutcome(mention="alpha/one", status=OutcomeStatus.DOWNLOADED),
        RepositoryOutcome(mention="beta/two", status=OutcomeStatus.DOWNLOADED),
    ]
    assert events == [
        ("lookup", "alpha/one"),
        ("clone", "https://github.com/alpha/one", str(tmp_path / "one")),
        ("lookup", "beta/two"),
        ("clone", "https://github.com/beta/two", str(tmp_path / "two")),
    ]
    assert summary_reply(outcomes) == "alpha/one: downloaded\nbeta/two: downloaded"


def test_handle_share_skips_a_repository_already_in_the_destination_and_lists_it(
    tmp_path,
):
    (tmp_path / "two").mkdir()
    events = []
    lookup = RecordingRepositoryLookup({"alpha/one", "beta/two"}, events)
    cloner = RecordingRepositoryCloner(events)
    share = _share_with_mentions(
        "github.com/alpha/one", "github.com/beta/two"
    )

    outcomes = handle_share(share, str(tmp_path), lookup, cloner)

    assert outcomes == [
        RepositoryOutcome(mention="alpha/one", status=OutcomeStatus.DOWNLOADED),
        RepositoryOutcome(mention="beta/two", status=OutcomeStatus.SKIPPED),
    ]
    assert cloner.calls == [
        ("https://github.com/alpha/one", str(tmp_path / "one"))
    ]
    assert summary_reply(outcomes) == "alpha/one: downloaded\nbeta/two: skipped"


def test_handle_share_reports_an_unresolvable_mention_as_unresolved_and_downloads_the_resolved_repository(
    tmp_path,
):
    events = []
    lookup = RecordingRepositoryLookup({"alpha/one"}, events)
    cloner = RecordingRepositoryCloner(events)
    share = _share_with_mentions(
        "github.com/missing/project", "github.com/alpha/one"
    )

    outcomes = handle_share(share, str(tmp_path), lookup, cloner)

    assert outcomes == [
        RepositoryOutcome(mention="missing/project", status=OutcomeStatus.UNRESOLVED),
        RepositoryOutcome(mention="alpha/one", status=OutcomeStatus.DOWNLOADED),
    ]
    assert cloner.calls == [
        ("https://github.com/alpha/one", str(tmp_path / "one"))
    ]
    assert summary_reply(outcomes) == "missing/project: unresolved\nalpha/one: downloaded"
