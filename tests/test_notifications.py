from xclif import Command


def test_notify_commands_are_commands():
    from codeberg_cli.routes.notify.list import _ as list_cmd
    from codeberg_cli.routes.notify.read import _ as read_cmd
    from codeberg_cli.routes.notify.thread import _ as thread_cmd

    for cmd in [list_cmd, read_cmd, thread_cmd]:
        assert isinstance(cmd, Command)


def test_notify_list_name_and_alias():
    from codeberg_cli.routes.notify.list import _ as cmd
    assert cmd.name == "list"
    assert "notifications" in cmd.aliases


def test_notify_read_name():
    from codeberg_cli.routes.notify.read import _ as cmd
    assert cmd.name == "read"


def test_notify_thread_name():
    from codeberg_cli.routes.notify.thread import _ as cmd
    assert cmd.name == "thread"
