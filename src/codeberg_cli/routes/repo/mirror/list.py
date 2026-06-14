from typing import Annotated

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import print_table, require_client
from xclif import Option, command


@command("list", "ls")
def _(
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """List push mirrors."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    mirrors = client.get(f"/repos/{repo}/push_mirrors")

    if not mirrors:
        rich.print("[dim]No push mirrors.[/dim]")
        return

    rows = []
    json_rows = []
    for mirror in mirrors:
        rows.append((
            mirror.get("remote_name", ""),
            mirror.get("remote_address", ""),
            mirror.get("interval", ""),
            mirror.get("last_update", ""),
        ))
        json_rows.append({
            "remote_name": mirror.get("remote_name"),
            "remote_address": mirror.get("remote_address"),
            "interval": mirror.get("interval"),
            "last_update": mirror.get("last_update"),
            "sync_on_commit": mirror.get("sync_on_commit"),
        })

    print_table(["Name", "Remote", "Interval", "Last Update"], rows, json_data=json_rows)
