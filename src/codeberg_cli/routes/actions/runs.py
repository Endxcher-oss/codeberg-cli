from typing import Annotated

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import print_table, require_client
from xclif import Option, command

from codeberg_cli.routes.actions._format import actions_request, list_runs, normalize_run


@command("runs")
def _(
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
    limit: Annotated[int, Option(description="Maximum runs to show", name="limit")] = 20,
) -> None:
    """List action runs for a repository."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    response = actions_request(
        repo,
        lambda: client.get(f"/repos/{repo}/actions/runs", params={"limit": limit, "page": 1}),
    )
    runs = list_runs(response)

    if not runs:
        rich.print(f"[dim]No action runs in {repo}.[/dim]")
        return

    rows = []
    json_rows = []
    for run in runs:
        normalized = normalize_run(run)
        rows.append((
            str(normalized["id"]),
            normalized["title"][:72],
            normalized["status"],
            normalized["event"],
        ))
        json_rows.append(normalized)

    print_table(
        ["ID", "Title", "Status", "Event"],
        rows,
        json_data=json_rows,
    )
