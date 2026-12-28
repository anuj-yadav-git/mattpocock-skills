from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class DmShare:
    """A Reel with its media + caption, as delivered by a DM share."""

    media_url: str
    caption: str


@dataclass(frozen=True)
class Share:
    """A Share (a Reel with its media + caption)."""

    media_url: str
    caption: str
    transcript: str = ""
    onscreen_text: str = ""


class RepoLookup(Protocol):
    """Adapter for checking whether a GitHub repo full name exists."""

    def is_repo(self, full_name: str) -> bool: ...


class RepoCloner(Protocol):
    """Adapter for cloning a GitHub repository into a target directory."""

    def clone(self, repo_url: str, target_dir: str) -> None: ...


@dataclass(frozen=True)
class RepoOutcome:
    """The result of processing one resolved repo from a Share."""

    mention: str
    status: str
