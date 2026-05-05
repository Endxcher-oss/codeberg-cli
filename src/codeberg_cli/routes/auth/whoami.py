import rich

from codeberg_cli.client import DEFAULT_BASE_URL
from codeberg_cli.helpers import require_client
from xclif import WithConfig, command


@command("whoami")
def _(
    base_url: WithConfig[str] = DEFAULT_BASE_URL,
) -> None:
    """Print the current authenticated user's username."""
    client = require_client(base_url=base_url)
    user = client.get("/user")
    print(user["login"])
