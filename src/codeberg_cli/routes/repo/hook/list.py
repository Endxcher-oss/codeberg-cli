from typing import Annotated

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import print_table, require_client
from xclif import Option, command


@command("list", "ls")
def _(
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """List repository webhooks."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    hooks = client.get(f"/repos/{repo}/hooks")

    if not hooks:
        rich.print("[dim]No webhooks.[/dim]")
        return

    rows = []
    json_rows = []
    for h in hooks:
        rows.append((str(h["id"]), h.get("type", ""), h.get("url", ""), str(h.get("active"))))
        json_rows.append({
            "id": h["id"],
            "type": h.get("type"),
            "active": h.get("active"),
            "events": h.get("events"),
            "url": h.get("url", ""),
        })

    print_table(["ID", "Type", "URL", "Active"], rows, json_data=json_rows)
