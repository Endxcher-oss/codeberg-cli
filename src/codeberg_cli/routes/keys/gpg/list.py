import rich

from codeberg_cli.helpers import print_table, require_client
from xclif import command


@command("list", "ls")
def _() -> None:
    """List your GPG keys."""
    client = require_client()

    keys = client.get("/user/gpg_keys")

    if not keys:
        rich.print("[dim]No GPG keys.[/dim]")
        return

    rows = []
    json_rows = []
    for key in keys:
        rows.append((str(key["id"]), key.get("key_id", ""), str(key.get("can_sign", False))))
        json_rows.append({
            "id": key["id"],
            "key_id": key.get("key_id"),
            "can_sign": key.get("can_sign"),
            "created_at": key.get("created_at"),
        })

    print_table(["ID", "Key ID", "Can Sign"], rows, json_data=json_rows)
