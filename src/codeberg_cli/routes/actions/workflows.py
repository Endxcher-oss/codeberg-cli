from typing import Annotated

import rich

from codeberg_cli.client import ClientError
from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import print_table, require_client
from xclif import Option, command


@command("workflows")
def _(
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
    ref: Annotated[str, Option(description="Branch or ref", name="ref")] = "",
) -> None:
    """List workflows for a repository."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    params = {}
    if ref:
        params["ref"] = ref

    try:
        workflows = client.get(
            f"/repos/{repo}/contents/.forgejo/workflows",
            params=params,
            action="Fetching workflow files",
        )
    except ClientError as exc:
        if str(exc).startswith("404 "):
            rich.print(f"[dim]No workflows in {repo}.[/dim]")
            return
        raise

    if not workflows:
        rich.print(f"[dim]No workflows in {repo}.[/dim]")
        return
    if not isinstance(workflows, list):
        rich.print(f"[dim]No workflows in {repo}.[/dim]")
        return

    rows = []
    json_rows = []
    for wf in workflows:
        if wf.get("type") != "file":
            continue
        rows.append((wf["name"], wf.get("path", ""), str(wf.get("size", ""))))
        json_rows.append({
            "filename": wf["name"],
            "path": wf.get("path", ""),
            "size": wf.get("size"),
        })

    if not rows:
        rich.print(f"[dim]No workflows in {repo}.[/dim]")
        return

    print_table(
        ["Filename", "Path", "Size"],
        rows,
        json_data=json_rows,
    )
