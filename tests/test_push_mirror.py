from xclif import Command


def test_push_mirror_commands_are_commands():
    from codeberg_cli.routes.repo.mirror.list import _ as list_cmd
    from codeberg_cli.routes.repo.mirror.create import _ as create_cmd
    from codeberg_cli.routes.repo.mirror.delete import _ as delete_cmd
    from codeberg_cli.routes.repo.mirror.sync import _ as sync_cmd

    for cmd in [list_cmd, create_cmd, delete_cmd, sync_cmd]:
        assert isinstance(cmd, Command)


def test_push_mirror_group_is_command():
    from codeberg_cli.routes.repo.mirror import _ as cmd
    assert isinstance(cmd, Command)
    assert cmd.name == "mirror"


def test_push_mirror_list_name_and_alias():
    from codeberg_cli.routes.repo.mirror.list import _ as cmd
    assert cmd.name == "list"
    assert "ls" in cmd.aliases


def test_push_mirror_create_name():
    from codeberg_cli.routes.repo.mirror.create import _ as cmd
    assert cmd.name == "create"


def test_push_mirror_delete_name():
    from codeberg_cli.routes.repo.mirror.delete import _ as cmd
    assert cmd.name == "delete"


def test_push_mirror_sync_name():
    from codeberg_cli.routes.repo.mirror.sync import _ as cmd
    assert cmd.name == "sync"
