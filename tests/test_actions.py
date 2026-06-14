from codeberg_cli.config import save_config


def _login(monkeypatch, tmp_path):
    monkeypatch.setattr("codeberg_cli.config.get_config_path", lambda: tmp_path / "codeberg-cli")
    save_config({"token": "test_token"})


def test_actions_runs_handles_forgejo_envelope(httpx_mock, capsys, tmp_path, monkeypatch):
    _login(monkeypatch, tmp_path)
    httpx_mock.add_response(
        url="https://codeberg.org/api/v1/repos/owner/repo/actions/runs?limit=2&page=1",
        json={
            "workflow_runs": [
                {
                    "id": 123,
                    "title": "Build firmware",
                    "status": "success",
                    "trigger_event": "push",
                    "workflow_id": "build.yaml",
                    "created": "2026-06-14T00:00:00Z",
                    "prettyref": "main",
                    "commit_sha": "abcdef1234567890",
                    "html_url": "https://codeberg.org/owner/repo/actions/runs/1",
                    "index_in_repo": 1,
                }
            ],
            "total_count": 1,
        },
    )

    from codeberg_cli.routes.actions.runs import _ as cmd

    cmd.execute(["--repo", "owner/repo", "--limit", "2"])
    captured = capsys.readouterr()
    assert "Build firmware" in captured.out
    assert "success" in captured.out
    assert "push" in captured.out


def test_actions_runs_handles_raw_list_response(httpx_mock, capsys, tmp_path, monkeypatch):
    _login(monkeypatch, tmp_path)
    httpx_mock.add_response(
        url="https://codeberg.org/api/v1/repos/owner/repo/actions/runs?limit=20&page=1",
        json=[
            {
                "id": 123,
                "display_title": "Legacy build",
                "conclusion": "success",
                "event": "workflow_dispatch",
                "created_at": "2026-06-14T00:00:00Z",
                "head_branch": "main",
                "head_sha": "abcdef1234567890",
                "url": "https://codeberg.org/owner/repo/actions/runs/1",
            }
        ],
    )

    from codeberg_cli.routes.actions.runs import _ as cmd

    cmd.execute(["--repo", "owner/repo"])
    captured = capsys.readouterr()
    assert "Legacy build" in captured.out
    assert "success" in captured.out
    assert "workflow_dispatch" in captured.out


def test_actions_runs_handles_empty_envelope(httpx_mock, capsys, tmp_path, monkeypatch):
    _login(monkeypatch, tmp_path)
    httpx_mock.add_response(
        url="https://codeberg.org/api/v1/repos/owner/repo/actions/runs?limit=20&page=1",
        json={"workflow_runs": [], "total_count": 0},
    )

    from codeberg_cli.routes.actions.runs import _ as cmd

    cmd.execute(["--repo", "owner/repo"])
    captured = capsys.readouterr()
    assert "No action runs in owner/repo." in captured.out


def test_actions_run_displays_forgejo_fields(httpx_mock, capsys, tmp_path, monkeypatch):
    _login(monkeypatch, tmp_path)
    httpx_mock.add_response(
        url="https://codeberg.org/api/v1/repos/owner/repo/actions/runs/123",
        json={
            "id": 123,
            "title": "Build firmware",
            "status": "success",
            "trigger_event": "push",
            "workflow_id": "build.yaml",
            "prettyref": "main",
            "commit_sha": "abcdef1234567890",
            "created": "2026-06-14T00:00:00Z",
            "updated": "2026-06-14T00:01:00Z",
            "html_url": "https://codeberg.org/owner/repo/actions/runs/1",
        },
    )

    from codeberg_cli.routes.actions.run import _ as cmd

    cmd.execute(["123", "--repo", "owner/repo"])
    captured = capsys.readouterr()
    assert "Build firmware" in captured.out
    assert "Workflow:    build.yaml" in captured.out
    assert "Ref:         main" in captured.out
    assert "Commit:      abcdef123456" in captured.out
    assert "https://codeberg.org/owner/repo/actions/runs/1" in captured.out


def test_actions_workflows_lists_forgejo_workflow_files(httpx_mock, capsys, tmp_path, monkeypatch):
    _login(monkeypatch, tmp_path)
    httpx_mock.add_response(
        url="https://codeberg.org/api/v1/repos/owner/repo/contents/.forgejo/workflows",
        json=[
            {
                "name": "build.yaml",
                "path": ".forgejo/workflows/build.yaml",
                "type": "file",
                "size": 983,
            }
        ],
    )

    from codeberg_cli.routes.actions.workflows import _ as cmd

    cmd.execute(["--repo", "owner/repo"])
    captured = capsys.readouterr()
    assert "build.yaml" in captured.out
    assert ".forgejo/workflows/build.yaml" in captured.out


def test_actions_workflows_handles_missing_workflow_dir(httpx_mock, capsys, tmp_path, monkeypatch):
    _login(monkeypatch, tmp_path)
    httpx_mock.add_response(
        url="https://codeberg.org/api/v1/repos/owner/repo/contents/.forgejo/workflows",
        status_code=404,
        json={"message": "GetContentsOrList"},
    )

    from codeberg_cli.routes.actions.workflows import _ as cmd

    cmd.execute(["--repo", "owner/repo"])
    captured = capsys.readouterr()
    assert "No workflows in owner/repo." in captured.out
