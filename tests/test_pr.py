from xclif import Command


def test_pr_commands_are_commands():
    from codeberg_cli.routes.pr.create import _ as cmd
    from codeberg_cli.routes.pr.list import _ as list_cmd
    from codeberg_cli.routes.pr.view import _ as view_cmd
    from codeberg_cli.routes.pr.merge import _ as merge_cmd
    from codeberg_cli.routes.pr.checkout import _ as checkout_cmd
    from codeberg_cli.routes.pr.close import _ as close_cmd
    from codeberg_cli.routes.pr.comment import _ as comment_cmd
    from codeberg_cli.routes.pr.edit import _ as edit_cmd

    for cmd in [cmd, list_cmd, view_cmd, merge_cmd, checkout_cmd, close_cmd, comment_cmd, edit_cmd]:
        assert isinstance(cmd, Command)


def test_pr_checkout_has_alias():
    from codeberg_cli.routes.pr.checkout import _ as cmd
    assert "co" in cmd.aliases


def test_pr_list_has_alias():
    from codeberg_cli.routes.pr.list import _ as cmd
    assert "ls" in cmd.aliases


def test_pr_review_commands_are_commands():
    from codeberg_cli.routes.pr.review import _ as review_cmd
    from codeberg_cli.routes.pr.reviews import _ as reviews_cmd
    from codeberg_cli.routes.pr.status import _ as status_cmd

    for cmd in [review_cmd, reviews_cmd, status_cmd]:
        assert isinstance(cmd, Command)


def test_pr_review_name():
    from codeberg_cli.routes.pr.review import _ as cmd
    assert cmd.name == "review"


def test_pr_reviews_name():
    from codeberg_cli.routes.pr.reviews import _ as cmd
    assert cmd.name == "reviews"


def test_pr_status_name():
    from codeberg_cli.routes.pr.status import _ as cmd
    assert cmd.name == "status"
