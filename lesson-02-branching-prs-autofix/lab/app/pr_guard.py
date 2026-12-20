"""Gate 2 PR Guard: enforces physical safety boundaries on every PR diff.

Core lesson ("Make the boundary physical"):
  - Don't just ask an AI "please don't touch workflows or payments."
  - Enforce a hard deny-list + line cap (150) + file cap (5) in CI code!
"""

MAX_FILES = 5
MAX_LINES_CHANGED = 150

# Paths an automated PR is NEVER allowed to touch
DENY_PREFIXES = (
    ".github/workflows/",
    "k8s/",
    "auth/",
    "payments/",
    "infra/",
)
DENY_FILENAMES = (
    "package-lock.json",
    "pnpm-lock.yaml",
    "requirements.txt",
    "Jenkinsfile",
)


def parse_diff_stats(diff_text: str) -> tuple:
    """Return (files_touched: list[str], lines_changed: int)."""
    files = []
    lines_changed = 0
    for line in diff_text.splitlines():
        if line.startswith("+++ b/"):
            files.append(line[len("+++ b/"):].strip())
        elif (line.startswith("+") and not line.startswith("+++")) or (
            line.startswith("-") and not line.startswith("---")
        ):
            lines_changed += 1
    return files, lines_changed


def check_pr_diff(diff_text: str) -> tuple:
    """Check a PR diff against Gate 2 guardrails.

    Returns (allowed: bool, violations: list[str]).
    """
    files, lines_changed = parse_diff_stats(diff_text)
    violations = []

    if len(files) > MAX_FILES:
        violations.append(f"Too many files changed: {len(files)} > {MAX_FILES}")

    if lines_changed > MAX_LINES_CHANGED:
        violations.append(f"Too many lines changed: {lines_changed} > {MAX_LINES_CHANGED}")

    for path in files:
        if any(path.startswith(prefix) for prefix in DENY_PREFIXES):
            violations.append(f"Forbidden path touched (deny-list): {path}")
        if path.rsplit("/", 1)[-1] in DENY_FILENAMES:
            violations.append(f"Forbidden dependency/CI file touched: {path}")

    return len(violations) == 0, violations
