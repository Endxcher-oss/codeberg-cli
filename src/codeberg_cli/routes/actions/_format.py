from typing import Any


def _first(run: dict[str, Any], *keys: str, default: str = "") -> Any:
    for key in keys:
        value = run.get(key)
        if value is not None and value != "":
            return value
    return default


def normalize_run(run: dict[str, Any]) -> dict[str, Any]:
    return {
        "id": run.get("id"),
        "index_in_repo": run.get("index_in_repo"),
        "title": _first(run, "title", "display_title", default=""),
        "status": _first(run, "conclusion", "status", default="?"),
        "event": _first(run, "trigger_event", "event", default="?"),
        "workflow_id": run.get("workflow_id"),
        "created": _first(run, "created", "created_at", default=""),
        "updated": _first(run, "updated", "updated_at", default=""),
        "started": run.get("started"),
        "stopped": run.get("stopped"),
        "ref": _first(run, "prettyref", "head_branch", default=""),
        "commit": _first(run, "commit_sha", "head_sha", default=""),
        "html_url": _first(run, "html_url", "url", default=""),
    }


def list_runs(response: dict[str, Any] | list[dict[str, Any]]) -> list[dict[str, Any]]:
    if isinstance(response, dict):
        runs = response.get("workflow_runs", [])
        if isinstance(runs, list):
            return runs
        return []
    return response
