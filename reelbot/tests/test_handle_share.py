"""Tickets #3, #4, and #10: handle a Share that mentions multiple repositories."""

from threading import Event, Thread
import time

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
        ("clone", "https://github.com/alpha/one", str(tmp_path / "alpha_one")),
        ("lookup", "beta/two"),
        ("clone", "https://github.com/beta/two", str(tmp_path / "beta_two")),
    ]
    assert summary_reply(outcomes) == "alpha/one: downloaded\nbeta/two: downloaded"


def test_handle_share_skips_a_repository_already_in_the_destination_and_lists_it(
    tmp_path,
):
    (tmp_path / "beta_two").mkdir(parents=True)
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
        ("https://github.com/alpha/one", str(tmp_path / "alpha_one"))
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
        ("https://github.com/alpha/one", str(tmp_path / "alpha_one"))
    ]
    assert summary_reply(outcomes) == "missing/project: unresolved\nalpha/one: downloaded"


class BlockingRepositoryLookup(RecordingRepositoryLookup):
    def __init__(
        self,
        known_repositories,
        events,
        blocked_repository: str,
        started: Event,
        release: Event,
    ):
        super().__init__(known_repositories, events)
        self.blocked_repository = blocked_repository
        self.started = started
        self.release = release

    def is_repository(self, full_name: str) -> bool:
        self.events.append(("lookup", full_name))
        if full_name == self.blocked_repository:
            self.started.set()
            assert self.release.wait(timeout=5)
        return full_name in self.known_repositories


def test_concurrent_handle_share_calls_do_not_interleave_repositories(tmp_path):
    events = []
    first_started = Event()
    release_first = Event()
    lookup = BlockingRepositoryLookup(
        {"alpha/one", "alpha/two", "beta/three", "beta/four"},
        events,
        blocked_repository="alpha/one",
        started=first_started,
        release=release_first,
    )
    cloner = RecordingRepositoryCloner(events)
    first_share = _share_with_mentions(
        "github.com/alpha/one", "github.com/alpha/two"
    )
    second_share = _share_with_mentions(
        "github.com/beta/three", "github.com/beta/four"
    )
    results = {}

    def run_share(name: str, share: Share) -> None:
        results[name] = handle_share(share, str(tmp_path), lookup, cloner)

    first_thread = Thread(target=run_share, args=("first", first_share))
    first_thread.start()
    second_thread = None
    try:
        assert first_started.wait(timeout=5)
        second_thread = Thread(target=run_share, args=("second", second_share))
        second_thread.start()
        time.sleep(0.05)
        assert not any(event[1].startswith("beta/") for event in events)
        release_first.set()
        first_thread.join(timeout=5)
        second_thread.join(timeout=5)
    finally:
        release_first.set()
        first_thread.join(timeout=5)
        if second_thread is not None:
            second_thread.join(timeout=5)

    assert not first_thread.is_alive()
    assert second_thread is not None and not second_thread.is_alive()
    assert results == {
        "first": [
            RepositoryOutcome(mention="alpha/one", status=OutcomeStatus.DOWNLOADED),
            RepositoryOutcome(mention="alpha/two", status=OutcomeStatus.DOWNLOADED),
        ],
        "second": [
            RepositoryOutcome(mention="beta/three", status=OutcomeStatus.DOWNLOADED),
            RepositoryOutcome(mention="beta/four", status=OutcomeStatus.DOWNLOADED),
        ],
    }
    assert events == [
        ("lookup", "alpha/one"),
        ("clone", "https://github.com/alpha/one", str(tmp_path / "alpha_one")),
        ("lookup", "alpha/two"),
        ("clone", "https://github.com/alpha/two", str(tmp_path / "alpha_two")),
        ("lookup", "beta/three"),
        ("clone", "https://github.com/beta/three", str(tmp_path / "beta_three")),
        ("lookup", "beta/four"),
        ("clone", "https://github.com/beta/four", str(tmp_path / "beta_four")),
    ]
