from pathlib import Path
from typing import Annotated

import rich

from codeberg_cli.helpers import require_client
from xclif import Arg, Option, command


@command("add")
def _(
    armored_key: Annotated[str, Option(description="The armored public GPG key", name="armored-key")] = "",
    key_file: Annotated[str, Option(description="Read the armored public key from a file path", name="key-file")] = "",
) -> None:
    """Add a GPG key."""
    client = require_client()

    value = armored_key
    if key_file:
        file_path = Path(key_file)
        if not file_path.exists():
            rich.print(f"[bold red]Error:[/bold red] File not found: {key_file}")
            return 1
        value = file_path.read_text().strip()

    if not value:
        rich.print("[bold red]Error:[/bold red] No key provided (pass an armored_key argument or --key-file)")
        return 1

    result = client.post("/user/gpg_keys", data={"armored_public_key": value})
    rich.print(f"[bold green]Added GPG key[/bold green] #{result['id']}")
