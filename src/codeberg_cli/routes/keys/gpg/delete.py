from typing import Annotated

import rich

from codeberg_cli.helpers import require_client
from xclif import Arg, command


@command("delete")
def _(
    id: Annotated[int, Arg(description="GPG key ID")],
) -> None:
    """Delete a GPG key."""
    client = require_client()

    client.delete(f"/user/gpg_keys/{id}")
    rich.print(f"[bold green]Deleted GPG key[/bold green] #{id}")
