from typing import Annotated

import rich
from rich.table import Table

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import require_client
from xclif import Option, command


@command("list", "ls")
def _(
    state: Annotated[str, Option(description="Filter by state: open, closed", name="state")] = "open",
    label: Annotated[str, Option(description="Filter by label", name="label")] = "",
    limit: Annotated[int, Option(description="Maximum issues to show", name="limit")] = 30,
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """List issues."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    params = {"state": state, "limit": limit, "page": 1, "type": "issues"}
    if label:
        params["labels"] = label

    issues = client.get(f"/repos/{repo}/issues", params=params)

    if not issues:
        rich.print(f"[dim]No {state} issues in {repo}.[/dim]")
        return

    table = Table("#", "Title", "Author", "Labels")
    for issue in issues:
        labels_str = ", ".join(l["name"] for l in (issue.get("labels") or []))
        table.add_row(
            str(issue["number"]),
            issue["title"],
            issue["user"]["login"],
            labels_str,
        )
    rich.print(table)


