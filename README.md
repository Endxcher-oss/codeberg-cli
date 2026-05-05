# cb — A Codeberg CLI

[![CI](https://github.com/ThatXliner/cb/actions/workflows/ci.yml/badge.svg)](https://github.com/ThatXliner/cb/actions/workflows/ci.yml) [![PyPI - Python Version](https://img.shields.io/pypi/pyversions/cb-cli)](https://pypi.org/project/cb-cli)
[![PyPI](https://img.shields.io/pypi/v/cb-cli)](https://pypi.org/project/cb-cli)
[![PyPI - License](https://img.shields.io/pypi/l/cb-cli)](#license)

`cb` is a native CLI for [Codeberg](https://codeberg.org) (a [Forgejo](https://forgejo.org) instance) — think `gh` for Codeberg. Built with [Xclif](https://xclif.readthedocs.io).

```text
# One-time setup
cb auth login

# Work with repos, issues, PRs, releases
cb repo list
cb issue create --title "Fix the thing"
cb pr create --base main --head fix
cb release create v0.2.0
```

## Install

```bash
pip install cb-cli  # or: uv tool install cb-cli
```

Or from source:

```bash
git clone https://codeberg.org/ThatXliner/cb
cd cb
uv tool install .
```

## Quickstart

```bash
# Authenticate (tokens at https://codeberg.org/user/settings/applications)
cb auth login

# Who am I?
cb auth whoami

# List your repos
cb repo list

# Clone one
cb repo clone ThatXliner/cb

# Open an issue
cb issue create --title "suggestion" --body "what about..."
```

## Commands

### `cb auth` — authentication

| Command | Description |
|---------|-------------|
| `login` | Store a Codeberg access token |
| `logout` | Remove stored credentials |
| `status` | Show login state |
| `whoami` | Print current username |

### `cb repo` — repositories

Infer `owner/repo` from `git remote origin`. Override with `--repo`.

| Command | Description |
|---------|-------------|
| `create` | Create a repo (`--org`, `--private`, `--description`) |
| `list` | List repos for a user or org |
| `clone` | Clone via `git clone` |
| `view` | Show repo details (`--web` to open browser) |
| `fork` | Fork a repo |
| `delete` | Delete a repo (requires confirmation) |

### `cb issue` — issues

| Command | Description |
|---------|-------------|
| `create` | Create an issue (omit `--body` to open `$EDITOR`) |
| `list` | List issues (filter by `--state`, `--label`, `--author`) |
| `view` | View an issue with comments (`--web`) |
| `close` | Close an issue |
| `reopen` | Reopen a closed issue |

### `cb pr` — pull requests

| Command | Description |
|---------|-------------|
| `create` | Open a PR (omit `--body` to open `$EDITOR`) |
| `list` | List PRs (alias: `ls`) |
| `view` | View a PR (`--web`) |
| `merge` | Merge with `--style merge|rebase|squash` |
| `checkout` | Fetch and checkout a PR locally (alias: `co`) |
| `close` | Close without merging |

### `cb release` — releases

| Command | Description |
|---------|-------------|
| `create` | Tag a release (`--prerelease`, `--draft`) |
| `list` | List releases |
| `view` | View a release (`--web`) |
| `upload` | Attach a file to a release |

### `cb api` — raw API access

```bash
cb api GET /version
cb api POST /repos/owner/repo/issues --data '{"title": "hi"}'
```

## Config

Token stored in `$XDG_CONFIG_HOME/cb/config.toml` (managed by `cb auth login` / `cb auth logout`).

## Why cb?

Codeberg doesn't have an official CLI. Existing tools either target GitHub's API or require generic HTTP wrappers. `cb` is purpose-built:

- **Native Codeberg** — talks to `codeberg.org/api/v1`, handles auth, repo inference, error messages
- **Minimal** — one binary, no plugins, no daemon
- **Directory-routed** — commands map to files, adding a subcommand is creating a file

## License

Unlicense — public domain.
