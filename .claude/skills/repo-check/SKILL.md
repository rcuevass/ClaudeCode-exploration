---
name: repo-check
description: Pre-commit check for this repo. Runs the tests, checks that the README "Repository structure" matches the files on disk, and drafts a commit message.
disable-model-invocation: true
allowed-tools: Bash(uv run pytest:*), Bash(uv run python:*), Bash(git status:*), Bash(git diff:*), Bash(git ls-files:*)
---

# Repo check

Run these steps in order from the repo root and report each result briefly.

1. **Tests**: run `uv run pytest -q`. The `testpaths` setting in `pyproject.toml` also covers
   this skill's helper tests, which pytest would otherwise skip because they live in a
   dot-folder. If anything fails, show the failures and stop.
2. **README structure**: run
   `uv run python .claude/skills/repo-check/scripts/check_readme_tree.py`.
   It compares the top-level entries in the README tree with tracked and untracked
   (non-ignored) files. Exit code 1 means drift: list what is missing from or extra in the
   README and propose the exact lines to add or remove, aligned like the existing entries.
3. **Commit message**: read `git status` and `git diff` (plus `git diff --cached`). If there is
   nothing to commit, say so. Otherwise draft one commit message: an imperative subject of 72
   characters or fewer, a blank line, and a body that explains *why* the change was made.
4. Never stage, commit, or push. Show the message and wait for the user to decide.
