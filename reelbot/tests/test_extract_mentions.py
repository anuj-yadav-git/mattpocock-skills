"""Ticket #2, slice S2: extract repo/skill mentions from a Share, in order of first mention."""

from reelbot.domain import Share
from reelbot.extract import extract_mentions


def test_extract_mentions_returns_repo_full_names_in_order_of_first_mention():
    share = Share(
        media_url="https://example.com/reel.mp4",
        caption="check out github.com/foo/bar",
        transcript="check out github.com/foo/bar",
        onscreen_text="",
    )
    mentions = extract_mentions(share)
    assert mentions == ["foo/bar"]
