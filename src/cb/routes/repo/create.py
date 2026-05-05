from typing import Annotated

import rich

from cb.helpers import require_client
from xclif import Arg, Option, command


@command("create")
def _(
    name: Annotated[str, Arg(description="Repository name")],
    org: Annotated[str, Option(description="Organization to create repo under", name="org")] = "",
    description: Annotated[str, Option(description="Repository description")] = "",
    private: Annotated[bool, Option(description="Make repository private")] = False,
) -> None:
    """Create a repository."""
    client = require_client()

    data = {
        "name": name,
        "description": description,
        "private": private,
        "auto_init": True,
    }

    if org:
        result = client.post(f"/orgs/{org}/repos", data=data)
        repo_url = f"https://codeberg.org/{org}/{name}"
    else:
        result = client.post("/user/repos", data=data)
        repo_url = f"https://codeberg.org/{result['owner']['login']}/{name}"

    rich.print(f"[bold green]Created repository[/bold green] {repo_url}")


cmd = _
