import base64
from typing import Annotated
from urllib.parse import quote

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import require_client
from xclif import Arg, Option, command


@command("edit")
def _(
    page: Annotated[str, Arg(description="Page name")],
    title: Annotated[str, Option(description="New page title", name="title")] = "",
    content: Annotated[str, Option(description="New page content", name="content")] = "",
    message: Annotated[str, Option(description="Commit message", name="message")] = "",
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """Edit a wiki page."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    data = {}
    if title:
        data["title"] = title
    if content:
        data["content_base64"] = base64.b64encode(content.encode()).decode()
    if message:
        data["message"] = message

    client.patch(f"/repos/{repo}/wiki/page/{quote(page, safe='')}", data=data)
    rich.print(f"[bold green]Updated[/bold green] wiki page '{page}'")
