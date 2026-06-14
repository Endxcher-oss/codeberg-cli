from typing import Annotated

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import require_client
from xclif import Arg, Option, command


@command("review")
def _(
    id: Annotated[int, Arg(description="PR number")],
    approve: Annotated[bool, Option(description="Approve the pull request", name="approve")] = False,
    request_changes: Annotated[bool, Option(description="Request changes", name="request-changes")] = False,
    comment: Annotated[bool, Option(description="Submit a comment review", name="comment")] = False,
    body: Annotated[str, Option(description="Review body", name="body")] = "",
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """Submit a review on a pull request."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    if sum([approve, request_changes, comment]) > 1:
        rich.print("[bold red]Error:[/bold red] Choose at most one of --approve/--request-changes/--comment")
        return 1

    if approve:
        event = "APPROVED"
    elif request_changes:
        event = "REQUEST_CHANGES"
    elif comment:
        event = "COMMENT"
    else:
        rich.print("[bold red]Error:[/bold red] Specify one of --approve, --request-changes, or --comment")
        return 1

    client.post(f"/repos/{repo}/pulls/{id}/reviews", data={"event": event, "body": body})
    rich.print(f"[bold green]Submitted[/bold green] {event} review on PR #{id}")
