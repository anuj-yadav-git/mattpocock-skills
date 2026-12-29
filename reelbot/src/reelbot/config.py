import json
from dataclasses import dataclass
from pathlib import Path

DEFAULT_CONFIG_PATH = Path(__file__).resolve().parents[2] / "config.json"


@dataclass(frozen=True)
class BotCredentials:
    """The Bot account handle and password loaded from the JSON config."""

    handle: str
    password: str


def _load_config(config_path: str | Path) -> dict:
    return json.loads(Path(config_path).read_text(encoding="utf-8"))


def _required_string(config: dict, key: str) -> str:
    value = config.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"config must define a non-empty '{key}' string")
    return value


def load_destination(config_path: str | Path = DEFAULT_CONFIG_PATH) -> str:
    """Load the destination folder path from the JSON config file."""
    return _required_string(_load_config(config_path), "destination")


def load_bot_credentials(
    config_path: str | Path = DEFAULT_CONFIG_PATH,
) -> BotCredentials:
    """Load the Bot account credentials from the JSON config file."""
    config = _load_config(config_path)
    return BotCredentials(
        handle=_required_string(config, "bot_handle"),
        password=_required_string(config, "bot_password"),
    )
