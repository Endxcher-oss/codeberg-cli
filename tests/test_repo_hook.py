from xclif import Command


def test_repo_hook_commands_are_commands():
    from codeberg_cli.routes.repo.hook import _ as group_cmd
    from codeberg_cli.routes.repo.hook.list import _ as list_cmd
    from codeberg_cli.routes.repo.hook.view import _ as view_cmd
    from codeberg_cli.routes.repo.hook.create import _ as create_cmd
    from codeberg_cli.routes.repo.hook.delete import _ as delete_cmd
    from codeberg_cli.routes.repo.hook.test import _ as test_cmd

    for cmd in [group_cmd, list_cmd, view_cmd, create_cmd, delete_cmd, test_cmd]:
        assert isinstance(cmd, Command)


def test_repo_hook_group_name():
    from codeberg_cli.routes.repo.hook import _ as cmd
    assert cmd.name == "hook"


def test_repo_hook_list_name_and_alias():
    from codeberg_cli.routes.repo.hook.list import _ as cmd
    assert cmd.name == "list"
    assert "ls" in cmd.aliases


def test_repo_hook_view_name():
    from codeberg_cli.routes.repo.hook.view import _ as cmd
    assert cmd.name == "view"


def test_repo_hook_create_name():
    from codeberg_cli.routes.repo.hook.create import _ as cmd
    assert cmd.name == "create"


def test_repo_hook_delete_name():
    from codeberg_cli.routes.repo.hook.delete import _ as cmd
    assert cmd.name == "delete"


def test_repo_hook_test_name():
    from codeberg_cli.routes.repo.hook.test import _ as cmd
    assert cmd.name == "test"
