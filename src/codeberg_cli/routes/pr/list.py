from typing import Annotated

import rich
from rich.table import Table

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import require_client
from codeberg_cli.client import DEFAULT_BASE_URL
from xclif import Option, WithConfig, command


@command("list", "ls")
def _(
    state: Annotated[str, Option(description="Filter by state: open, closed", name="state")] = "open",
    limit: Annotated[int, Option(description="Maximum PRs to show", name="limit")] = 30,
    base_url: WithConfig[str] = DEFAULT_BASE_URL,
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """List pull requests."""
    client = require_client(base_url=base_url)

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    pulls = client.get(f"/repos/{repo}/pulls", params={"state": state, "limit": limit, "page": 1})

    if not pulls:
        rich.print(f"[dim]No {state} PRs in {repo}.[/dim]")
        return

    table = Table("#", "Title", "Author", "Base \u2192 Head")
    for pr in pulls:
        table.add_row(
            str(pr["number"]),
            pr["title"],
            pr["user"]["login"],
            f"{pr['base']['ref']} \u2192 {pr['head']['ref']}",
        )
    rich.print(table)


