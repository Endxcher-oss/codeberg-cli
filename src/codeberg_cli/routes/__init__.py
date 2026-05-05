from typing import Annotated

from codeberg_cli.client import DEFAULT_BASE_URL
from xclif import Cascade, WithConfig, command


@command("cb")
def _(
    base_url: Annotated[str, WithConfig(), Cascade()] = DEFAULT_BASE_URL,
) -> None:
    """Interact with Codeberg or any Forgejo instance — manage repos, issues, PRs, releases, and more."""
