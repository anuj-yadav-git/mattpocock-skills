"""Ticket #7 and #9: Instagram DM reply sender and share receiver adapters."""

from types import SimpleNamespace

from reelbot.domain import Share
from reelbot.instagram import (
    InstagrapiReplySender,
    InstagrapiShareReceiver,
    login_instagrapi_client,
)


class FakeInstagrapiClient:
    def __init__(self):
        self.calls = []

    def direct_send(self, text: str, user_ids: list[int]) -> None:
        self.calls.append((text, user_ids))


class FakeDirectThreadsClient:
    def __init__(self, threads):
        self.threads = threads
        self.amounts = []

    def direct_threads(self, amount: int = 20):
        self.amounts.append(amount)
        return self.threads


class FakeLoginClient:
    def __init__(self):
        self.logins = []

    def login(self, username: str, password: str) -> bool:
        self.logins.append((username, password))
        return True


def test_instagrapi_reply_sender_sends_text_to_configured_recipient():
    client = FakeInstagrapiClient()
    sender = InstagrapiReplySender(client=client, recipient_id=12345)

    sender.send("foo/bar: downloaded")

    assert client.calls == [("foo/bar: downloaded", [12345])]


def test_instagrapi_share_receiver_returns_incoming_reels_from_dm_threads():
    incoming_clip = SimpleNamespace(
        video_url="https://cdn.example.com/reel.mp4",
        caption_text="try github.com/foo/bar",
    )
    outgoing_clip = SimpleNamespace(
        video_url="https://cdn.example.com/outgoing.mp4",
        caption_text="outgoing",
    )
    clip_without_video = SimpleNamespace(video_url=None, caption_text="no video")
    threads = [
        SimpleNamespace(
            messages=[
                SimpleNamespace(is_sent_by_viewer=True, clip=outgoing_clip),
                SimpleNamespace(is_sent_by_viewer=False, clip=None, text="hello"),
                SimpleNamespace(is_sent_by_viewer=False, clip=clip_without_video),
                SimpleNamespace(is_sent_by_viewer=False, clip=incoming_clip),
            ]
        )
    ]
    client = FakeDirectThreadsClient(threads)

    shares = InstagrapiShareReceiver(client=client).receive_shares()

    assert shares == [
        Share(
            media_url="https://cdn.example.com/reel.mp4",
            caption="try github.com/foo/bar",
        )
    ]
    assert client.amounts


def test_login_instagrapi_client_creates_and_logs_in_client():
    created = []

    def factory():
        client = FakeLoginClient()
        created.append(client)
        return client

    client = login_instagrapi_client("bot_handle", "secret", client_factory=factory)

    assert client is created[0]
    assert client.logins == [("bot_handle", "secret")]
