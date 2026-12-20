# Lesson 1: CI/CD Fundamentals, Git Workflow & Jenkins Basics

> **Course Progress:** Lesson 1 of 5  
> **Core Goal:** Understand how teams automate **commit checking** and **merge checking** using **Git**, **Jenkins**, and modern CI/CD tools—before diving deeper into Lessons 2–5.

---

## 1. Why Does CI/CD Exist?

Imagine three developers editing the same project manually:
- Developer A changes a function and forgets to run tests.
- Developer B commits code with a syntax typo or broken import.
- Developer C copies files to the server over FTP at 2 AM and breaks production.

**CI/CD** solves this by putting a **reliable robot (pipeline)** between your code changes and the shared codebase/server. Every time someone commits, pushes, or opens a Pull Request (PR), automation checks the work automatically.

### The Three Terms People Mix Up

| Term | Full Name | What It Means | Typical Example |
| --- | --- | --- | --- |
| **CI** | Continuous Integration | Automatically **verify** code on every push or PR (lint, build, test) so bugs are caught *before* merging into `main`. | Run `lint_check.py` + `unittest` on every PR |
| **CD (1)** | Continuous Delivery | Automatically **prepare** a tested, deployable release (Docker image, ZIP, package). A human clicks "Approve" to release to production. | Build artifact & deploy to staging; wait for approval for prod |
| **CD (2)** | Continuous Deployment | Same as Continuous Delivery, **except** passing code ships to production **automatically** with no manual click. | Push to `main` → auto-test → live to users in 5 minutes |

> **Rule of thumb for Lesson 1:** Think of **CI** as the *safety inspector before merge*, and **CD** as the *shipping crew after merge*.

---

## 2. The Automated Commit-to-Merge Flow

This is the classic daily loop using **Git + a CI server (like Jenkins or GitHub Actions)**:

```mermaid
flowchart LR
    A["1. Edit Code on Feature Branch"] --> B["2. git commit (Local Git Hooks)"]
    B -->|Pass| C["3. git push to Remote"]
    B -.->|Fail| A
    C --> D["4. Open Pull Request"]
    D --> E["5. CI Server Triggered (Jenkins / GH Actions)"]
    E --> F{"Lint + Build + Tests Pass?"}
    F -->|Yes: Green Check| G["6. Review & Merge to main"]
    F -->|No: Red X| H["Merge Blocked! Fix & Push Again"]
    H --> A
```

Notice there are **two layers of protection**:
1. **Local Check (Commit Checking):** Git hooks run on *your laptop* the moment you type `git commit`. Fast feedback in seconds!
2. **Server Check (Merge Checking):** Jenkins or GitHub Actions runs on a *clean server* when you push or open a PR. Nobody can bypass it by saying "it worked on my machine!"

---

## 3. Git Basics & Automated Commit Checking (Git Hooks)

### Key Git Concepts in CI/CD
- **Repository (`repo`)**: Your project folder plus full history tracked in `.git/`.
- **Branch**: An isolated timeline for your change (e.g., `feature/add-divide`), keeping `main` clean and stable.
- **Commit**: A snapshot of your changes with a message explaining *why* you made them.
- **Push & Pull Request (PR)**: Sending your branch to GitHub/GitLab and asking teammates + CI to verify it before merging into `main`.
- **Branch Protection Rule**: A GitHub/GitLab rule that **blocks the Merge button** until:
  - At least 1 teammate approves (code review), **AND**
  - All required CI checks report **PASS (green)**!

### What Are Git Hooks?
Git hooks are small scripts inside `.git/hooks/` that Git executes automatically at specific moments:

| Hook Name | When It Runs | Common Use |
| --- | --- | --- |
| `pre-commit` | Right *before* a commit is recorded | Run linter, syntax check, and fast unit tests |
| `commit-msg` | Right *after* you type your commit message | Enforce clean format like `feat: add login` |
| `pre-push` | Right *before* code leaves your machine | Run slower checks/tests before pushing |

In our Lesson 1 lab (`lab/hooks/`), we built:
- `pre-commit` → runs `scripts/run_ci_check.py` (blocks commit if lint or tests fail)
- `commit-msg` → enforces **Conventional Commits** (`feat:`, `fix:`, `docs:`, `test:`, `chore:`, etc.)

> **Important limitation:** Local Git hooks live only inside your `.git/hooks/` folder and can be skipped with `git commit --no-verify`. That is why teams **always** pair local hooks with a **central CI server** like Jenkins or GitHub Actions!

