"""Check that README.md's "Repository structure" tree lists every top-level entry.

The project convention is to update that tree whenever a top-level file or folder is added or
removed. This script compares the tree with the files git knows about and exits with status 1
when they disagree, so it can be used from a skill, a hook, or CI.

Usage:
    python check_readme_tree.py [--root PATH]
"""

import argparse
import re
import subprocess
import sys
from collections.abc import Iterable
from pathlib import Path

SECTION_HEADING = "## Repository structure"

# Top-level tree lines start at column 0 with a branch connector; nested lines start with
# "│" or spaces, so they never match and a folder counts as a single entry.
_TOP_LEVEL_LINE = re.compile(r"^[├└]── (\S+)")


def parse_tree_entries(readme_text: str) -> set[str]:
    """Return the top-level names listed in the README's repository structure tree.

    Args:
        readme_text: Full contents of README.md.

    Returns:
        The top-level file and folder names, with any trailing "/" removed.

    Raises:
        ValueError: If the section or its fenced code block is missing.
    """
    _, found, after_heading = readme_text.partition(SECTION_HEADING)
    if not found:
        raise ValueError(f'README has no "{SECTION_HEADING}" section')

    block = re.search(r"```[^\n]*\n(.*?)```", after_heading, re.DOTALL)
    if block is None:
        raise ValueError("repository structure section has no fenced code block")

    entries = set()
    for line in block.group(1).splitlines():
        match = _TOP_LEVEL_LINE.match(line)
        if match:
            entries.add(match.group(1).rstrip("/"))
    return entries


def top_level_entries(paths: Iterable[str]) -> set[str]:
    """Reduce repository-relative paths to their first path component.

    Args:
        paths: Paths as printed by git, using "/" as the separator.

    Returns:
        The distinct top-level names.
    """
    return {path.split("/", 1)[0] for path in paths if path}


def compare(documented: set[str], on_disk: set[str]) -> tuple[set[str], set[str]]:
    """Compare documented entries with the entries that exist.

    Args:
        documented: Names listed in the README tree.
        on_disk: Names git reports as tracked or untracked but not ignored.

    Returns:
        A ``(missing, extra)`` pair: names absent from the README, and names the README lists
        that no longer exist.
    """
    return on_disk - documented, documented - on_disk


def git_files(root: Path) -> list[str]:
    """List tracked and untracked, non-ignored files under ``root``.

    Untracked files are included because the check is meant to run before committing, when new
    files are not tracked yet.

    Args:
        root: The repository root.

    Returns:
        Repository-relative paths.

    Raises:
        subprocess.CalledProcessError: If git fails, for example outside a repository.
    """
    result = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
        cwd=root,
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout.splitlines()


def main(argv: list[str] | None = None) -> int:
    """Run the check and print any drift.

    Args:
        argv: Arguments without the program name; defaults to ``sys.argv[1:]``.

    Returns:
        0 when the README matches, 1 when it has drifted.
    """
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    args = parser.parse_args(argv)

    try:
        documented = parse_tree_entries((args.root / "README.md").read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))

    missing, extra = compare(documented, top_level_entries(git_files(args.root)))
    if not missing and not extra:
        print("README repository structure is up to date.")
        return 0

    for name in sorted(missing):
        print(f"missing from README: {name}")
    for name in sorted(extra):
        print(f"listed in README but not found: {name}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
