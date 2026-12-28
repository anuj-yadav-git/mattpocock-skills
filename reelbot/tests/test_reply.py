"""Ticket #2, slice S5: the Bot replies in the DM with a summary."""

from reelbot.domain import RepoOutcome
from reelbot.reply import summary_reply


def test_summary_reply_states_the_downloaded_repo():
    outcomes = [RepoOutcome(mention="foo/bar", status="downloaded")]
    text = summary_reply(outcomes)
    assert "foo/bar" in text
    assert "downloaded" in text
