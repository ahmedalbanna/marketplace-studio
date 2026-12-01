"""Rebuild all generated marketplace artifacts and prove they are reproducible."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent

GENERATED_PATHSPECS = [
    "*_page.json",
    "*_update.json",
    "*_page.json.mjs",
    "store_file.json",
    "file_doc.json",
    "theme_file.json",
]


def run(args: list[str], *, quiet: bool = True) -> None:
    result = subprocess.run(args, cwd=HERE, text=True, capture_output=True)
    if result.returncode:
        print(f"FAIL: {' '.join(args)}")
        if result.stdout:
            print(result.stdout)
        if result.stderr:
            print(result.stderr, file=sys.stderr)
        raise SystemExit(result.returncode)
    if not quiet:
        print("ok:", " ".join(args))


def main() -> int:
    for script in sorted(HERE.glob("build_*.py")):
        run([sys.executable, script.name])

    for script in ("make_updates.py", "make_store_file.py", "make_file_doc.py", "make_theme_file.py", "validate.py"):
        run([sys.executable, script])

    for script in sorted(HERE.glob("*_page.json.mjs")):
        run(["node", "--check", script.name])

    diff = subprocess.run(
        ["git", "diff", "--exit-code", "--", *GENERATED_PATHSPECS],
        cwd=HERE,
        text=True,
        capture_output=True,
    )
    if diff.returncode:
        print("FAIL: regenerated artifacts differ from HEAD")
        if diff.stdout:
            print(diff.stdout)
        if diff.stderr:
            print(diff.stderr, file=sys.stderr)
        return 1

    print("verify: all generated artifacts are reproducible")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
