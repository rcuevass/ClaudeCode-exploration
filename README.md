# ClaudeCode-exploration

A sandbox repository for exploring [Claude Code](https://docs.claude.com/en/docs/claude-code) capabilities.

## About

This repo is a safe place to experiment with Claude Code, from the CLI or the VS Code extension, without risking a real project. Use it to try features such as:

- Asking questions about a codebase and navigating it
- Creating and editing files from natural-language prompts
- Plan mode: reviewing a plan before any changes are made
- Git workflows: branching, committing, and opening pull requests
- Skills, slash commands, hooks, and MCP servers

## Getting started

### Prerequisites

- [Git](https://git-scm.com/)
- [uv](https://docs.astral.sh/uv/) and Python 3.12 or newer
- Claude Code: see the [installation guide](https://docs.claude.com/en/docs/claude-code)

### Clone the repository

```bash
git clone https://github.com/rcuevass/ClaudeCode-exploration.git
cd ClaudeCode-exploration
```

### Set up the environment

See [SETUP.md](SETUP.md) to create and activate the `claude-code-explore` virtual environment and install the dependencies.

### Launch Claude Code

- **Terminal:** run `claude` from the repository root.
- **VS Code:** open the folder and start the Claude Code extension.

## Ideas to try

- "Explain what's in this repository."
- "Create a small Python script that does X, with unit tests."
- Switch to plan mode and ask for a feature, then review the plan before approving it.
- Run `/init` to generate a `CLAUDE.md` with project guidance.
- Run `/code-review` on your changes before committing.
- Ask "Use the code-reviewer agent to review business_days.py" to try the project's read-only subagent.

## Repository structure

```text
.
├── .claude/
│   └── agents/
│       └── code-reviewer.md  # Read-only review subagent (bugs + readability)
├── .gitignore              # Python-oriented ignore rules
├── CLAUDE.md               # Project guidance loaded by Claude Code
├── LICENSE                 # MIT license
├── README.md               # This file
├── SETUP.md                # Environment setup guide (uv virtual environment)
├── pyproject.toml          # Project metadata and dependencies for uv
├── business_days.py        # Example script: count weekdays between two dates
├── test_business_days.py   # pytest tests for business_days.py
└── uv.lock                 # Pinned dependency versions (managed by uv)
```

## Branches

- `main`: the default branch
- `dev`: the working branch for experiments

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