---

## 4. What Is Jenkins? (And How It Works)

**Jenkins** is the most famous open-source automation server for CI/CD. Many companies run Jenkins on their own servers to build, test, and deploy software.

### Core Jenkins Concepts
1. **Controller (formerly Master):** The brain of Jenkins. It hosts the web dashboard, listens for Git webhooks, schedules jobs, and records build logs.
2. **Agent (Node / Worker):** The computer (or container) that actually runs your commands (`python3`, `npm test`, `docker build`).
3. **Webhook:** A notification sent automatically by GitHub/GitLab to Jenkins whenever you push code or open a PR (*"Hey Jenkins, new commit on branch `feature/login` — go check it!"*).
4. **Build / Run:** One execution of your pipeline. Every run ends as **Green/Blue (Success)**, **Yellow (Unstable)**, or **Red (Failed)**.
5. **Pipeline (`Jenkinsfile`):** A text file stored right inside your Git repo that defines every stage of your automation as code (*Pipeline as Code*).

### Two Ways to Configure Jenkins
| Style | How It's Created | Best For |
| --- | --- | --- |
| **Freestyle Job** | Clicking forms in the Jenkins Web UI | Very quick one-off experiments |
| **Declarative Pipeline (`Jenkinsfile`)** | Code file committed into Git | Real projects (versioned, reviewed, reusable!) |

### Reading a `Jenkinsfile` (Line by Line)

```groovy
pipeline {
    agent any                            // 1. Run on any available worker

    stages {
        stage('Checkout') {              // 2. Get latest code from Git
            steps { checkout scm }
        }
        stage('Lint & Syntax Check') {   // 3. Check formatting & syntax
            steps { sh 'python3 scripts/lint_check.py' }
        }
        stage('Unit Tests') {            // 4. Verify behavior automatically
            steps { sh 'python3 -m unittest discover -s tests -v' }
        }
        // --- TRY IT #6: Uncomment this optional stage to run a smoke check ---
        // stage('Smoke Run') {
        //     steps { sh 'python3 app/calculator.py' }
        // }
    }

    post {
        success { echo 'Safe to merge!' }   // 5. Runs when all stages pass
        failure { echo 'Merge blocked!' }   // 6. Runs if any stage fails
    }
}
```

If **Stage 2 (Lint)** fails, Jenkins **stops immediately** and skips Stage 3—saving time and sending the **FAILED** status back to the Pull Request so merging is blocked.

---

## 5. Jenkins "and More" — Comparing CI/CD Tools

All modern CI/CD tools solve the **exact same core problem** using the same stages (`Checkout → Lint → Test → Build → Deploy`). The main differences are **hosting** and **config language**:

| Tool | Config File | Config Syntax | Hosting Style | Strengths |
| --- | --- | --- | --- | --- |
| **Jenkins** | `Jenkinsfile` | Groovy | Self-hosted (your server) | Huge plugin ecosystem, total control, free open-source |
| **GitHub Actions** | `.github/workflows/*.yml` | YAML | Cloud-hosted (or self-hosted runner) | Zero setup for GitHub repos, built-in PR checks |
| **GitLab CI/CD** | `.gitlab-ci.yml` | YAML | Cloud or self-hosted | Deep integration with GitLab repos & registries |
| **CircleCI** | `.circleci/config.yml` | YAML | Cloud-hosted (or server) | Fast caching & simple parallel test jobs |

> **Key takeaway:** Once you understand the *concepts* (triggers, stages, exit codes, merge gates), switching between Jenkins, GitHub Actions, and GitLab CI is mostly just learning a slightly different config syntax!

---

## 6. How Pass/Fail Really Works: Exit Codes

Behind every green checkmark or red X is one simple computer rule: **the process exit code**.

- **Exit code `0`** → **SUCCESS** (step passed, continue to next stage)
- **Exit code non-zero (`1`, `2`, ...)** → **FAILURE** (stop pipeline, block commit/merge!)

Every tool—`lint_check.py`, `unittest`, `pytest`, `eslint`, `tsc`, `docker build`—communicates with Jenkins and Git hooks using exit codes.

---

## 7. Anatomy of a Pull Request Merge Gate

In a healthy repository, merging into `main` typically requires:
1. **Lint / Format Check** — Is the code syntactically valid and following team style?
2. **Automated Tests** — Do unit tests confirm existing behavior still works?
3. **Build Check** — Does the app compile or package cleanly?
4. **Human Code Review** — Does a teammate approve the logic and design?

