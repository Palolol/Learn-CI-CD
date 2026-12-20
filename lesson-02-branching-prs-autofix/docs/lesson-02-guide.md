# Lesson 2: Git Branching, Pull Requests & Guarded Auto-Fix Pipelines

> **Course Progress:** Lesson 2 of 5  
> **Real-World Case Study:** Inspired by **"From Alert to Auto-Fix"** (Kim Ang Kheang / TFDevs, CODE-C 2026)  
> **Core Goal:** Learn how **branches, Pull Requests, branch protection, and plain-code guardrails** let teams safely automate bug triage and even AI-proposed Draft PRs — without risking production!

---

## 1. Git Branching Strategy (`feature/` → `develop` → `main`)

In Lesson 1 you worked on one branch and saw how CI checks a commit. In real projects, teams protect production by separating branches by **trust level**:

| Branch | Purpose | Who Can Merge? |
| --- | --- | --- |
| `feature/*` or `claude/*` | Temporary branch for one change or automated fix | Developer or sandboxed runner pushes here |
| `develop` | Integration branch for staging / `dev` testing | Only via **Pull Request** + passing CI |
| `main` | Production branch (`prod`) | Only via **PR from `develop`** + human approval (**Gate 2**) |

> **Why this matters for automation:** Even an AI auto-fix agent pushes ONLY to its own branch (e.g., `claude/incident-42`) and opens a **Draft PR into `develop`** — never pushing straight to `main`!

---

## 2. Case Study: "From Alert to Auto-Fix" Architecture

This real-world homelab & production architecture shows how **CI/CD + GitHub Actions + AI** fit together safely:

```mermaid
flowchart LR
    A["1. Alert Fires (Prod / K3s)"] --> B["2. Plain Code: Classify & Rank"]
    B --> C["3. Gate 1: Policy or Human Tap"]
    C --> D["4. scrubBundle (No PII, <= 60 KB)"]
    D --> E["5. GitHub Issue (incident-fix)"]
    E --> F["6. Sandboxed Runner (No Secrets/LAN)"]
    F --> G["7. AI Agent -> Failing Test + Fix"]
    G --> H["8. Draft PR (<= 150 lines, <= 5 files)"]
    H --> I["9. Gate 2: CI Guard + Human Review"]
```

### The 4 Golden Rules
1. **Code first, AI last:** Plain deterministic code handles classification, severity, deduplication, scrubbing, lint, and unit tests. The AI model runs in **only one narrow spot** (`R1: Fix PR`).
2. **Make boundaries physical (not just prompts):** Enforce real limits in infrastructure and CI — firewall blocks LAN/DBs, runner holds no prod secrets, deny-list blocks editing workflows/auth/payments/k8s, and size caps enforce `≤ 150` lines and `≤ 5` files.
3. **Two human gates (AI proposes, humans decide):**
   - **Gate 1 (Start):** strict policy rules (`5` events, `2` users, `3` IPs, `10`-min wait) OR a human clicking `[Propose fix]`.
   - **Gate 2 (Merge):** Draft PR with a **red-then-green** regression test + CI checks + **human review**. No auto-merge, no AI deploy!
4. **Failure path matters more than happy path:** When the deck's first live run failed (`docker pull minio/minio` access denied), **nothing unsafe happened** — model skipped, zero cost, clean error report, sandbox removed.

---

## 3. Plain-Code Triage: 10 Types, `severity()` & 5 Lanes (`R0`–`R4`)

Instead of asking an AI *"is this serious?"*, deterministic tables and pure functions return the exact same answer every time:

- **10 Incident Types:** `abuse`, `security`, `regression`, `defect`, `performance`, `dependency`, `infra`, `data`, `domain`, `noise`.
- **AI-Eligible Types:** **ONLY `defect` and `regression`** (bugs a small code diff can fix). Everything else stays with runbooks, diagnostics, or humans!
- **4 Severities:** `SEV1` (wake human, 15 min) · `SEV2` (1 hour) · `SEV3` (next working day — **cap for dev except `security`!**) · `SEV4` (noise / daily digest).
- **5 Response Lanes (`R0`–`R4`):**
  - `R0`: **Runbook** — written human procedure (no model)
  - `R1`: **Fix PR** — **the only lane with an AI model!**
  - `R2`: **Diagnose** — templated explanation (human decides)
  - `R3`: **Human-led** — security, data, money, every `SEV1`
  - `R4`: **Suppress** — harmless noise, auto-resolved

