from typing import Annotated

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import require_client
from xclif import Arg, Option, command


@command("remove")
def _(
    index: Annotated[int, Arg(description="Issue number")],
    depends_on: Annotated[int, Arg(description="Issue number this one depends on")],
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """Remove a dependency from an issue."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    response = client._client.request(
        "DELETE",
        f"/repos/{repo}/issues/{index}/dependencies",
        json={"index": depends_on},
    )
    if not response.is_success:
        msg = response.json().get("message", "unknown error") if response.text else "unknown error"
        rich.print(f"[bold red]Error:[/bold red] {response.status_code} {msg}")
        return 1

    rich.print(f"[bold green]Removed[/bold green] dependency #{depends_on} from issue #{index}")
