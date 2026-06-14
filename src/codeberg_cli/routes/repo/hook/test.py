from typing import Annotated

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import require_client
from xclif import Arg, Option, command


@command("test")
def _(
    id: Annotated[int, Arg(description="Webhook ID")],
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """Trigger a test delivery for a repository webhook."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    client.post(f"/repos/{repo}/hooks/{id}/tests", data=None)
    rich.print(f"[bold green]Triggered[/bold green] test delivery for webhook #{id}")
