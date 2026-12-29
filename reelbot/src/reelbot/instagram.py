from collections.abc import Callable
from typing import Any, Protocol

from reelbot.domain import Share


class DirectMessageClient(Protocol):
    def direct_send(self, text: str, user_ids: list[int]) -> object: ...


class SharedClip(Protocol):
    video_url: str | None
    caption_text: str | None


class ReceivedDirectMessage(Protocol):
    is_sent_by_viewer: bool | None
    clip: SharedClip | None


class DirectThread(Protocol):
    messages: list[ReceivedDirectMessage]


class DirectThreadsClient(Protocol):
    def direct_threads(self, amount: int = 20) -> list[DirectThread]: ...


class InstagrapiReplySender:
    """ReplySender adapter backed by an instagrapi client and recipient user id."""

    def __init__(self, client: DirectMessageClient, recipient_id: int):
        self._client = client
        self._recipient_id = recipient_id

    def send(self, text: str) -> None:
        self._client.direct_send(text, user_ids=[self._recipient_id])


class InstagrapiShareReceiver:
    """ShareReceiver adapter backed by an instagrapi client's DM threads."""

    def __init__(self, client: DirectThreadsClient, threads_amount: int = 20):
        self._client = client
        self._threads_amount = threads_amount

    def receive_shares(self) -> list[Share]:
        shares: list[Share] = []
        for thread in self._client.direct_threads(amount=self._threads_amount):
            for message in thread.messages:
                if message.is_sent_by_viewer:
                    continue
                clip = message.clip
                if clip is None or not clip.video_url:
                    continue
                shares.append(
                    Share(
                        media_url=str(clip.video_url),
                        caption=clip.caption_text or "",
                    )
                )
        return shares


def login_instagrapi_client(
    handle: str,
    password: str,
    client_factory: Callable[[], Any] | None = None,
) -> Any:
    """Create an instagrapi client and log in with the Bot credentials."""
    if client_factory is None:
        from instagrapi import Client

        client_factory = Client
    client = client_factory()
    client.login(handle, password)
    return client
