from typing import Annotated

import rich

from codeberg_cli.git import infer_repo
from codeberg_cli.helpers import is_json_mode, output, require_client
from xclif import Arg, Option, command


@command("by-tag")
def _(
    tag: Annotated[str, Arg(description="Tag name")],
    repo: Annotated[str, Option(description="Repository (owner/repo)", name="repo")] = "",
) -> None:
    """Get a release by tag name."""
    client = require_client()

    if not repo:
        inferred = infer_repo()
        if not inferred:
            rich.print("[bold red]Error:[/bold red] No repo specified and not in a git directory")
            return 1
        repo = inferred

    release = client.get(f"/repos/{repo}/releases/tags/{tag}")

    if is_json_mode():
        output(release)
        return

    rich.print(f"[bold]{release.get('name', release['tag_name'])}[/bold]")
    rich.print(f"  [dim]Tag:[/dim] {release['tag_name']}")
    rich.print(f"  [dim]Draft:[/dim] {release.get('draft', False)}")
    rich.print(f"  [dim]Prerelease:[/dim] {release.get('prerelease', False)}")

    if release.get("body"):
        rich.print()
        rich.print(release["body"])
