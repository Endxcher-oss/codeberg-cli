from typing import Annotated

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import print_table, require_client
from xclif import Arg, Option, command


@command("list", "ls")
def _(
    index: Annotated[int, Arg(description="Issue number")],
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """List issue dependencies."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    deps = client.get(f"/repos/{repo}/issues/{index}/dependencies")

    if not deps:
        rich.print("[dim]No dependencies.[/dim]")
        return

    rows = []
    json_rows = []
    for dep in deps:
        rows.append((str(dep["number"]), dep["title"], dep.get("state", "")))
        json_rows.append({
            "number": dep["number"],
            "title": dep["title"],
            "state": dep.get("state"),
        })

    print_table(["#", "Title", "State"], rows, json_data=json_rows)
