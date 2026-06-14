from typing import Annotated

import rich

from codeberg_cli.helpers import is_json_mode, output, require_client
from xclif import Arg, Option, command


@command("thread")
def _(
    id: Annotated[int, Arg(description="Thread ID")],
    read: Annotated[bool, Option(description="Mark the thread as read", name="read")] = False,
) -> None:
    """View or mark a notification thread."""
    client = require_client()

    if read:
        client.patch(f"/notifications/threads/{id}")
        rich.print(f"[bold green]Marked[/bold green] thread #{id} read")
        return

    thread = client.get(f"/notifications/threads/{id}")

    if is_json_mode():
        output(thread)
        return

    subject = thread.get("subject", {})
    repo = thread.get("repository", {})
    rich.print(f"[bold]#{thread['id']}[/bold] [bold]{subject.get('title', '')}[/bold]")
    rich.print(f"[dim]{subject.get('type', '')}[/dim] in [dim]{repo.get('full_name', '')}[/dim]")
