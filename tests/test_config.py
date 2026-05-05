import os
import tempfile
from pathlib import Path

import pytest
import tomlkit

from cb.config import load_config, save_config, get_config_path


def test_load_config_not_found():
    """Loading config from non-existent dir returns default."""
    config = load_config()
    assert config == {}


def test_save_and_load_config(monkeypatch, tmp_path):
    monkeypatch.setattr("cb.config.get_config_path", lambda: tmp_path / "cb")
    save_config({"token": "cb_test_token"})
    loaded = load_config()
    assert loaded == {"token": "cb_test_token"}


def test_get_config_path():
    """get_config_path returns $XDG_CONFIG_HOME/cb or ~/.config/cb."""
    path = get_config_path()
    assert str(path).endswith("/cb")
