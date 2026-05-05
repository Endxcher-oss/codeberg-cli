from typing import Annotated

import rich
from rich.table import Table

from codeberg_cli.helpers import require_client
from codeberg_cli.client import DEFAULT_BASE_URL
from xclif import Option, WithConfig, command


@command("list", "ls")
def _(
    limit: Annotated[int, Option(description="Maximum notifications to show", name="limit")] = 30,
    base_url: WithConfig[str] = DEFAULT_BASE_URL,
    all: Annotated[bool, Option(description="Show all notifications, not just unread", name="all")] = False,
) -> None:
    """List notifications."""
    client = require_client(base_url=base_url)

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
