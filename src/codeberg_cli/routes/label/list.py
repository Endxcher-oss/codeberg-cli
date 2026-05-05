from typing import Annotated

import rich
from rich.table import Table

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import require_client
from codeberg_cli.client import DEFAULT_BASE_URL
from xclif import Option, WithConfig, command


@command("list", "ls")
def _(
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
    base_url: WithConfig[str] = DEFAULT_BASE_URL,
    limit: Annotated[int, Option(description="Maximum labels to show", name="limit")] = 30,
) -> None:
    """List labels for a repository."""
    client = require_client(base_url=base_url)

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    labels = client.get(f"/repos/{repo}/labels", params={"limit": limit})

    if not labels:
        rich.print(f"[dim]No labels in {repo}.[/dim]")
        return

    table = Table("#", "Name", "Color", "Description")
    for label in labels:
        color = label.get("color", "ffffff")
        table.add_row(
            str(label["id"]),
            f"[bold #{color} on #{color}]  [/bold #{color} on #{color}] {label['name']}",
            f"#{color}",
            label.get("description", "") or "",
        )
    rich.print(table)
