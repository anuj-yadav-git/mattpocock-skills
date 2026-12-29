import json
from pathlib import Path

DEFAULT_CONFIG_PATH = Path(__file__).resolve().parents[2] / "config.json"


def load_destination(config_path: str | Path = DEFAULT_CONFIG_PATH) -> str:
    """Load the destination folder path from the JSON config file."""
    config = json.loads(Path(config_path).read_text(encoding="utf-8"))
    destination = config.get("destination")
    if not isinstance(destination, str) or not destination.strip():
        raise ValueError("config must define a non-empty 'destination' string")
    return destination
