from typing import Annotated

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import require_client
from xclif import Arg, Option, command


@command("delete")
def _(
    index: Annotated[int, Arg(description="Issue number")],
    attachment_id: Annotated[int, Arg(description="Attachment ID")],
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """Delete an issue attachment."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    client.delete(f"/repos/{repo}/issues/{index}/assets/{attachment_id}")
    rich.print(f"[bold green]Deleted[/bold green] attachment #{attachment_id}")
