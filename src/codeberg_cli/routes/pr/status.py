from typing import Annotated

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import is_json_mode, output, require_client
from xclif import Arg, Option, command

_STATE_COLORS = {
    "success": "green",
    "pending": "yellow",
    "error": "red",
    "failure": "red",
}


@command("status")
def _(
    id: Annotated[int, Arg(description="PR number")],
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """Show CI status for a pull request."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    pr = client.get(f"/repos/{repo}/pulls/{id}")
    sha = pr["head"]["sha"]
    combined = client.get(f"/repos/{repo}/commits/{sha}/status")

    if is_json_mode():
        output(combined)
        return

    state = combined.get("state", "")
    color = _STATE_COLORS.get(state, "white")
    rich.print(f"[{color}]{state}[/{color}]")

    statuses = combined.get("statuses") or []
    if not statuses:
        rich.print("[dim]No CI status[/dim]")
        return

    for status in statuses:
        st = status.get("status") or status.get("state") or ""
        rich.print(f"{st} {status.get('context', '')}")
