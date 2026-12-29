"""Ticket #2, slice S5: the Bot replies in the DM with a summary."""

from reelbot.domain import OutcomeStatus, RepositoryOutcome
from reelbot.reply import send_summary_reply, summary_reply


class FakeReplySender:
    def __init__(self):
        self.messages = []

    def send(self, text: str) -> None:
        self.messages.append(text)


def test_summary_reply_states_the_downloaded_repository():
    outcomes = [RepositoryOutcome(mention="foo/bar", status=OutcomeStatus.DOWNLOADED)]
    text = summary_reply(outcomes)
    assert "foo/bar" in text
    assert "downloaded" in text


def test_send_summary_reply_sends_the_summary_once_via_sender():
    outcomes = [
        RepositoryOutcome(mention="foo/bar", status=OutcomeStatus.DOWNLOADED),
        RepositoryOutcome(mention="baz/qux", status=OutcomeStatus.SKIPPED),
    ]
    sender = FakeReplySender()

    send_summary_reply(outcomes, sender)

    assert sender.messages == ["foo/bar: downloaded\nbaz/qux: skipped"]
