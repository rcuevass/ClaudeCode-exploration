# Setup guide

This guide sets up a local development environment for this repository using [uv](https://docs.astral.sh/uv/) and a virtual environment named `claude-code-explore`.

Dependencies are declared in [pyproject.toml](pyproject.toml): the project needs Python 3.12 or newer, has no runtime dependencies, and has a `dev` group containing `pytest`.

## Prerequisites

- [Git](https://git-scm.com/)
- [uv](https://docs.astral.sh/uv/getting-started/installation/). Check it is installed:

  ```bash
  uv --version
  ```

- Python 3.12 or newer. If you don't have it, uv can install it:

  ```bash
  uv python install 3.12
  ```

## 1. Clone the repository

```bash
git clone https://github.com/rcuevass/ClaudeCode-exploration.git
cd ClaudeCode-exploration
```

## 2. Create the virtual environment

From the repository root:

```bash
uv venv claude-code-explore --python 3.12
```

This creates a `claude-code-explore/` folder in the repository. It is listed in `.gitignore`, so it is never committed.

## 3. Activate the virtual environment

Run the command for your shell:

| Shell | Command |
| --- | --- |
| PowerShell | `.\claude-code-explore\Scripts\Activate.ps1` |
| Command Prompt | `claude-code-explore\Scripts\activate.bat` |
| Git Bash | `source claude-code-explore/Scripts/activate` |
| macOS / Linux | `source claude-code-explore/bin/activate` |

When it is active, your prompt starts with `(claude-code-explore)`. To double-check, run:

```bash
python -c "import sys; print(sys.prefix)"
```

The printed path should end in `claude-code-explore`.

> **PowerShell blocks the script?** If you see an error saying running scripts is disabled, allow local scripts for your user once, then activate again:
>
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
> ```

## 4. Install the dependencies

With the environment active:

```bash
uv sync --active
```

This installs everything in `pyproject.toml`, including the `dev` group (pytest), and creates or uses `uv.lock` so everyone gets the same versions.

The `--active` flag matters: without it, uv ignores the activated environment and creates a separate `.venv` folder instead.

## 5. Check that everything works

```bash
pytest -q
python business_days.py 2026-11-02 2026-11-16
```

The tests should pass, and the script should print `10`.

## Day-to-day use

- **Add a dependency:** `uv add <package>` (or `uv add --dev <package>` for development-only tools), then run `uv sync --active`.
- **Deactivate the environment:** `deactivate`
- **Start over:** delete the `claude-code-explore` folder and repeat steps 2 to 4.

### Optional: skip `--active`

If you'd rather not type `--active` every time, set the `UV_PROJECT_ENVIRONMENT` variable so uv always uses this environment, then plain `uv sync` and `uv run` work:

| Shell | Command |
| --- | --- |
| PowerShell | `$env:UV_PROJECT_ENVIRONMENT = "claude-code-explore"` |
| Command Prompt | `set UV_PROJECT_ENVIRONMENT=claude-code-explore` |
| Bash / macOS / Linux | `export UV_PROJECT_ENVIRONMENT=claude-code-explore` |

These commands only last for the current terminal session. Add the line to your shell profile to make it permanent.
