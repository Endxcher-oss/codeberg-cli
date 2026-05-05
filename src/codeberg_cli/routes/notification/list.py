from typing import Annotated

import rich
from rich.table import Table

from codeberg_cli.helpers import require_client
from xclif import Option, command


@command("list", "ls")
def _(
    limit: Annotated[int, Option(description="Maximum notifications to show", name="limit")] = 30,
    all: Annotated[bool, Option(description="Show all notifications, not just unread", name="all")] = False,
) -> None:
    """List notifications."""
    client = require_client()

    params: dict = {"limit": limit, "page": 1}
    if not all:
        params["status-types"] = "unread"

    notifications = client.get("/notifications", params=params)

    if not notifications:
        rich.print("[dim]No notifications.[/dim]")
        return

    table = Table("ID", "Type", "Subject", "Repo")
    for n in notifications:
        subject = n.get("subject", {})
        repo = n.get("repository", {})
        table.add_row(
            str(n["id"]),
            subject.get("type", ""),
            subject.get("title", ""),
            repo.get("full_name", ""),
        )
    rich.print(table)
