from codeberg_cli.client import Client, ClientError
from codeberg_cli.config import load_config


def get_authenticated_client(base_url: str | None = None) -> Client | None:
    """Return a Client if token is stored, else None."""
    config = load_config()
    token = config.get("token")
    if not token:
        return None
    return Client(token=token, base_url=base_url)


def require_client(base_url: str | None = None) -> Client:
    """Return an authenticated Client or print error and exit."""
    client = get_authenticated_client(base_url=base_url)
    if client is None:
        from xclif.errors import UsageError
        raise UsageError("Not logged in. Run 'cb auth login' first.")
    return client
