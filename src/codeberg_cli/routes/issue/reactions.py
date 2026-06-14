from typing import Annotated

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import print_table, require_client
from xclif import Arg, Option, command


@command("reactions")
def _(
    index: Annotated[int, Arg(description="Issue number")],
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """List reactions on an issue."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    reactions = client.get(f"/repos/{repo}/issues/{index}/reactions")

    if not reactions:
        rich.print("[dim]No reactions.[/dim]")
        return

    rows = []
    json_rows = []
    for reaction in reactions:
        user = (reaction.get("user") or {}).get("login", "")
        content = reaction.get("content", "")
        rows.append((user, content))
        json_rows.append({"user": user, "content": content})

    print_table(["User", "Reaction"], rows, json_data=json_rows)
