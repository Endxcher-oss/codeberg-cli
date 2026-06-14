from typing import Annotated

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import print_table, require_client
from xclif import Option, command


@command("list", "ls")
def _(
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """List wiki pages."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    pages = client.get(f"/repos/{repo}/wiki/pages")

    if not pages:
        rich.print("[dim]No wiki pages.[/dim]")
        return

    rows = []
    json_rows = []
    for page in pages:
        last_commit = page.get("last_commit") or {}
        sha = last_commit.get("sha") or ""
        rows.append((page.get("title", ""), sha[:8] if sha else ""))
        json_rows.append({
            "title": page.get("title"),
            "sub_url": page.get("sub_url"),
            "last_commit": last_commit or None,
        })

    print_table(["Title", "Last Commit"], rows, json_data=json_rows)
