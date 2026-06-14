import base64
from typing import Annotated
from urllib.parse import quote

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import is_json_mode, output, require_client
from xclif import Arg, Option, command


@command("view")
def _(
    page: Annotated[str, Arg(description="Page name")],
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """View a wiki page."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    resp = client.get(f"/repos/{repo}/wiki/page/{quote(page, safe='')}")

    if is_json_mode():
        output(resp)
        return

    rich.print(f"[bold]{resp.get('title', page)}[/bold]")
    text = base64.b64decode(resp["content_base64"]).decode("utf-8", "replace")
    rich.print(text)
