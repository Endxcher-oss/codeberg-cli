from typing import Annotated

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import require_client
from xclif import Arg, Option, command


@command("react")
def _(
    index: Annotated[int, Arg(description="Issue number")],
    content: Annotated[str, Arg(description="Reaction emoji, e.g. +1, -1, heart, laugh")],
    remove: Annotated[bool, Option(description="Remove the reaction instead of adding it", name="remove")] = False,
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """Add or remove a reaction on an issue."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    if remove:
        response = client._client.request(
            "DELETE",
            f"/repos/{repo}/issues/{index}/reactions",
            json={"content": content},
        )
        if not response.is_success:
            msg = response.json().get("message", "unknown error") if response.text else "unknown error"
            rich.print(f"[bold red]Error:[/bold red] {response.status_code} {msg}")
            return 1
        rich.print(f"[bold green]Removed[/bold green] reaction :{content}:")
    else:
        client.post(f"/repos/{repo}/issues/{index}/reactions", data={"content": content})
        rich.print(f"[bold green]Added[/bold green] reaction :{content}:")
