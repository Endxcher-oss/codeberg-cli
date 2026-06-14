from typing import Annotated

import rich

from codeberg_cli.helpers import require_client
from xclif import Option, command


@command("read")
def _(
    all: Annotated[bool, Option(description="Mark all notifications as read", name="all")] = False,
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """Mark notifications as read."""
    client = require_client()

    params = {"all": "true"} if all else None
    if repo:
        client.put(f"/repos/{repo}/notifications", params=params)
    else:
        client.put("/notifications", params=params)

    rich.print("[bold green]Marked[/bold green] notifications as read")
