import json
from pathlib import Path

from reelbot.domain import Share

DEFAULT_MANUAL_SHARES_PATH = Path(__file__).resolve().parents[2] / "manual_shares.json"


def _required_string(entry: dict, key: str) -> str:
    value = entry.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"manual shares entry must define a non-empty '{key}' string")
    return value


def load_manual_shares(path: str | Path = DEFAULT_MANUAL_SHARES_PATH) -> list[Share]:
    """Load Shares from a JSON array file (each entry: media_url, optional caption)."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError("manual shares file must contain a JSON array")
    shares: list[Share] = []
    for index, entry in enumerate(data):
        if not isinstance(entry, dict):
            raise ValueError(f"manual shares entry #{index} must be an object")
        media_url = _required_string(entry, "media_url")
        caption = entry.get("caption", "")
        if not isinstance(caption, str):
            raise ValueError(f"manual shares entry #{index} 'caption' must be a string")
        shares.append(Share(media_url=media_url, caption=caption))
    return shares
