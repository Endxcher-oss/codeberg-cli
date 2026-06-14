from typing import Annotated

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import require_client
from xclif import Option, command


@command("create")
def _(
    type: Annotated[str, Option(description="Webhook type", name="type")] = "forgejo",
    url: Annotated[str, Option(description="Payload URL", name="url")] = "",
    events: Annotated[str, Option(description="Comma-separated events", name="events")] = "push",
    content_type: Annotated[str, Option(description="Content type", name="content-type")] = "json",
    secret: Annotated[str, Option(description="Webhook secret", name="secret")] = "",
    active: Annotated[bool, Option(description="Whether the webhook is active", name="active")] = True,
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """Create a repository webhook."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    if not url:
        rich.print("[bold red]Error:[/bold red] --url is required")
        return 1

    data = {
        "type": type,
        "active": active,
        "events": [e.strip() for e in events.split(",") if e.strip()],
        "config": {
            "url": url,
            "content_type": content_type,
            **({"secret": secret} if secret else {}),
        },
    }

    hook = client.post(f"/repos/{repo}/hooks", data=data)
    rich.print(f"[bold green]Created[/bold green] webhook #{hook['id']}")
