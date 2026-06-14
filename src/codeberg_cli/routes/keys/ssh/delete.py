from typing import Annotated

import rich

from codeberg_cli.helpers import require_client
from xclif import Arg, command


@command("delete")
def _(
    id: Annotated[int, Arg(description="SSH key ID")],
) -> None:
    """Delete an SSH key."""
    client = require_client()

    client.delete(f"/user/keys/{id}")
    rich.print(f"[bold green]Deleted SSH key[/bold green] #{id}")
