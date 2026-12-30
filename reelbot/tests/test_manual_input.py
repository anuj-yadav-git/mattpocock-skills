"""Ticket #12: provide Shares via manual input (manual_shares.json)."""

import json
from pathlib import Path

import pytest

from reelbot.domain import OutcomeStatus, RepositoryOutcome, Share
from reelbot.handle import handle_share
from reelbot.manual_input import DEFAULT_MANUAL_SHARES_PATH, load_manual_shares
from reelbot.reply import send_summary_reply


class LookupStub:
    def __init__(self, known_repositories):
        self.known_repositories = known_repositories

    def is_repository(self, full_name: str) -> bool:
        return full_name in self.known_repositories


class ClonerStub:
    def __init__(self):
        self.calls = []

    def clone(self, repository_url: str, target_dir: str) -> None:
        self.calls.append((repository_url, target_dir))


class ReplySenderStub:
    def __init__(self):
        self.messages = []

    def send(self, text: str) -> None:
        self.messages.append(text)


def write_manual_shares(path: Path, entries) -> Path:
    path.write_text(json.dumps(entries), encoding="utf-8")
    return path


def test_load_manual_shares_reads_media_url_and_caption(tmp_path):
    shares_path = write_manual_shares(
        tmp_path / "manual_shares.json",
        [
            {
                "media_url": "https://example.com/reel.mp4",
                "caption": "check github.com/alpha/one",
            }
        ],
    )

    assert load_manual_shares(shares_path) == [
        Share(media_url="https://example.com/reel.mp4", caption="check github.com/alpha/one")
    ]


def test_load_manual_shares_defaults_caption_to_empty_string(tmp_path):
    shares_path = write_manual_shares(
        tmp_path / "manual_shares.json",
        [{"media_url": "https://example.com/reel.mp4"}],
    )

    assert load_manual_shares(shares_path) == [
        Share(media_url="https://example.com/reel.mp4", caption="")
    ]


@pytest.mark.parametrize(
    "entry, match",
    [
        ({}, "media_url"),
        ({"media_url": "   "}, "media_url"),
        ({"media_url": 123}, "media_url"),
        ({"media_url": "https://example.com/reel.mp4", "caption": 5}, "caption"),
        (["not-an-object"], "object"),
    ],
)
def test_load_manual_shares_raises_value_error_for_invalid_entries(tmp_path, entry, match):
    shares_path = write_manual_shares(tmp_path / "manual_shares.json", [entry])

    with pytest.raises(ValueError, match=match):
        load_manual_shares(shares_path)


def test_load_manual_shares_raises_value_error_when_file_is_not_a_json_array(tmp_path):
    shares_path = tmp_path / "manual_shares.json"
    payload = {"media_url": "https://example.com/reel.mp4"}
    shares_path.write_text(json.dumps(payload), encoding="utf-8")

    with pytest.raises(ValueError, match="array"):
        load_manual_shares(shares_path)


def test_default_manual_shares_path_is_manual_shares_json_at_package_project_root():
    project_root = Path(__file__).resolve().parents[1]
    assert DEFAULT_MANUAL_SHARES_PATH == project_root / "manual_shares.json"


def test_example_manual_shares_file_documents_the_shape():
    project_root = Path(__file__).resolve().parents[1]
    shares_path = project_root / "manual_shares.example.json"

    assert load_manual_shares(shares_path) == [
        Share(media_url="https://example.com/reel.mp4", caption="github.com/example/repo"),
        Share(media_url="https://example.com/screenshot.png", caption=""),
    ]


def test_manual_input_shares_flow_through_the_pipeline(tmp_path):
    shares_path = write_manual_shares(
        tmp_path / "manual_shares.json",
        [
            {
                "media_url": "https://example.com/reel.mp4",
                "caption": "check github.com/beta/two and github.com/alpha/one",
            },
            {
                "media_url": "https://example.com/reel2.mp4",
                "caption": "check github.com/gamma/three",
            },
        ],
    )
    shares = load_manual_shares(shares_path)
    lookup = LookupStub({"alpha/one", "beta/two", "gamma/three"})
    cloner = ClonerStub()
    sender = ReplySenderStub()

    all_outcomes = []
    for share in shares:
        outcomes = handle_share(share, str(tmp_path), lookup, cloner)
        all_outcomes.append(outcomes)
        send_summary_reply(outcomes, sender)

    assert all_outcomes == [
        [
            RepositoryOutcome(mention="beta/two", status=OutcomeStatus.DOWNLOADED),
            RepositoryOutcome(mention="alpha/one", status=OutcomeStatus.DOWNLOADED),
        ],
        [RepositoryOutcome(mention="gamma/three", status=OutcomeStatus.DOWNLOADED)],
    ]
    assert cloner.calls == [
        ("https://github.com/beta/two", str(tmp_path / "beta_two")),
        ("https://github.com/alpha/one", str(tmp_path / "alpha_one")),
        ("https://github.com/gamma/three", str(tmp_path / "gamma_three")),
    ]
    assert sender.messages == [
        "beta/two: downloaded\nalpha/one: downloaded",
        "gamma/three: downloaded",
    ]
