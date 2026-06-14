import rich

from codeberg_cli.helpers import print_table, require_client
from xclif import command


@command("list", "ls")
def _() -> None:
    """List your SSH keys."""
    client = require_client()

    keys = client.get("/user/keys")

    if not keys:
        rich.print("[dim]No SSH keys.[/dim]")
        return

    rows = []
    json_rows = []
    for key in keys:
        rows.append((str(key["id"]), key.get("title", ""), key.get("fingerprint", "")))
        json_rows.append({
            "id": key["id"],
            "title": key.get("title"),
            "fingerprint": key.get("fingerprint"),
            "created_at": key.get("created_at"),
        })

    print_table(["ID", "Title", "Fingerprint"], rows, json_data=json_rows)
