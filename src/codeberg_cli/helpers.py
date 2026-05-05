from codeberg_cli.client import Client, ClientError, DEFAULT_BASE_URL
from codeberg_cli.config import load_config


def get_base_url() -> str:
    """Get the web base URL from cascading CLI context or default."""
    from xclif.context import get_context

    try:
        ctx = get_context()
        raw = ctx.get("base_url", DEFAULT_BASE_URL)
    except RuntimeError:
        raw = DEFAULT_BASE_URL

    # Normalize: ensure scheme, strip API path suffix for backward compat
    if "://" not in raw:
        raw = "https://" + raw
    raw = raw.rstrip("/")
    if raw.endswith("/api/v1"):
        raw = raw[:-7]
    return raw


def get_web_base_url() -> str:
    """Derive the web UI base URL from the API base URL."""
    return get_base_url()


def get_authenticated_client(base_url: str | None = None) -> Client | None:
    """Return a Client if token is stored, else None."""
    config = load_config()
    token = config.get("token")
    if not token:
        return None
    return Client(token=token, base_url=base_url or get_base_url())


def require_client(base_url: str | None = None) -> Client:
    """Return an authenticated Client or print error and exit."""
    client = get_authenticated_client(base_url=base_url)
    if client is None:
        from xclif.errors import UsageError

        raise UsageError("Not logged in. Run 'cb auth login' first.")
    return client