---

## 4. Scrubbing Before Anything Leaves Production (`scrubBundle()`)

Before an error log ever reaches a GitHub Issue or an AI API, plain code:
1. **Drops forbidden keys:** `request_body`, `cookies`, `query_values`, `authorization`.
2. **Redacts PII & secrets:** emails, IP addresses, phone numbers, Bearer/API tokens, and `user_id` values.
3. **Caps size:** max **60 KB** (prevents huge log dumps).
4. **Wraps as untrusted data:** protects against prompt injection hidden inside user-controlled logs!

---

## 5. Gate 2: Pull Request Guardrails & Red-Then-Green Testing

Before a human even reviews a Draft PR, CI enforces **physical code rules**:
- **Max 5 files** and **max 150 lines changed**
- **Path deny-list:** forbidden to touch `.github/workflows/`, `k8s/`, `auth/`, `payments/`, `infra/`, `Jenkinsfile`, lockfiles, or `requirements.txt`
- **Red-then-green regression test:** first prove the bug with a failing test (**red**), then apply the smallest possible fix until the test turns **green**!
- **Branch protection:** blocks the Merge button until all CI guards + human review pass.

---

## 6. Hands-On Lab: Uncomment, Run & Learn

Your Lesson 2 lab lives in [`../lab/`](../lab/README.md) (100% pure Python stdlib, passes out of the box!).

```bash
cd lesson-02-branching-prs-autofix/lab
python3 scripts/run_lesson2_checks.py
```

### Uncomment-to-Test Experiments (`TRY IT #1` – `#5`)

| # | File to Uncomment | What You Will See |
| --- | --- | --- |
| **#1** | `app/classifier.py` (`if events >= 1:`) | Relaxing Gate 1 fails the unit test matrix! |
| **#2** | `app/scrubber.py` (comment `user_id` regex) | Unit test catches leaked `user_id=u-9988`! |
| **#3** | `tests/test_autofix_rules.py` (`test_regression_example_missing_guard`) | **Red-then-green** test blocks merge until bug is fixed! |
| **#4** | `sample_payloads/sample_pr_diff.txt` (`+++ b/payments/checkout.py`) | **Gate 2** blocks PR because `payments/` is forbidden! |
| **#5** | `scripts/run_lesson2_checks.py` (`AUTOFIRE_MODE = "off"`) | Kill switch stops safely before any AI call or cost! |

*(Bonus: Want to try a real **Gemini / ChatGPT** PR review workflow in GitHub Actions? Check out [`../../bonus-ai-pr-review/`](../../bonus-ai-pr-review/README.md)!)*

---

## 7. Quick Self-Check Quiz

1. **Why shouldn't an AI model classify incidents or calculate severity?**
   - *Answer:* Plain code is instant, free, deterministic (testable), and cannot be tricked by prompt injection inside attacker logs.
2. **Which two incident types are allowed in lane `R1` (AI Fix PR)?**
   - *Answer:* `defect` and `regression`.
3. **What are Gate 1 and Gate 2?**
   - *Answer:* Gate 1 decides whether an AI session may *start* (policy or human tap). Gate 2 decides whether the Draft PR may *merge* (CI guards + human review).
4. **Why is a physical deny-list / firewall better than a prompt instruction?**
   - *Answer:* An LLM can make mistakes or be prompt-injected; a firewall and CI path deny-list enforce hard limits that cannot be talked around.

---

## What's Next?

We are on **Lesson 2 of 5**.  
When you're ready for **Lesson 3 (Jenkins Pipelines, Agents & Red-Then-Green Testing)**, say **`next lesson`**.
