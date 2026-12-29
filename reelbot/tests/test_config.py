"""Ticket #8: load the destination folder from the JSON config at the project root."""

import json
from pathlib import Path

import pytest

from reelbot.config import DEFAULT_CONFIG_PATH, load_destination


def test_load_destination_reads_destination_from_json_config(tmp_path):
    config_path = tmp_path / "config.json"
    destination = str(tmp_path / "repositories")
    config_path.write_text(
        json.dumps({"destination": destination, "bot_handle": "@reelbot"}),
        encoding="utf-8",
    )

    assert load_destination(config_path) == destination


def test_load_destination_raises_value_error_when_destination_is_missing(tmp_path):
    config_path = tmp_path / "config.json"
    config_path.write_text(json.dumps({"bot_handle": "@reelbot"}), encoding="utf-8")

    with pytest.raises(ValueError, match="destination"):
        load_destination(config_path)


def test_load_destination_raises_value_error_when_destination_is_blank(tmp_path):
    config_path = tmp_path / "config.json"
    config_path.write_text(json.dumps({"destination": "   "}), encoding="utf-8")

    with pytest.raises(ValueError, match="destination"):
        load_destination(config_path)


def test_default_config_path_is_config_json_at_project_root():
    project_root = Path(__file__).resolve().parents[1]
    assert DEFAULT_CONFIG_PATH == project_root / "config.json"


def test_example_config_documents_the_destination_shape():
    project_root = Path(__file__).resolve().parents[1]
    assert load_destination(project_root / "config.example.json")
