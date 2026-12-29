"""Ticket #2, slice S2: extract repository mentions from a Share, in order of first mention."""

from reelbot.domain import Share
from reelbot.extract import extract_mentions


def _share(caption="", transcript="", onscreen_text=""):
    return Share(
        media_url="https://example.com/reel.mp4",
        caption=caption,
        transcript=transcript,
        onscreen_text=onscreen_text,
    )


def test_extract_mentions_reads_the_caption():
    assert extract_mentions(_share(caption="check out github.com/foo/bar")) == ["foo/bar"]


def test_extract_mentions_reads_caption_then_transcript_then_onscreen_text_in_order():
    share = _share(
        caption="github.com/a/1",
        transcript="github.com/b/2 github.com/a/1",
        onscreen_text="github.com/c/3",
    )
    assert extract_mentions(share) == ["a/1", "b/2", "c/3"]


def test_extract_mentions_strips_trailing_punctuation_and_git_suffix():
    text = (
        "See https://github.com/foo/bar. Also github.com/baz/qux.git, "
        "and (github.com/quux/corge)"
    )
    assert extract_mentions(_share(caption=text)) == ["foo/bar", "baz/qux", "quux/corge"]


def test_extract_mentions_ignores_domains_that_merely_contain_github_com():
    text = "notgithub.com/foo/bar and evil.github.com/baz/qux and www.github.com/real/one"
    assert extract_mentions(_share(caption=text)) == ["real/one"]
