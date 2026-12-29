from collections.abc import Callable
from typing import Protocol


class Transcriber(Protocol):
    """STT adapter: transcribe audio from a media URL into a transcript text."""

    def transcribe(self, media_url: str) -> str:
        """Return the full transcript from the given media URL."""


class OCR(Protocol):
    """OCR adapter: extract on-screen text from a media URL."""

    def extract(self, media_url: str) -> str:
        """Return the on-screen text found in the given media URL."""


class LLM(Protocol):
    """LLM cleanup adapter: optionally clean up extracted text via a local LLM."""

    def cleanup(self, text: str) -> str:
        """Return the cleaned-up version of the given text."""


def default_transcriber(media_url: str) -> str:
    """Default no-op transcriber that returns empty string.

    Used when faster-whisper is not available.
    """
    return ""


def default_ocr(media_url: str) -> str:
    """Default no-op OCR that returns empty string.

    Used when Tesseract is not available.
    """
    return ""


def default_llm(text: str) -> str:
    """Default no-op LLM cleanup that returns the text unchanged.

    Used when Ollama is not available.
    """
    return text


def analyze_share(
    media_url: str,
    *,
    transcriber: Transcriber | None = None,
    ocr: OCR | None = None,
    llm: LLM | None = None,
) -> dict[str, str]:
    """Populate transcript and on-screen text from a Share's media_url.

    Uses the given adapters (or no-ops if None) to extract text from the
    Reel's media.  The result can be stored back into a ``Share``
    ``media_url`` / ``caption`` / ``transcript`` / ``onscreen_text``.
    """
    _transcriber = transcriber or default_transcriber
    _ocr = ocr or default_ocr
    _llm = llm or default_llm

    # Support both Protocol objects (with .transcribe/.extract/.cleanup methods)
    # and plain callable defaults; fall back to calling directly.
    if hasattr(_transcriber, "transcribe"):
        transcript = _transcriber.transcribe(media_url)
    else:
        transcript = _transcriber(media_url)

    if hasattr(_ocr, "extract"):
        onscreen_text = _ocr.extract(media_url)
    else:
        onscreen_text = _ocr(media_url)

    # Optional LLM cleanup of the on-screen text
    if hasattr(_llm, "cleanup"):
        onscreen_text = _llm.cleanup(onscreen_text)
    else:
        onscreen_text = _llm(onscreen_text)

    return {"transcript": transcript, "onscreen_text": onscreen_text}
