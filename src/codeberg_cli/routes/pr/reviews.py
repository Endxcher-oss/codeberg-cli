from typing import Annotated

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import print_table, require_client
from xclif import Arg, Option, command


@command("reviews")
def _(
    id: Annotated[int, Arg(description="PR number")],
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """List reviews on a pull request."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    reviews = client.get(f"/repos/{repo}/pulls/{id}/reviews")

    if not reviews:
        rich.print(f"[dim]No reviews on PR #{id}.[/dim]")
        return

    rows = []
    json_rows = []
    for review in reviews:
        reviewer = (review.get("user") or {}).get("login", "")
        rows.append((
            str(review["id"]),
            reviewer,
            review.get("state", ""),
            review.get("submitted_at", ""),
        ))
        json_rows.append({
            "id": review["id"],
            "reviewer": reviewer,
            "state": review.get("state"),
            "submitted_at": review.get("submitted_at"),
        })

    print_table(["ID", "Reviewer", "State", "Submitted"], rows, json_data=json_rows)
