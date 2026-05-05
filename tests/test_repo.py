from xclif import Command


def test_repo_commands_are_commands():
    from cb.routes.repo.create import _ as create_cmd
    from cb.routes.repo.clone import _ as clone_cmd
    from cb.routes.repo.list import _ as list_cmd
    from cb.routes.repo.view import _ as view_cmd
    from cb.routes.repo.fork import _ as fork_cmd
    from cb.routes.repo.delete import _ as delete_cmd

    for cmd in [create_cmd, clone_cmd, list_cmd, view_cmd, fork_cmd, delete_cmd]:
        assert isinstance(cmd, Command)


def test_repo_create_command_name():
    from cb.routes.repo.create import _ as cmd
    assert cmd.name == "create"


def test_repo_clone_command_name():
    from cb.routes.repo.clone import _ as cmd
    assert cmd.name == "clone"


def test_repo_list_has_alias():
    from cb.routes.repo.list import _ as cmd
    assert "ls" in cmd.aliases
