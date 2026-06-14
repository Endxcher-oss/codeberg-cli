from xclif import Command


def test_keys_commands_are_commands():
    from codeberg_cli.routes.keys.ssh.list import _ as ssh_list_cmd
    from codeberg_cli.routes.keys.ssh.add import _ as ssh_add_cmd
    from codeberg_cli.routes.keys.ssh.delete import _ as ssh_delete_cmd
    from codeberg_cli.routes.keys.gpg.list import _ as gpg_list_cmd
    from codeberg_cli.routes.keys.gpg.add import _ as gpg_add_cmd
    from codeberg_cli.routes.keys.gpg.delete import _ as gpg_delete_cmd

    for cmd in [ssh_list_cmd, ssh_add_cmd, ssh_delete_cmd, gpg_list_cmd, gpg_add_cmd, gpg_delete_cmd]:
        assert isinstance(cmd, Command)


def test_keys_ssh_command_names():
    from codeberg_cli.routes.keys.ssh.list import _ as list_cmd
    from codeberg_cli.routes.keys.ssh.add import _ as add_cmd
    from codeberg_cli.routes.keys.ssh.delete import _ as delete_cmd

    assert list_cmd.name == "list"
    assert add_cmd.name == "add"
    assert delete_cmd.name == "delete"
    assert "ls" in list_cmd.aliases


def test_keys_gpg_command_names():
    from codeberg_cli.routes.keys.gpg.list import _ as list_cmd
    from codeberg_cli.routes.keys.gpg.add import _ as add_cmd
    from codeberg_cli.routes.keys.gpg.delete import _ as delete_cmd

    assert list_cmd.name == "list"
    assert add_cmd.name == "add"
    assert delete_cmd.name == "delete"
    assert "ls" in list_cmd.aliases
