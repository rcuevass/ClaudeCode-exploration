"""Tests for check_readme_tree.py."""

import subprocess

import pytest

from check_readme_tree import compare, main, parse_tree_entries, top_level_entries

README = """# Demo

## Repository structure

```text
.
├── .claude/
│   └── agents/
│       └── code-reviewer.md  # nested lines must be ignored
├── README.md          # This file
└── app.py             # Example
```

## Next section
"""


def test_parse_tree_entries_keeps_only_top_level():
    assert parse_tree_entries(README) == {".claude", "README.md", "app.py"}


def test_parse_tree_entries_ignores_code_blocks_before_section():
    # A fenced block earlier in the README (e.g. install commands) must not be parsed.
    text = "```bash\n├── fake.py\n```\n" + README
    assert "fake.py" not in parse_tree_entries(text)


@pytest.mark.parametrize(
    "text",
    ["# No section here", "## Repository structure\n\nNo code block."],
)
def test_parse_tree_entries_rejects_malformed_readme(text):
    with pytest.raises(ValueError):
        parse_tree_entries(text)


def test_top_level_entries_collapses_folders():
    paths = [".claude/agents/a.md", ".claude/skills/x/SKILL.md", "README.md", ""]
    assert top_level_entries(paths) == {".claude", "README.md"}


def test_compare_reports_both_directions():
    missing, extra = compare({"README.md", "old.py"}, {"README.md", "new.py"})
    assert (missing, extra) == ({"new.py"}, {"old.py"})


def _make_repo(tmp_path, files):
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    for name, content in files.items():
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")


def test_main_passes_when_in_sync(tmp_path, capsys):
    _make_repo(tmp_path, {"README.md": README, "app.py": "", ".claude/agents/code-reviewer.md": ""})
    assert main(["--root", str(tmp_path)]) == 0
    assert "up to date" in capsys.readouterr().out


def test_main_reports_drift(tmp_path, capsys):
    _make_repo(tmp_path, {"README.md": README, "app.py": "", "extra.py": ""})
    assert main(["--root", str(tmp_path)]) == 1
    out = capsys.readouterr().out
    assert "missing from README: extra.py" in out
    assert "listed in README but not found: .claude" in out


def test_main_rejects_missing_readme(tmp_path):
    _make_repo(tmp_path, {"app.py": ""})
    with pytest.raises(SystemExit) as excinfo:
        main(["--root", str(tmp_path)])
    assert excinfo.value.code == 2
