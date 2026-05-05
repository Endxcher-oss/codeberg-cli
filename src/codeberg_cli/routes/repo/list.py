from typing import Annotated

import rich
from rich.table import Table

from codeberg_cli.helpers import require_client
from codeberg_cli.client import DEFAULT_BASE_URL
from xclif import Option, WithConfig, command


@command("list", "ls")
def _(
    owner: Annotated[str, Option(description="Owner (user or org)")] = "",
    base_url: WithConfig[str] = DEFAULT_BASE_URL,
    limit: Annotated[int, Option(description="Maximum number of repos")] = 30,
) -> None:
    """List repositories for a user or organization."""
    client = require_client(base_url=base_url)

    if owner:
        repos = client.get(f"/users/{owner}/repos", params={"limit": limit, "page": 1}, action=f"Fetching {owner}'s repositories")
    else:
        repos = client.get("/user/repos", params={"limit": limit, "page": 1}, action="Fetching your repositories")

    if not repos:
        rich.print("[dim]No repositories found.[/dim]")
        return

    table = Table("Name", "Visibility", "Description")
    for repo in repos:
        table.add_row(
            repo["full_name"],
            "[green]public[/green]" if not repo.get("private") else "[yellow]private[/yellow]",
            repo.get("description") or "",
        )
    rich.print(table)


