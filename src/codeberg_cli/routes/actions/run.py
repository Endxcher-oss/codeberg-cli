from typing import Annotated

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import is_json_mode, output, require_client
from xclif import Arg, Option, command

from codeberg_cli.routes.actions._format import normalize_run


@command("run")
def _(
    run_id: Annotated[int, Arg(description="Run ID")],
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """View details of a specific action run."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    from codeberg_cli.client import ClientError
    from xclif.errors import UsageError

    try:
        run = client.get(f"/repos/{repo}/actions/runs/{run_id}")
    except ClientError as exc:
        if exc.status_code == 404:
            raise UsageError(
                f"No run #{run_id} found in {repo}.",
                hint="Check the run ID with 'cb actions runs', or Actions may be disabled for this repository.",
            ) from exc
        raise

    if is_json_mode():
        output(run)
        return

    normalized = normalize_run(run)
    commit = normalized["commit"] or "?"

    rich.print(f"[bold]Run #{normalized['id']}:[/bold] {normalized['title']}")
    rich.print(f"  Status:      {normalized['status']}")
    rich.print(f"  Event:       {normalized['event']}")
    rich.print(f"  Workflow:    {normalized['workflow_id'] or '?'}")
    rich.print(f"  Ref:         {normalized['ref'] or '?'}")
    rich.print(f"  Commit:      {commit[:12]}")
    rich.print(f"  Created:     {normalized['created'] or '?'}")
    rich.print(f"  Updated:     {normalized['updated'] or '?'}")
    if normalized["html_url"]:
        rich.print(f"  URL:         {normalized['html_url']}")
