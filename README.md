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
- Python 3 (the `.gitignore` is set up for Python projects)
- Claude Code: see the [installation guide](https://docs.claude.com/en/docs/claude-code)

### Clone the repository

```bash
git clone https://github.com/rcuevass/ClaudeCode-exploration.git
cd ClaudeCode-exploration
```

### Launch Claude Code

- **Terminal:** run `claude` from the repository root.
- **VS Code:** open the folder and start the Claude Code extension.

## Ideas to try

- "Explain what's in this repository."
- "Create a small Python script that does X, with unit tests."
- Switch to plan mode and ask for a feature, then review the plan before approving it.
- Run `/init` to generate a `CLAUDE.md` with project guidance.
- Run `/code-review` on your changes before committing.

## Repository structure

```text
.
├── .gitignore   # Python-oriented ignore rules
├── CLAUDE.md    # Project guidance loaded by Claude Code
├── LICENSE      # MIT license
└── README.md    # This file
```

## Branches

- `main`: the default branch
- `dev`: the working branch for experiments

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
