from xclif import Command


def test_pr_commands_are_commands():
    from cb.routes.pr.create import _ as cmd
    from cb.routes.pr.list import _ as list_cmd
    from cb.routes.pr.view import _ as view_cmd
    from cb.routes.pr.merge import _ as merge_cmd
    from cb.routes.pr.checkout import _ as checkout_cmd
    from cb.routes.pr.close import _ as close_cmd

    for cmd in [cmd, list_cmd, view_cmd, merge_cmd, checkout_cmd, close_cmd]:
        assert isinstance(cmd, Command)


def test_pr_checkout_has_alias():
    from cb.routes.pr.checkout import _ as cmd
    assert "co" in cmd.aliases


def test_pr_list_has_alias():
    from cb.routes.pr.list import _ as cmd
    assert "ls" in cmd.aliases
