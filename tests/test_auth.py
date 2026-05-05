import pytest
from xclif import Command


def test_auth_commands_are_commands():
    from cb.routes.auth.login import cmd as login_cmd
    from cb.routes.auth.logout import cmd as logout_cmd
    from cb.routes.auth.status import cmd as status_cmd
    from cb.routes.auth.whoami import cmd as whoami_cmd

    for cmd in [login_cmd, logout_cmd, status_cmd, whoami_cmd]:
        assert isinstance(cmd, Command)


def test_login_saves_token(tmp_path, monkeypatch, capsys, httpx_mock):
    httpx_mock.add_response(url="https://codeberg.org/api/v1/user", json={"login": "testuser"})
    monkeypatch.setattr("cb.config.get_config_path", lambda: tmp_path / "cb")

    from cb.routes.auth.login import cmd
    cmd.execute(["login", "--token", "cb_test_token_123"])

    from cb.config import load_config
    assert load_config() == {"token": "cb_test_token_123"}
    captured = capsys.readouterr()
    assert "Logged in as" in captured.out
