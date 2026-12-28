import re

from reelbot.domain import Share

_GITHUB_URL_RE = re.compile(r"github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)")


def extract_mentions(share: Share) -> list[str]:
    """Extract repo full names (owner/name) from the Share's text content, in order of first mention."""
    text = f"{share.transcript} {share.onscreen_text}"
    mentions: list[str] = []
    for match in _GITHUB_URL_RE.finditer(text):
        name = match.group(1)
        if name not in mentions:
            mentions.append(name)
    return mentions
