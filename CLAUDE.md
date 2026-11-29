# CLAUDE.md

Guidance for Claude Code when working in this repository.

## Purpose

This is a sandbox for experimenting with Claude Code. Nothing here is production code, so it is fine to try things out, but keep changes small and easy to review.

## Stack

- Python 3 (the `.gitignore` is Python-oriented).
- There is no application code, dependency manifest, or test suite yet.
- Prefer the standard library. If you add a script, add `pytest` tests next to it (for example `test_<name>.py`).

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
