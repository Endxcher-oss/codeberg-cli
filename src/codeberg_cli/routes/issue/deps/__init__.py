from xclif import command


@command("deps")
def _() -> None:
    """Manage issue dependencies (blocked-by)."""
