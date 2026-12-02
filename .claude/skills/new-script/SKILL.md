---
name: new-script
description: Scaffold a new standalone Python script in this repo with pytest tests and a README update. Use when the user asks to add or create a new script, utility or example.
argument-hint: <what the script should do>
---

# New script

Create a standalone script that follows this repo's conventions (see `CLAUDE.md` and the
reference pair `business_days.py` / `test_business_days.py`).

Request: $ARGUMENTS

## Steps

1. Pick a short snake_case name from the request. If the purpose is unclear, ask one question
   before writing anything.
2. Create `<name>.py` in the repo root from [templates/script.py.tmpl](templates/script.py.tmpl):
   - Standard library only. If a dependency is truly needed, ask first and add it with `uv add`.
   - Google-style docstrings on the module and on every public function.
   - Comments explain *why* (constraints, trade-offs), never restate the code.
   - Keep the `main(argv) -> int` entry point so the CLI can be tested; validate input with
     `argparse` and report bad input via `parser.error(...)` rather than a traceback.
3. Create `test_<name>.py` next to it from
   [templates/test_script.py.tmpl](templates/test_script.py.tmpl). Cover a normal case, edge
   cases (empty input, boundaries), the error path, and `main()` with valid and invalid
   arguments.
4. Run `uv run pytest -q` and fix any failure before reporting.
5. Add both files to the "Repository structure" tree in `README.md`, with a short `#` comment
   aligned like the existing entries.
6. Do not commit. Report the files created and the test result.

Replace every `{{placeholder}}` in the templates; none may remain in the output.
