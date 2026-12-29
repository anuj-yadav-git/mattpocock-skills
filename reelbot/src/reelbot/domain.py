from dataclasses import dataclass
from enum import StrEnum
from typing import Protocol


@dataclass(frozen=True)
class Share:
    """A Reel sent to the Bot via DM, with the text we extract mentions from."""

    media_url: str
    caption: str
    transcript: str = ""
    onscreen_text: str = ""


class ShareReceiver(Protocol):
    """Adapter for receiving Shares sent to the Bot's DM."""

    def receive_shares(self) -> list[Share]: ...


class RepositoryLookup(Protocol):
    """Adapter for checking whether a GitHub repository full name exists."""

    def is_repository(self, full_name: str) -> bool: ...


class RepositoryCloner(Protocol):
    """Adapter for cloning a GitHub repository into a target directory."""

    def clone(self, repository_url: str, target_dir: str) -> None: ...


class ReplySender(Protocol):
    """Adapter for sending a reply message to the user's DM."""

    def send(self, text: str) -> None: ...


class OutcomeStatus(StrEnum):
    """The result of processing one repository mention from a Share."""

    DOWNLOADED = "downloaded"
    SKIPPED = "skipped"
    UNRESOLVED = "unresolved"


@dataclass(frozen=True)
class RepositoryOutcome:
    """The result of processing one repository mention from a Share."""

    mention: str
    status: OutcomeStatus
