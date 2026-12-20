#!/usr/bin/env python3
"""Local CI Pipeline Simulator (mimics what Jenkins or GitHub Actions runs).

Pipeline stages:
  Stage 1: Checkout Info   -> Print current Git branch & latest commit
  Stage 2: Lint Check      -> Run scripts/lint_check.py
  Stage 3: Unit Tests      -> Run unittest suite in tests/
  Stage 4: Merge Gate      -> APPROVE or BLOCK merging into `main`

Usage:
    python3 scripts/run_ci_check.py
"""

import subprocess
import sys
import time
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parent.parent


def banner(title: str) -> None:
    print()
    print("=" * 60)
    print(f"  {title}")
    print("=" * 60)


def run_step(name: str, command: list, cwd: Path = LAB_ROOT) -> bool:
    print(f"\n>>> STAGE: {name}")
    print(f"    Command: {' '.join(command)}")
    start = time.time()
    result = subprocess.run(command, cwd=str(cwd))
    elapsed = time.time() - start
    if result.returncode == 0:
        print(f"    Status : PASS ({elapsed:.2f}s)")
        return True
    print(f"    Status : FAIL (exit code {result.returncode}, {elapsed:.2f}s)")
    return False


def show_git_info() -> None:
    print("\n>>> STAGE: Checkout Info (Git Context)")
    try:
        branch = subprocess.check_output(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            cwd=str(LAB_ROOT),
            text=True,
        ).strip()
        commit = subprocess.check_output(
            ["git", "log", "-1", "--oneline"],
            cwd=str(LAB_ROOT),
            text=True,
        ).strip()
        print(f"    Branch : {branch}")
        print(f"    Commit : {commit}")
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("    (Git metadata unavailable)")


def main() -> int:
    banner("LOCAL CI PIPELINE SIMULATOR (Lesson 1)")
    show_git_info()

    stages = [
        ("Lint & Syntax Check", [sys.executable, str(LAB_ROOT / "scripts" / "lint_check.py")]),
        (
            "Unit Tests",
            [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
        ),
        # --- TRY IT #6 (Add an extra pipeline stage: Smoke Run) ---
        # Uncomment the tuple below and run:
        #   python3 scripts/run_ci_check.py
        # Expected: Runs app/calculator.py after tests pass!
        # ("Smoke Run", [sys.executable, str(LAB_ROOT / "app" / "calculator.py")]),
    ]

    for stage_name, cmd in stages:
        if not run_step(stage_name, cmd):
            banner("MERGE GATE: BLOCKED [X]")
            print(f"Reason: Stage '{stage_name}' failed.")
            print("Fix the issue, commit again, and re-run the pipeline.")
            return 1

    banner("MERGE GATE: PASSED [OK]")
    print("All automated checks succeeded. This change is safe to merge!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
