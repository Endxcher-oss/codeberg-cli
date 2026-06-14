import base64
from typing import Annotated

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import require_client
from xclif import Arg, Option, command


@command("create")
def _(
    title: Annotated[str, Arg(description="Page title")],
    content: Annotated[str, Option(description="Page content", name="content")] = "",
    message: Annotated[str, Option(description="Commit message", name="message")] = "",
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """Create a wiki page."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    data: dict = {"title": title}
    if content:
        data["content_base64"] = base64.b64encode(content.encode()).decode()
    if message:
        data["message"] = message
    client.post(f"/repos/{repo}/wiki/new", data=data)
    rich.print(f"[bold green]Created[/bold green] wiki page '{title}'")
