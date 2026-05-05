import webbrowser
from typing import Annotated

import rich
from rich.markup import escape

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import require_client
from codeberg_cli.client import DEFAULT_BASE_URL
from xclif import Arg, Option, WithConfig, command


@command("view")
def _(
    repo: Annotated[str, Option(description="Repository in owner/repo format")] = "",
    base_url: WithConfig[str] = DEFAULT_BASE_URL,
    web: Annotated[bool, Option(description="Open in browser", name="web")] = False,
) -> None:
    """View a repository."""
    client = require_client(base_url=base_url)

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    if web:
        webbrowser.open(f"https://codeberg.org/{repo}")
        return

    data = client.get(f"/repos/{repo}")

    rich.print(f"[bold]{data['full_name']}[/bold]")
    if data.get("description"):
        rich.print(escape(data["description"]))
    rich.print(f"  [dim]Stars:[/dim] {data.get('stars_count', 0)}  [dim]Forks:[/dim] {data.get('forks_count', 0)}")
    rich.print(f"  [dim]Language:[/dim] {data.get('language', 'N/A')}")
    rich.print(f"  [dim]Visibility:[/dim] {'Private' if data.get('private') else 'Public'}")
    rich.print(f"  [dim]URL:[/dim] https://codeberg.org/{repo}")


