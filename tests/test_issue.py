from xclif import Command


def test_issue_commands_are_commands():
    from codeberg_cli.routes.issue.create import _ as cmd
    from codeberg_cli.routes.issue.list import _ as list_cmd
    from codeberg_cli.routes.issue.view import _ as view_cmd
    from codeberg_cli.routes.issue.close import _ as close_cmd
    from codeberg_cli.routes.issue.reopen import _ as reopen_cmd
    from codeberg_cli.routes.issue.comment import _ as comment_cmd
    from codeberg_cli.routes.issue.edit import _ as edit_cmd

    for cmd in [cmd, list_cmd, view_cmd, close_cmd, reopen_cmd, comment_cmd, edit_cmd]:
        assert isinstance(cmd, Command)


def test_issue_create_command_name():
    from codeberg_cli.routes.issue.create import _ as cmd
    assert cmd.name == "create"


def test_issue_list_has_alias():
    from codeberg_cli.routes.issue.list import _ as cmd
    assert "ls" in cmd.aliases


def test_issue_extra_commands_are_commands():
    from codeberg_cli.routes.issue.react import _ as react_cmd
    from codeberg_cli.routes.issue.reactions import _ as reactions_cmd
    from codeberg_cli.routes.issue.deps import _ as deps_cmd
    from codeberg_cli.routes.issue.deps.list import _ as deps_list_cmd
    from codeberg_cli.routes.issue.deps.add import _ as deps_add_cmd
    from codeberg_cli.routes.issue.deps.remove import _ as deps_remove_cmd
    from codeberg_cli.routes.issue.assets import _ as assets_cmd
    from codeberg_cli.routes.issue.assets.list import _ as assets_list_cmd
    from codeberg_cli.routes.issue.assets.upload import _ as assets_upload_cmd
    from codeberg_cli.routes.issue.assets.delete import _ as assets_delete_cmd

    for cmd in [
        react_cmd,
        reactions_cmd,
        deps_cmd,
        deps_list_cmd,
        deps_add_cmd,
        deps_remove_cmd,
        assets_cmd,
        assets_list_cmd,
        assets_upload_cmd,
        assets_delete_cmd,
    ]:
        assert isinstance(cmd, Command)


def test_issue_react_command_names():
    from codeberg_cli.routes.issue.react import _ as react_cmd
    from codeberg_cli.routes.issue.reactions import _ as reactions_cmd
    assert react_cmd.name == "react"
    assert reactions_cmd.name == "reactions"


def test_issue_deps_command_names():
    from codeberg_cli.routes.issue.deps import _ as deps_cmd
    from codeberg_cli.routes.issue.deps.list import _ as deps_list_cmd
    from codeberg_cli.routes.issue.deps.add import _ as deps_add_cmd
    from codeberg_cli.routes.issue.deps.remove import _ as deps_remove_cmd
    assert deps_cmd.name == "deps"
    assert deps_list_cmd.name == "list"
    assert "ls" in deps_list_cmd.aliases
    assert deps_add_cmd.name == "add"
    assert deps_remove_cmd.name == "remove"


def test_issue_assets_command_names():
    from codeberg_cli.routes.issue.assets import _ as assets_cmd
    from codeberg_cli.routes.issue.assets.list import _ as assets_list_cmd
    from codeberg_cli.routes.issue.assets.upload import _ as assets_upload_cmd
    from codeberg_cli.routes.issue.assets.delete import _ as assets_delete_cmd
    assert assets_cmd.name == "assets"
    assert assets_list_cmd.name == "list"
    assert "ls" in assets_list_cmd.aliases
    assert assets_upload_cmd.name == "upload"
    assert assets_delete_cmd.name == "delete"
