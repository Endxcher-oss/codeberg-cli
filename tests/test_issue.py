from xclif import Command


def test_issue_commands_are_commands():
    from cb.routes.issue.create import _ as cmd
    from cb.routes.issue.list import _ as list_cmd
    from cb.routes.issue.view import _ as view_cmd
    from cb.routes.issue.close import _ as close_cmd
    from cb.routes.issue.reopen import _ as reopen_cmd

    for cmd in [cmd, list_cmd, view_cmd, close_cmd, reopen_cmd]:
        assert isinstance(cmd, Command)


def test_issue_create_command_name():
    from cb.routes.issue.create import _ as cmd
    assert cmd.name == "create"


def test_issue_list_has_alias():
    from cb.routes.issue.list import _ as cmd
    assert "ls" in cmd.aliases
