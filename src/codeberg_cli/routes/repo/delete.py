from typing import Annotated

import rich

from codeberg_cli.helpers import require_client
from codeberg_cli.client import DEFAULT_BASE_URL
from xclif import Arg, Option, WithConfig, command


@command("delete", "rm")
def _(
    repo: Annotated[str, Arg(description="Repository to delete")],
    base_url: WithConfig[str] = DEFAULT_BASE_URL,
    yes: Annotated[bool, Option(description="Skip confirmation")] = False,
) -> None:
    """Delete a repository."""
    client = require_client(base_url=base_url)

    if not yes:
        rich.print(f"[bold red]Warning:[/bold red] This will permanently delete [bold]{repo}[/bold]")
        confirm = input("Type the repo name to confirm: ").strip()
        if confirm != repo:
            rich.print("[dim]Aborted.[/dim]")
            return

    client.delete(f"/repos/{repo}")
    rich.print(f"[bold green]Deleted[/bold green] {repo}")