Only when **all checks = exit code `0`** does the Merge button unlock.

---

## 8. Hands-On Lab Summary (Try It Now!)

Your Lesson 1 runnable lab lives in [`../lab/`](../lab/README.md):

| File | What It Teaches |
| --- | --- |
| `app/calculator.py` | Small sample app to test |
| `tests/test_calculator.py` | Automated unit tests (`unittest`) |
| `scripts/lint_check.py` | Automated syntax & style checker |
| `scripts/run_ci_check.py` | Local simulator mimicking Jenkins stages + Merge Gate |
| `hooks/pre-commit` & `commit-msg` | Local automated commit checking |
| `ci-configs/Jenkinsfile` | Declarative Jenkins Pipeline config |
| `ci-configs/github-actions-ci.yml` | Same pipeline in GitHub Actions YAML |

### Uncomment-to-Test Experiments (`TRY IT #1` – `#6`)
Everything passes out of the box. To test each check without rewriting code from scratch, just **uncomment** the marked lines, **run** the command, observe the result, and **re-comment** when done:

| # | File to Uncomment | Command to Run | Expected Result |
| --- | --- | --- | --- |
| **#1** | `app/calculator.py` (`return a - b`, comment `return a + b`) | `python3 scripts/run_ci_check.py` | Lint passes, Unit Tests **FAIL** → `BLOCKED [X]` |
| **#2** | `app/calculator.py` (`breakpoint()`) | `python3 scripts/run_ci_check.py` | Lint **FAILS** immediately; tests skipped (fail-fast) |
| **#3** | `scripts/lint_check.py` (`print(` rule) | `python3 scripts/lint_check.py` | Custom lint rule catches `print(` in `app/` |
| **#4** | `app/calculator.py` (`power`) + `tests/test_calculator.py` (`test_power`) | `python3 scripts/run_ci_check.py` | Add feature + unit test (try test alone first!) |
| **#5** | `tests/test_calculator.py` (`test_intentional_fail`) | `python3 scripts/run_ci_check.py` | Failing assertion (`2 + 2 != 5`) blocks merge |
| **#6** | `scripts/run_ci_check.py` (`"Smoke Run"` stage) | `python3 scripts/run_ci_check.py` | Runs 3rd stage (compare with `Jenkinsfile` & YAML) |

### Quick Commands
```bash
cd lesson-01-cicd-basics-git-jenkins/lab
python3 scripts/run_ci_check.py          # Baseline: MERGE GATE: PASSED [OK]
python3 scripts/lint_check.py            # Run linter alone
python3 -m unittest discover -s tests -v # Run unit tests alone
sh scripts/install_hooks.sh              # Optional: enable Git hooks
```

### Mini-Challenge Before Lesson 2
1. Run `python3 scripts/run_ci_check.py` and confirm `MERGE GATE: PASSED [OK]`.
2. Uncomment **`TRY IT #1`** (or **`#2`**) and re-run to watch `MERGE GATE: BLOCKED [X]`.
3. Re-comment it and re-run to confirm green again.
4. Try **`TRY IT #4`** (uncomment `test_power` first, watch it fail, then uncomment `power()`).
5. Compare the commented **`TRY IT #6`** stage in `ci-configs/Jenkinsfile` and `ci-configs/github-actions-ci.yml`.

---

## 9. Quick Quiz (Check Your Understanding)

1. What is the main difference between **Continuous Delivery** and **Continuous Deployment**?
   - *Answer:* Continuous Delivery prepares a tested release and waits for human approval; Continuous Deployment pushes it to production automatically.
2. Why shouldn't a team rely *only* on local Git `pre-commit` hooks?
   - *Answer:* They only run locally and can be skipped (`--no-verify`). A CI server like Jenkins runs in a clean environment and enforces checks on Pull Requests.
3. How does Jenkins know whether a stage passed or failed?
   - *Answer:* Exit code `0` means PASS; any non-zero exit code means FAIL.
4. Which file lets you store a Jenkins pipeline as code inside Git?
   - *Answer:* `Jenkinsfile`.

---

## What's Next?

We are currently on **Lesson 1 of 5**.  
When you're ready for **Lesson 2 (Git Branching Strategies, Pull Requests & Advanced Git Hooks)**, reply **`next lesson`**.
