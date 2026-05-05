from typing import Annotated

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import require_client
from codeberg_cli.client import DEFAULT_BASE_URL
from xclif import Arg, Option, WithConfig, command


@command("close")
def _(
    id: Annotated[int, Arg(description="PR number")],
    base_url: WithConfig[str] = DEFAULT_BASE_URL,
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """Close a pull request without merging."""
    client = require_client(base_url=base_url)

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    client.patch(f"/repos/{repo}/pulls/{id}", data={"state": "closed"})
    rich.print(f"[bold green]Closed[/bold green] PR #{id} in {repo}")


