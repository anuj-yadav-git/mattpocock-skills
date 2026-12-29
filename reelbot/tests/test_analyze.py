"""Ticket #6: analysis pipeline with fakes for tests."""

from reelbot.domain import Share
from reelbot.analyze import analyze_share, Transcriber, OCR, LLM


class FakeTranscriber:
    def __init__(self, transcript: str = "fake transcript"):
        self.transcript = transcript

    def transcribe(self, media_url: str) -> str:
        return self.transcript


class FakeOCR:
    def __init__(self, onscreen_text: str = "fake on-screen text"):
        self.onscreen_text = onscreen_text

    def extract(self, media_url: str) -> str:
        return self.onscreen_text


class FakeLLM:
    def __init__(self, text: str = "cleaned text"):
        self.text = text

    def cleanup(self, text: str) -> str:
        return self.text


def test_analyze_share_uses_transcriber_and_ocr():
    share = Share(
        media_url="https://example.com/reel.mp4",
        caption="",
        transcript="",
        onscreen_text="",
    )

    transcriber = FakeTranscriber(transcript="hello world")
    ocr = FakeOCR(onscreen_text="goodbye world")

    result = analyze_share(
        share.media_url,
        transcriber=transcriber,
        ocr=ocr,
    )

    assert result == {"transcript": "hello world", "onscreen_text": "goodbye world"}


def test_analyze_share_uses_default_no_ops_when_none_provided():
    share = Share(
        media_url="https://example.com/reel.mp4",
        caption="",
        transcript="",
        onscreen_text="",
    )

    result = analyze_share(share.media_url)

    assert result == {"transcript": "", "onscreen_text": ""}


def test_analyze_share_llm_cleanup():
    share = Share(
        media_url="https://example.com/reel.mp4",
        caption="",
        transcript="",
        onscreen_text="",
    )

    llm = FakeLLM(text="cleaned text")

    result = analyze_share(
        share.media_url,
        llm=llm,
    )

    assert result == {"transcript": "", "onscreen_text": "cleaned text"}


def test_analyze_share_populates_share():
    share = Share(
        media_url="https://example.com/reel.mp4",
        caption="",
        transcript="",
        onscreen_text="",
    )

    transcriber = FakeTranscriber(transcript="hello world")
    ocr = FakeOCR(onscreen_text="goodbye world")
    llm = FakeLLM(text="cleaned text")

    result = analyze_share(
        share.media_url,
        transcriber=transcriber,
        ocr=ocr,
        llm=llm,
    )

    # The share object itself is not mutated; caller stores result
    assert result == {"transcript": "hello world", "onscreen_text": "cleaned text"}
