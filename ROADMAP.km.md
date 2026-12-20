# ផែនទីបង្ហាញផ្លូវពេញលេញ (Full Roadmap + Folders & Files)

> ឯកសារនេះរាយឈ្មោះ **គ្រប់ folder និង file** ក្នុង `Learn-CI-CD` ដើម្បីឱ្យអ្នកដឹងភ្លាមថាត្រូវបើកមើល ឬបង្កើតអ្វីនៅជំហាននីមួយៗ។

---

## ឯកសារកណ្តាល (Root)
- [README.md](README.md) — ទំព័រដើម (English)
- [README.km.md](README.km.md) — ទំព័រដើម (ភាសាខ្មែរ)
- [ROADMAP.km.md](ROADMAP.km.md) — ផែនទីបង្ហាញផ្លូវលម្អិតនេះ
- [.gitignore](.gitignore) — រំលង `.DS_Store`, `__pycache__/`, `*.pyc`

---

## [មេរៀនទី 1 — រួចរាល់] CI/CD Basics, Git Workflow, Git Hooks & Jenkins
**Folder:** `lesson-01-cicd-basics-git-jenkins/`

- **Docs (`lesson-01-cicd-basics-git-jenkins/docs/`):**
  - [lesson-01-guide.km.md](lesson-01-cicd-basics-git-jenkins/docs/lesson-01-guide.km.md) *(ខ្មែរ)*
  - [lesson-01-guide.md](lesson-01-cicd-basics-git-jenkins/docs/lesson-01-guide.md) *(EN)*
  - [lesson-01-guide.pdf](lesson-01-cicd-basics-git-jenkins/docs/lesson-01-guide.pdf) *(PDF 4 ទំព័រ)*
  - [lesson-01-slides.pptx](lesson-01-cicd-basics-git-jenkins/docs/lesson-01-slides.pptx) *(Slides 12 ទំព័រ)*
