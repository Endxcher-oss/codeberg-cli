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
    """List issue attachments."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    assets = client.get(f"/repos/{repo}/issues/{index}/assets")

    if not assets:
        rich.print("[dim]No attachments.[/dim]")
        return

    rows = []
    json_rows = []
    for asset in assets:
        rows.append((
            str(asset["id"]),
            asset["name"],
            str(asset.get("size", "")),
            asset.get("browser_download_url", ""),
        ))
        json_rows.append({
            "id": asset["id"],
            "name": asset["name"],
            "size": asset.get("size"),
            "browser_download_url": asset.get("browser_download_url"),
        })

    print_table(["ID", "Name", "Size", "Download"], rows, json_data=json_rows)
