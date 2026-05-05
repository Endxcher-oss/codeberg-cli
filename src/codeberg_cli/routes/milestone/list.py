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
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
    base_url: WithConfig[str] = DEFAULT_BASE_URL,
    limit: Annotated[int, Option(description="Maximum milestones to show", name="limit")] = 30,
) -> None:
    """List milestones."""
    client = require_client(base_url=base_url)

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    milestones = client.get(f"/repos/{repo}/milestones", params={"state": state, "limit": limit})

    if not milestones:
        rich.print(f"[dim]No {state} milestones in {repo}.[/dim]")
        return

    table = Table("#", "Title", "State", "Open / Closed", "Due Date")
    for ms in milestones:
        state_color = "green" if ms["state"] == "open" else "red"
        due = ms.get("due_on", "") or ""
        if due:
            due = due[:10]
        table.add_row(
            str(ms["id"]),
            ms["title"],
            f"[{state_color}]{ms['state']}[/{state_color}]",
            f"{ms.get('open_issues', 0)} / {ms.get('closed_issues', 0)}",
            due,
        )
    rich.print(table)
