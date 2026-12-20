# Lesson 1 Hands-On Lab: Local CI, Git Hooks & Jenkinsfile

This mini project lets you experience **automated commit & merge checking** right on your machine—without needing to install or run a Jenkins server yet.

## What's Inside

| Path | Purpose |
| --- | --- |
| `app/calculator.py` | Small Python app (`add`, `subtract`, `multiply`, `divide`) |
| `tests/test_calculator.py` | Automated unit tests using Python's built-in `unittest` |
| `scripts/lint_check.py` | Lightweight syntax & formatting checker (no `pip install` needed) |
| `scripts/run_ci_check.py` | Local CI simulator that mimics Jenkins stages + Merge Gate |
| `hooks/pre-commit` | Git hook that blocks commits when lint or tests fail |
| `hooks/commit-msg` | Git hook that checks commit message format (Conventional Commits) |
| `scripts/install_hooks.sh` | Helper script to install the sample hooks into `.git/hooks/` |
| `ci-configs/Jenkinsfile` | Same pipeline written for Jenkins (Declarative Pipeline) |
| `ci-configs/github-actions-ci.yml` | Same pipeline written for GitHub Actions (for comparison) |

---

## Uncomment-to-Test Experiments (`TRY IT #1` – `#6`)

Everything passes out of the box. To see each CI/CD check in action, just **uncomment** the marked lines, **run** the command, observe the result, and **re-comment** when done:

| # | Where to Uncomment | Command to Run | What You Will See |
| --- | --- | --- | --- |
| **#1** | `app/calculator.py` (`return a - b`, comment out `return a + b`) | `python3 scripts/run_ci_check.py` | Lint passes, Unit Tests **FAIL** → `MERGE GATE: BLOCKED [X]` |
| **#2** | `app/calculator.py` (`breakpoint()`) | `python3 scripts/run_ci_check.py` | Lint **FAILS** right away; Unit Tests are skipped (fail-fast!) |
| **#3** | `scripts/lint_check.py` (custom `print(` rule) | `python3 scripts/lint_check.py` | Shows how teams enforce their own custom code rules |
| **#4** | `app/calculator.py` (`power()`) + `tests/test_calculator.py` (`test_power()`) | `python3 scripts/run_ci_check.py` | Test-first demo: try uncommenting only the test first, then add `power()`! |
| **#5** | `tests/test_calculator.py` (`test_intentional_fail()`) | `python3 scripts/run_ci_check.py` | Failing assertion (`2 + 2 != 5`) blocks merge |
| **#6** | `scripts/run_ci_check.py` (`"Smoke Run"` stage) | `python3 scripts/run_ci_check.py` | Adds a 3rd stage running `calculator.py` (compare with `Jenkinsfile` & `github-actions-ci.yml`) |

---

## Exercise 1 — Run the Passing CI Pipeline

Open your terminal in this `lab/` folder and run:

```bash
cd lesson-01-cicd-basics-git-jenkins/lab
python3 scripts/run_ci_check.py
```

Expected result:
- Stage 1 (`Checkout Info`) prints your current Git branch & latest commit
- Stage 2 (`Lint & Syntax Check`) prints `PASSED`
- Stage 3 (`Unit Tests`) runs 5 tests and passes
- Final result: `MERGE GATE: PASSED [OK]`

---

## Exercise 2 — Break a Test (`TRY IT #1`)

1. Open `app/calculator.py`, find `# --- TRY IT #1 ---`, comment out `return a + b`, and uncomment `# return a - b`.
2. Run:
   ```bash
   python3 scripts/run_ci_check.py
   ```
3. Notice it stops and prints `MERGE GATE: BLOCKED [X]`. That is the exact job of Jenkins / GitHub Actions on a Pull Request!
4. Re-comment `# return a - b` and restore `return a + b`, then re-run to confirm green again.

---

## Exercise 3 — Break the Linter (`TRY IT #2` & `#3`)

1. Open `app/calculator.py`, find `# --- TRY IT #2 ---`, and uncomment `# breakpoint()`.
2. Run `python3 scripts/run_ci_check.py` — notice Lint fails immediately and Unit Tests are skipped (**fail-fast**).
3. Re-comment `# breakpoint()`.
4. Optionally try `TRY IT #3` in `scripts/lint_check.py` to add your own custom rule flagging `print(` in `app/`.

---

## Exercise 4 — Automate Your Commits with Git Hooks (Optional)

Try installing the sample Git hooks so checks run **automatically** every time you run `git commit`:

```bash
sh scripts/install_hooks.sh
```

Then test on a practice branch (never test directly on `main`!):

```bash
git checkout -b practice/lesson-01
# Test bad commit message (will be blocked by commit-msg hook):
git commit --allow-empty -m "update stuff"

# Test good commit message (will pass commit-msg hook):
git commit --allow-empty -m "chore: test Lesson 1 hooks"
```

When you're done experimenting, switch back to `main`:

```bash
git checkout main
```

---

## Exercise 5 — Read `Jenkinsfile` vs `github-actions-ci.yml`

Open both files inside `ci-configs/` side by side:
- Notice how **both** run the exact same two commands: `lint_check.py` and `unittest discover`.
- Only the wrapper syntax differs: **Groovy** for Jenkins vs **YAML** for GitHub Actions.
- Lesson 2 & Lesson 3 will dive deeper into Git branching/PRs and writing real Jenkins pipelines!