- **Lab (`lesson-01-cicd-basics-git-jenkins/lab/`):**
  - [README.km.md](lesson-01-cicd-basics-git-jenkins/lab/README.km.md) · [README.md](lesson-01-cicd-basics-git-jenkins/lab/README.md)
  - `app/`: [__init__.py](lesson-01-cicd-basics-git-jenkins/lab/app/__init__.py) · [calculator.py](lesson-01-cicd-basics-git-jenkins/lab/app/calculator.py) *(TRY IT #1, #2, #4)*
  - `tests/`: [test_calculator.py](lesson-01-cicd-basics-git-jenkins/lab/tests/test_calculator.py) *(TRY IT #4, #5)*
  - `scripts/`: [lint_check.py](lesson-01-cicd-basics-git-jenkins/lab/scripts/lint_check.py) *(TRY IT #3)* · [run_ci_check.py](lesson-01-cicd-basics-git-jenkins/lab/scripts/run_ci_check.py) *(TRY IT #6)* · [install_hooks.sh](lesson-01-cicd-basics-git-jenkins/lab/scripts/install_hooks.sh)
  - `hooks/`: [pre-commit](lesson-01-cicd-basics-git-jenkins/lab/hooks/pre-commit) · [commit-msg](lesson-01-cicd-basics-git-jenkins/lab/hooks/commit-msg)
  - `ci-configs/`: [Jenkinsfile](lesson-01-cicd-basics-git-jenkins/lab/ci-configs/Jenkinsfile) · [github-actions-ci.yml](lesson-01-cicd-basics-git-jenkins/lab/ci-configs/github-actions-ci.yml)

---

## [មេរៀនទី 2 — រួចរាល់] Branching, PRs, Branch Protection & Guarded Auto-Fix
**Folder:** `lesson-02-branching-prs-autofix/`

- **Docs (`lesson-02-branching-prs-autofix/docs/`):**
  - [lesson-02-guide.km.md](lesson-02-branching-prs-autofix/docs/lesson-02-guide.km.md) *(ខ្មែរ)*
  - [lesson-02-guide.md](lesson-02-branching-prs-autofix/docs/lesson-02-guide.md) *(EN)*
  - [lesson-02-guide.pdf](lesson-02-branching-prs-autofix/docs/lesson-02-guide.pdf) *(PDF 4 ទំព័រ)*
  - [lesson-02-guide.pptx](lesson-02-branching-prs-autofix/docs/lesson-02-guide.pptx) *(Slides 12 ទំព័រ)*
- **Lab (`lesson-02-branching-prs-autofix/lab/`):**
  - [README.km.md](lesson-02-branching-prs-autofix/lab/README.km.md) · [README.md](lesson-02-branching-prs-autofix/lab/README.md)
  - `app/`: [__init__.py](lesson-02-branching-prs-autofix/lab/app/__init__.py) · [classifier.py](lesson-02-branching-prs-autofix/lab/app/classifier.py) *(TRY IT #1)* · [scrubber.py](lesson-02-branching-prs-autofix/lab/app/scrubber.py) *(TRY IT #2)* · [pr_guard.py](lesson-02-branching-prs-autofix/lab/app/pr_guard.py)
  - `tests/`: [test_autofix_rules.py](lesson-02-branching-prs-autofix/lab/tests/test_autofix_rules.py) *(TRY IT #3)*
  - `scripts/`: [run_lesson2_checks.py](lesson-02-branching-prs-autofix/lab/scripts/run_lesson2_checks.py) *(TRY IT #5)*
  - `sample_payloads/`: [sample_incident.json](lesson-02-branching-prs-autofix/lab/sample_payloads/sample_incident.json) · [sample_pr_diff.txt](lesson-02-branching-prs-autofix/lab/sample_payloads/sample_pr_diff.txt) *(TRY IT #4)*

---

## [+ Bonus — រួចរាល់] Gemini / ChatGPT Cloud PR Review
**Folder:** `bonus-ai-pr-review/`

- [README.km.md](bonus-ai-pr-review/README.km.md) · [README.md](bonus-ai-pr-review/README.md)
- `ci-configs/`: [ai-pr-review.yml](bonus-ai-pr-review/ci-configs/ai-pr-review.yml) *(ចម្លងទៅ `.github/workflows/` ដើម្បីប្រើពិត)*
- `scripts/`: [ai_review.py](bonus-ai-pr-review/scripts/ai_review.py) *(Gemini / OpenAI / `--dry-run`, TRY IT #1–#3)*
- [sample.diff](bonus-ai-pr-review/sample.diff)

---

## [គម្រោងអនុវត្ត — កំពុងធ្វើ] SafeOrder Guard (6 ជំហាន, ខ្មែរសុទ្ធ គ្មានកូដ)
**Folder:** `practice-project-safe-ci/`

- **ឯកសារណែនាំដែលមានស្រាប់៖**
  - [README.md](practice-project-safe-ci/README.md)
  - `docs/`:
    - [01-step-by-step-mission.md](practice-project-safe-ci/docs/01-step-by-step-mission.md)
    - [02-quizzes.md](practice-project-safe-ci/docs/02-quizzes.md)
    - [03-research-and-learning.md](practice-project-safe-ci/docs/03-research-and-learning.md)
    - [04-design-blueprint.md](practice-project-safe-ci/docs/04-design-blueprint.md)
    - [05-hints-locked.md](practice-project-safe-ci/docs/05-hints-locked.md)
    - [06-daily-test-quiz.md](practice-project-safe-ci/docs/06-daily-test-quiz.md)
    - [07-1hour-study-plan-and-deadlines.md](practice-project-safe-ci/docs/07-1hour-study-plan-and-deadlines.md)
  - `reviews/`: [README.md](practice-project-safe-ci/reviews/README.md) *(កន្លែងរក្សាទុក `step-01-review.md` → `step-06-review.md`)*

- **Files ដែល *អ្នក* ត្រូវបង្កើតក្នុង `practice-project-safe-ci/workspace/`៖**
  - **Step 1 *(អ្នកនៅទីនេះ)*:** `workspace/README.md`, `workspace/app/` (order module), `workspace/tests/` (6+ unit tests)
  - **Step 2:** `workspace/scripts/` (linter), `workspace/hooks/` (`pre-commit`, `commit-msg`)
  - **Step 3:** `workspace/scripts/` (local CI runner), `workspace/ci-configs/` (`Jenkinsfile`, GitHub Actions YAML)
  - **Step 4:** `workspace/app/` (classifier, `severity()`, Gate 1), `workspace/tests/` (matrix tests), `workspace/samples/` (incident JSON)
  - **Step 5:** `workspace/app/` (`scrubBundle()`, Gate 2 PR guard), `workspace/tests/`, `workspace/samples/` (PR diff)
  - **Step 6:** `workspace/tests/` (red-then-green regression test), `workspace/pr-summary.md`

---

## [មេរៀនទី 3–5 — មិនទាន់បើក] *(បង្កើតតែពេលអ្នកប្រាប់ `next lesson`)*
- `lesson-03-jenkins-pipelines-testing/` — Jenkins Pipelines (`Jenkinsfile`), Agents & Red-Then-Green Testing
- `lesson-04-github-actions-docker-ai/` — GitHub Actions, Docker Sandboxes & Cloud AI Review/Fix
- `lesson-05-cd-deployment-monitoring/` — CD/Deployment, Environments (`dev` → `prod`) & Monitoring
