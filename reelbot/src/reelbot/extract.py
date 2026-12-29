import re

from reelbot.domain import Share

_GITHUB_URL_RE = re.compile(
    r"(?<![A-Za-z0-9_.-])(?:www\.)?github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)"
)
_TRAILING_PUNCTUATION = ".,;:!?)]}\"'"


def _clean_repository_name(name: str) -> str:
    name = name.rstrip(_TRAILING_PUNCTUATION)
    if name.endswith(".git"):
        name = name[:-4]
    return name


def extract_mentions(share: Share) -> list[str]:
    """Extract repository full names (owner/name) from the Share's text content.

    Reads the caption, then the transcript, then the on-screen text; mentions are
    returned in order of first mention.
    """
    text = f"{share.caption} {share.transcript} {share.onscreen_text}"
    mentions: list[str] = []
    for match in _GITHUB_URL_RE.finditer(text):
        name = _clean_repository_name(match.group(1))
        if name and name not in mentions:
            mentions.append(name)
    return mentions
