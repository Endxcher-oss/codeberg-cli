from pathlib import Path
from typing import Annotated

import rich

from codeberg_cli.helpers import require_client
from xclif import Arg, Option, command


@command("add")
def _(
    title: Annotated[str, Arg(description="Title for the SSH key")],
    key: Annotated[str, Option(description="The public key string", name="key")] = "",
    key_file: Annotated[str, Option(description="Read the public key from a file path", name="key-file")] = "",
) -> None:
    """Add an SSH key."""
    client = require_client()

    if key_file:
        file_path = Path(key_file)
        if not file_path.exists():
            rich.print(f"[bold red]Error:[/bold red] File not found: {key_file}")
            return 1
        key = file_path.read_text().strip()

    if not key:
        rich.print("[bold red]Error:[/bold red] No key provided (pass a key argument or --key-file)")
        return 1

    result = client.post("/user/keys", data={"title": title, "key": key})
    rich.print(f"[bold green]Added SSH key[/bold green] #{result['id']}")
