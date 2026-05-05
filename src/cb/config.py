from pathlib import Path

import tomlkit


def get_config_path() -> Path:
    """Return the config directory for cb."""
    xdg = Path.home() / ".config" / "cb"
    xdg.mkdir(parents=True, exist_ok=True)
    return xdg


def config_file_path() -> Path:
    """Return the path to the config file."""
    return get_config_path() / "config.toml"


def load_config() -> dict:
    """Load config from ~/.config/cb/config.toml. Returns {} if missing."""
    path = config_file_path()
    if not path.exists():
        return {}
    return dict(tomlkit.parse(path.read_text()))


def save_config(data: dict) -> None:
    """Save config to ~/.config/cb/config.toml."""
    path = config_file_path()
    get_config_path().mkdir(parents=True, exist_ok=True)
    path.write_text(tomlkit.dumps(data))
