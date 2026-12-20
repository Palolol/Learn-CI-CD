# Bonus: Cloud AI PR Review Workflow (Gemini / ChatGPT)

A ready-to-use **GitHub Actions** workflow that automatically reviews every Pull Request in the cloud (no laptop needed!) using **Gemini** or **ChatGPT (OpenAI)** — *after* normal deterministic checks (lint + tests) run first.

> **Core rule ("code first, AI last"):** Normal lint & unit tests are free, instant, and block broken code. The AI reviewer acts like a helpful second pair of eyes commenting on the `git diff`.

---

## Folder Contents

| File | Purpose |
| --- | --- |
| `ci-configs/ai-pr-review.yml` | Ready-to-use GitHub Actions workflow (`ubuntu-latest`) |
| `scripts/ai_review.py` | Pure-Python script (zero `pip install`!) supporting **Gemini**, **OpenAI**, and offline **`--dry-run`** |
| `sample.diff` | Sample PR diff with subtle issues so you can test locally right away |

---

## 1. Test Locally First (No API Key Needed!)

```bash
cd bonus-ai-pr-review
python3 scripts/ai_review.py sample.diff --dry-run
```

This runs offline with zero cost and shows:
- Basic deterministic static scan findings (always free!)
- The exact diff size & safety cap check
- The prompt that *would* be sent to Gemini or ChatGPT

### Uncomment-to-Test (`TRY IT`) inside `scripts/ai_review.py`
| # | What to Uncomment | What You Will See |
| --- | --- | --- |
| **#1** | `STRICT_MODE = True` | Adds security + edge-case checklist to the AI prompt |
| **#2** | `FAIL_ON_CRITICAL = True` | Exits with code `1` (blocks merge!) if `[CRITICAL]` is found |
| **#3** | Custom review focus rule | Asks Gemini/ChatGPT to check your own team rule |

---

## 2. Activate on GitHub (Cloud — No Laptop Needed)

1. **Add your API key as a GitHub Secret** *(never paste it in code or YAML!)*:
   - Go to your GitHub repo → **Settings → Secrets and variables → Actions → New repository secret**
   - Add **`GEMINI_API_KEY`** (from Google AI Studio) **OR** **`OPENAI_API_KEY`** (from OpenAI)
2. **Copy the workflow file** to activate it:
   ```bash
   mkdir -p .github/workflows
   cp bonus-ai-pr-review/ci-configs/ai-pr-review.yml .github/workflows/ai-pr-review.yml
   ```
3. **Commit & push** the workflow to `main`.
4. **Open a Pull Request** — GitHub Actions runs `ubuntu-latest`, checks lint/tests, extracts `git diff origin/main...HEAD`, calls Gemini or ChatGPT, and posts a review comment on your PR!

### Switching Between Gemini and ChatGPT
Inside `ci-configs/ai-pr-review.yml`, set `AI_PROVIDER`:
- `gemini` → uses `secrets.GEMINI_API_KEY` (default model: `gemini-2.5-flash`)
- `openai` → uses `secrets.OPENAI_API_KEY` (default model: `gpt-4o-mini`)

---

## 3. Security & Cost Guardrails Built In

- **Only sends `git diff`** (never your entire repo).
- **Hard diff cap:** truncates diffs larger than `30,000` characters to protect API quota.
- **Scrubbing notice:** reminds you never to commit secrets or personal data.
- **Safe fork handling:** GitHub automatically withholds Secrets from untrusted fork PRs — keep `pull_request` (never switch to `pull_request_target` with untrusted code!).
- **Read-only advice by default:** posts a PR comment for **human review**; never auto-merges or deploys.
