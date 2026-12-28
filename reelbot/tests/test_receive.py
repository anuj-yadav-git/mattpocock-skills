"""Ticket #2, first slice (S1): a Share (a Reel with its media + caption) received from a DM share can be received."""

from reelbot.domain import DmShare, Share
from reelbot.receive import share_from_dm


def test_a_share_received_from_a_dm_share_can_be_received():
    dm_share = DmShare(
        media_url="https://example.com/reel.mp4",
        caption="check out github.com/foo/bar",
    )
    share = share_from_dm(dm_share)
    assert isinstance(share, Share)
    assert share.media_url == dm_share.media_url
    assert share.caption == dm_share.caption
