from typing import Annotated

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import is_json_mode, output, require_client
from xclif import Option, command


@command("create")
def _(
    remote: Annotated[str, Option(description="Remote repo address/URL to push to", name="remote")] = "",
    interval: Annotated[str, Option(description="Sync interval", name="interval")] = "8h0m0s",
    sync_on_commit: Annotated[bool, Option(description="Sync on commit", name="sync-on-commit")] = False,
    username: Annotated[str, Option(description="Remote username", name="username")] = "",
    password: Annotated[str, Option(description="Remote password", name="password")] = "",
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """Create a push mirror."""
    client = require_client()

    if not remote:
        rich.print("[bold red]Error:[/bold red] --remote is required")
        return 1

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    data = {
        "remote_address": remote,
        "interval": interval,
        "sync_on_commit": sync_on_commit,
        **({"remote_username": username} if username else {}),
        **({"remote_password": password} if password else {}),
    }

    result = client.post(f"/repos/{repo}/push_mirrors", data=data)
    remote_name = result.get("remote_name", "") if isinstance(result, dict) else ""
    if is_json_mode():
        output(result)
        return
    rich.print(f"[bold green]Created[/bold green] push mirror to {remote}"
               + (f" (remote name: {remote_name})" if remote_name else ""))
