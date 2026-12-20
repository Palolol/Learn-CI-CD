# Lesson 2 Hands-On Lab: Branching, PR Guards & Alert-to-Auto-Fix Rules

Inspired by **"From Alert to Auto-Fix"** (Kim Ang Kheang / TFDevs, CODE-C 2026).  
Everything runs **locally with zero pip installs** and **passes out of the box**!

## Run the Passing Baseline

```bash
cd lesson-02-branching-prs-autofix/lab
python3 scripts/run_lesson2_checks.py
```

Expected output:
- Stage 1 classifies `TypeError` → `defect` / `SEV3` / `R1 (Fix PR)` *(plain code, no AI)*
- Stage 2 approves **Gate 1** (policy rules pass)
- Stage 3 scrubs email, IP, phone, token, `user_id`, cookies, and `request_body`
- Stage 4 approves **Gate 2 PR Guard** (2 files, under 150 lines, no deny-listed paths)
- Stage 5 passes all matrix unit tests → **`GATE 2: READY FOR HUMAN REVIEW [OK]`**

---

## Uncomment-to-Test Experiments (`TRY IT #1` – `#5`)

Just **uncomment** the marked lines, **run** `python3 scripts/run_lesson2_checks.py`, see what happens, and **re-comment** when done:

| # | File to Uncomment | What You Will See |
| --- | --- | --- |
| **#1** | `app/classifier.py` (`if events >= 1:`) | Weakening Gate 1 lets low-persistence errors through — unit test catches it! |
| **#2** | `app/scrubber.py` (comment out the `user_id` rule) | Unit test fails immediately because PII (`u-9988`) leaked into the bundle! |
| **#3** | `tests/test_autofix_rules.py` (`test_regression_example_missing_guard`) | **Red-then-green** demo: failing test blocks merge until you add the mapping in `INCIDENT_TABLE`! |
| **#4** | `sample_payloads/sample_pr_diff.txt` (`+++ b/payments/checkout.py`) | **Gate 2** immediately blocks the PR because `payments/` is on the deny-list! |
| **#5** | `scripts/run_lesson2_checks.py` (`AUTOFIRE_MODE = "off"`) | Kill switch stops the pipeline safely *before* any AI call or cost! |

---

## Quick Git Branching Practice (Optional)

Try practicing the safe **`feature/` → `develop` → `main`** branching habit:

```bash
git checkout -b feature/practice-lesson-02
# Make a tiny experiment, run run_lesson2_checks.py, then switch back:
git checkout main
```
