from typing import Annotated

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import require_client
from xclif import Arg, Option, command


@command("add")
def _(
    index: Annotated[int, Arg(description="Issue number")],
    depends_on: Annotated[int, Arg(description="Issue number this one depends on")],
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """Add a dependency to an issue."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    client.post(f"/repos/{repo}/issues/{index}/dependencies", data={"index": depends_on})
    rich.print(f"[bold green]Issue[/bold green] #{index} now depends on #{depends_on}")
