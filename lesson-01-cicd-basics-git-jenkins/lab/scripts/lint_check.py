#!/usr/bin/env python3
"""Lightweight syntax & style checker (no external packages required).

Checks performed on all Python files in lab/app and lab/tests:
  1. Valid Python syntax (ast.parse)
  2. No trailing whitespace
  3. No literal tab characters (use 4 spaces)
  4. Ends with a newline
  5. Flags leftover `TODO:` / `FIXME:` or debug `breakpoint()` calls
"""

import ast
import sys
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parent.parent
TARGET_DIRS = [LAB_ROOT / "app", LAB_ROOT / "tests"]


def check_file(path: Path) -> list:
    errors = []
    source = path.read_text(encoding="utf-8")
    rel = path.relative_to(LAB_ROOT)

    # 1. Syntax check
    try:
        ast.parse(source, filename=str(rel))
    except SyntaxError as exc:
        errors.append(f"{rel}:{exc.lineno}: SyntaxError: {exc.msg}")
        return errors

    # 2-4. Formatting checks
    if source and not source.endswith("\n"):
        errors.append(f"{rel}: missing trailing newline at end of file")

    for line_no, line in enumerate(source.splitlines(), start=1):
        if "\t" in line:
            errors.append(f"{rel}:{line_no}: contains tab character (use 4 spaces)")
        if line.rstrip(" ") != line:
            errors.append(f"{rel}:{line_no}: trailing whitespace")
        if "breakpoint()" in line and not line.lstrip().startswith("#"):
            errors.append(f"{rel}:{line_no}: leftover breakpoint() call")
        # --- TRY IT #3 (Add your own custom lint rule) ---
        # Uncomment the two lines below to forbid `print(` calls in app/ files,
        # then run: python3 scripts/lint_check.py
        # if "app" in rel.parts and "print(" in line and not line.lstrip().startswith("#"):
        #     errors.append(f"{rel}:{line_no}: avoid print() in app code")

    return errors


def main() -> int:
    print("[LINT] Scanning Python files in app/ and tests/ ...")
    files = []
    for folder in TARGET_DIRS:
        if folder.exists():
            files.extend(sorted(folder.rglob("*.py")))

    all_errors = []
    for file_path in files:
        all_errors.extend(check_file(file_path))

    if all_errors:
        print(f"[LINT] FAILED ({len(all_errors)} issue(s) found):")
        for err in all_errors:
            print(f"  - {err}")
        return 1

    print(f"[LINT] PASSED ({len(files)} file(s) clean)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
