from reelbot.domain import DmShare, Share


def share_from_dm(dm_share: DmShare) -> Share:
    """Map a DmShare (as delivered by a DM share) to a Share."""
    return Share(media_url=dm_share.media_url, caption=dm_share.caption)
