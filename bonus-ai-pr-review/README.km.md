# Bonus: Cloud AI PR Review Workflow (Gemini / ChatGPT)

**GitHub Actions** workflow រួចរាល់សម្រាប់ប្រើ ដែលពិនិត្យ Pull Request ដោយស្វ័យប្រវត្តិលើ cloud (មិនបាច់បើក laptop!) ដោយប្រើ **Gemini** ឬ **ChatGPT (OpenAI)** — *ក្រោយពេល* deterministic checks (lint + tests) រត់ជាប់មុន។

## ១. តេស្តលើម៉ាស៊ីនមុន (មិនបាច់ API Key!)
```bash
cd bonus-ai-pr-review
python3 scripts/ai_review.py sample.diff --dry-run
```

## ២. បើកដំណើរការលើ GitHub (Cloud)
1. បន្ថែម **`GEMINI_API_KEY`** ឬ **`OPENAI_API_KEY`** ក្នុង GitHub Repo → **Settings → Secrets and variables → Actions** *(កុំដាក់ក្នុងកូដ ឬ YAML!)*
2. ចម្លង workflow file៖
   ```bash
   mkdir -p .github/workflows
   cp bonus-ai-pr-review/ci-configs/ai-pr-review.yml .github/workflows/ai-pr-review.yml
   ```
3. Push ទៅ `main` ហើយបើក Pull Request — GitHub Actions នឹងរត់ lint/tests, ទាញ `git diff`, ហៅ Gemini ឬ OpenAI ហើយ post review comment លើ PR!

## ៣. ការពិសោធន៍ `TRY IT #1`–`#3` ក្នុង `scripts/ai_review.py`
- **#1:** `STRICT_MODE = True` — បន្ថែម checklist security & edge-case
- **#2:** `FAIL_ON_CRITICAL = True` — exit code `1` បើរកឃើញ `[CRITICAL]`
- **#3:** `CUSTOM_RULES` — បន្ថែមច្បាប់ក្រុមផ្ទាល់ខ្លួន

## ៤. របាំងសុវត្ថិភាពដែលមានស្រាប់
- ផ្ញើតែ `git diff` (កម្រិតអតិបរមា `30,000` តួអក្សរ)
- រត់ plain-code secret & `breakpoint()` pre-scan មុនហៅ AI
- ផ្តល់យោបល់ read-only លើ PR ប៉ុណ្ណោះ — មិន auto-merge ឬ deploy!
