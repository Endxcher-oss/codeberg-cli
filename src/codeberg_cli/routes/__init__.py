from xclif import command


@command("cb")
def _() -> None:
    """Interact with Codeberg or any Forgejo instance — manage repos, issues, PRs, releases, and more."""
