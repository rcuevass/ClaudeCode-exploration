# CLAUDE.md

Guidance for Claude Code when working in this repository.

## Purpose

This is a sandbox for experimenting with Claude Code. Nothing here is production code, so it is fine to try things out, but keep changes small and easy to review.

## Stack

- Python 3.12+, managed with [uv](https://docs.astral.sh/uv/). Dependencies live in `pyproject.toml`; `uv.lock` pins versions and is committed.
- The local virtual environment is `claude-code-explore/` (gitignored). See `SETUP.md` to create and activate it.
- Install or update dependencies with `uv sync --active`; add new ones with `uv add <pkg>` (or `uv add --dev <pkg>`). Don't use `pip install` directly.
- Prefer the standard library. If you add a script, add `pytest` tests next to it (for example `test_<name>.py`) and run them with `pytest -q`.

## Environment

- Windows 11. Shells available: PowerShell and Git Bash.
- Use forward-slash paths in Bash and quote paths that contain spaces.

## Git workflow

- `main` is the default branch; `dev` is the working branch for experiments.
- Do the work on `dev` (or a feature branch) and open pull requests into `main`.
- Commit or push only when asked.

## Conventions

- When adding or removing top-level files, update the "Repository structure" section of `README.md`.
- Personal, machine-specific notes go in `CLAUDE.local.md` (gitignored), not in this file.
