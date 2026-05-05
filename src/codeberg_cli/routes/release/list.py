from typing import Annotated

import rich
from rich.table import Table

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import require_client
from xclif import Option, command


@command("list", "ls")
def _(
    limit: Annotated[int, Option(description="Maximum releases to show", name="limit")] = 30,
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """List releases."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    releases = client.get(f"/repos/{repo}/releases", params={"limit": limit, "page": 1})

    if not releases:
        rich.print(f"[dim]No releases in {repo}.[/dim]")
        return

    table = Table("Tag", "Title", "Type", "Assets")
    for r in releases:
        release_type = "[yellow]draft[/yellow]" if r.get("draft") else "[cyan]prerelease[/cyan]" if r.get("prerelease") else "[green]release[/green]"
        table.add_row(
            r["tag_name"],
            r.get("name", ""),
            release_type,
            str(len(r.get("assets", []))),
        )
    rich.print(table)

