from xclif import Command


def test_repo_wiki_commands_are_commands():
    from codeberg_cli.routes.repo.wiki import _ as group_cmd
    from codeberg_cli.routes.repo.wiki.list import _ as list_cmd
    from codeberg_cli.routes.repo.wiki.view import _ as view_cmd
    from codeberg_cli.routes.repo.wiki.create import _ as create_cmd
    from codeberg_cli.routes.repo.wiki.edit import _ as edit_cmd
    from codeberg_cli.routes.repo.wiki.delete import _ as delete_cmd

    for cmd in [group_cmd, list_cmd, view_cmd, create_cmd, edit_cmd, delete_cmd]:
        assert isinstance(cmd, Command)


def test_repo_wiki_group_name():
    from codeberg_cli.routes.repo.wiki import _ as cmd
    assert cmd.name == "wiki"


def test_repo_wiki_list_name_and_alias():
    from codeberg_cli.routes.repo.wiki.list import _ as cmd
    assert cmd.name == "list"
    assert "ls" in cmd.aliases


def test_repo_wiki_view_name():
    from codeberg_cli.routes.repo.wiki.view import _ as cmd
    assert cmd.name == "view"


def test_repo_wiki_create_name():
    from codeberg_cli.routes.repo.wiki.create import _ as cmd
    assert cmd.name == "create"


def test_repo_wiki_edit_name():
    from codeberg_cli.routes.repo.wiki.edit import _ as cmd
    assert cmd.name == "edit"


def test_repo_wiki_delete_name():
    from codeberg_cli.routes.repo.wiki.delete import _ as cmd
    assert cmd.name == "delete"
