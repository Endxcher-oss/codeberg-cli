from typing import Annotated

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import is_json_mode, output, require_client
from xclif import Arg, Option, command


@command("view")
def _(
    id: Annotated[int, Arg(description="Webhook ID")],
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """View a repository webhook."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    hook = client.get(f"/repos/{repo}/hooks/{id}")

    if is_json_mode():
        output(hook)
        return

    rich.print(f"[bold]#{hook['id']}[/bold] [bold]{hook.get('type', '')}[/bold]")
    rich.print(f"  active: {hook.get('active')}")
    rich.print(f"  events: {', '.join(hook.get('events') or [])}")
    rich.print(f"  url: {hook.get('url', '')}")
    rich.print(f"  content_type: {hook.get('content_type', '')}")
