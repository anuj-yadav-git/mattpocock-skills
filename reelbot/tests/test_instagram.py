"""Ticket #7: Instagram DM reply sender adapter."""

from reelbot.instagram import InstagrapiReplySender


class FakeInstagrapiClient:
    def __init__(self):
        self.calls = []

    def direct_send(self, text: str, user_ids: list[int]) -> None:
        self.calls.append((text, user_ids))


def test_instagrapi_reply_sender_sends_text_to_configured_recipient():
    client = FakeInstagrapiClient()
    sender = InstagrapiReplySender(client=client, recipient_id=12345)

    sender.send("foo/bar: downloaded")

    assert client.calls == [("foo/bar: downloaded", [12345])]
