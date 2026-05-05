import webbrowser
from typing import Annotated

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import require_client
from codeberg_cli.client import DEFAULT_BASE_URL
from xclif import Arg, Option, WithConfig, command


@command("view")
def _(
    id: Annotated[int, Arg(description="PR number")],
    web: Annotated[bool, Option(description="Open in browser", name="web")] = False,
    base_url: WithConfig[str] = DEFAULT_BASE_URL,
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """View a pull request."""
    client = require_client(base_url=base_url)

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    if web:
        webbrowser.open(f"https://codeberg.org/{repo}/pulls/{id}")
        return

    pr = client.get(f"/repos/{repo}/pulls/{id}")

    state_color = "green" if pr["state"] == "open" else "red"
    merged = "[bold magenta]MERGED[/bold magenta] " if pr.get("merged") else ""
    rich.print(f"[bold]#{pr['number']}[/bold] [bold]{pr['title']}[/bold]")
    rich.print(f"{merged}[{state_color}]{pr['state']}[/{state_color}] [dim]by {pr['user']['login']}[/dim]")
    rich.print(f"  [dim]{pr['base']['ref']}[/dim] \u2190 [dim]{pr['head']['ref']}[/dim]")
    if pr.get("body"):
        rich.print()
        rich.print(pr["body"])


