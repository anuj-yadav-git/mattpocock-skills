from typing import Protocol


class DirectMessageClient(Protocol):
    def direct_send(self, text: str, user_ids: list[int]) -> object: ...


class InstagrapiReplySender:
    """ReplySender adapter backed by an instagrapi client and recipient user id."""

    def __init__(self, client: DirectMessageClient, recipient_id: int):
        self._client = client
        self._recipient_id = recipient_id

    def send(self, text: str) -> None:
        self._client.direct_send(text, user_ids=[self._recipient_id])
