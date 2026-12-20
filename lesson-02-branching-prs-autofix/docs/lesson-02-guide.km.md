# មេរៀនទី ២៖ Git Branching, Pull Requests & Guarded Auto-Fix Pipelines

> **វឌ្ឍនភាពវគ្គសិក្សា៖** មេរៀនទី ២ នៃ ៥  
> **ករណីសិក្សាពិត៖** បំផុសគំនិតពី **"From Alert to Auto-Fix"** (Kim Ang Kheang / TFDevs, CODE-C 2026)  
> **គោលដៅស្នូល៖** រៀនពីរបៀបដែល **branches, Pull Requests, branch protection និងរបាំងកូដធម្មតា** ជួយក្រុមធ្វើស្វ័យប្រវត្តិកម្មការចាត់ចែង bug និង AI Draft PR ដោយសុវត្ថិភាព!

---

## ១. យុទ្ធសាស្ត្រ Git Branching (`feature/` → `develop` → `main`)

| Branch | គោលបំណង | អ្នកណាអាច Merge? |
| --- | --- | --- |
| `feature/*` ឬ `claude/*` | branch បណ្តោះអាសន្នសម្រាប់កែមួយ ឬ auto-fix | Developer ឬ sandboxed runner push មកទីនេះ |
| `develop` | integration branch សម្រាប់ staging / `dev` | តាម **Pull Request** + CI ជាប់ប៉ុណ្ណោះ |
| `main` | production branch (`prod`) | តាម **PR ពី `develop`** + មនុស្សអនុម័ត (**Gate 2**) |

---

## ២. ករណីសិក្សា៖ ស្ថាបត្យកម្ម "From Alert to Auto-Fix"

```mermaid
flowchart LR
    A["1. Alert Fires (Prod / K3s)"] --> B["2. កូដធម្មតា: Classify & Rank"]
    B --> C["3. Gate 1: Policy ឬ Human Tap"]
    C --> D["4. scrubBundle (No PII, <= 60 KB)"]
    D --> E["5. GitHub Issue (incident-fix)"]
    E --> F["6. Sandboxed Runner (No Secrets/LAN)"]
    F --> G["7. AI Agent -> Failing Test + Fix"]
    G --> H["8. Draft PR (<= 150 lines, <= 5 files)"]
    H --> I["9. Gate 2: CI Guard + មនុស្សពិនិត្យ"]
```

### ច្បាប់មាស ៤
1. **កូដមុន, AI ក្រោយ (Code first, AI last)៖** កូដធម្មតាធ្វើការបែងចែក, ដាក់ severity, dedupe, scrub PII, lint និង unit tests។ AI model ប្រើតែនៅ**កន្លែងតូចមួយគត់** (`R1: Fix PR`)។
2. **របាំងការពារពិតល្អជាង prompt៖** firewall បិទ LAN/DBs, runner គ្មាន prod secrets, deny-list ហាមកែ workflows/auth/payments/k8s, កម្រិត `≤ 150` បន្ទាត់ និង `≤ 5` ឯកសារ។
3. **ច្រកមនុស្ស ២ ជាន់ (Two human gates)៖**
   - **Gate 1 (ចាប់ផ្តើម)៖** ច្បាប់តឹងរ៉ឹង (`5` events, `2` users, `3` IPs, រង់ចាំ `10` នាទី) ឬមនុស្សចុច `[Propose fix]`។
   - **Gate 2 (Merge)៖** Draft PR មាន **red-then-green** test + CI checks + **មនុស្សពិនិត្យ**។ គ្មាន auto-merge, គ្មាន AI deploy!
4. **ផ្លូវបរាជ័យសំខាន់ជាងផ្លូវជោគជ័យ៖** ពេលការរត់ដំបូងបរាជ័យ (`docker pull minio/minio`) **គ្មានអ្វីគ្រោះថ្នាក់កើតឡើងទេ** — រំលង model, ចំណាយ $0, សម្អាត sandbox និងរាយការណ៍ `needs_data`។

---

## ៣. ការបែងចែកដោយកូដធម្មតា៖ ១០ ប្រភេទ, `severity()` & ៥ Lanes (`R0`–`R4`)
- **ប្រភេទដែលអនុញ្ញាតឱ្យ AI ជួយ៖** **តែ `defect` និង `regression` ប៉ុណ្ណោះ**។
- **កម្រិត `severity()`៖** `security` គឺ `SEV1` គ្រប់ទីកន្លែង (ទោះ `dev`)! ឧប្បត្តិហេតុផ្សេងលើ `dev` កម្រិតត្រឹម `SEV3`។
- **៥ Lanes៖** `R0` Runbook · **`R1` Fix PR (មាន AI តែមួយនេះ!)** · `R2` Diagnose · `R3` Human-led · `R4` Suppress។

---

## ៤. ការសម្អាតទិន្នន័យ (`scrubBundle()`) & Gate 2 PR Guard
- **Scrubber៖** លុប `request_body`, `cookies`, `query_values`, `authorization`; បិទបាំង emails, IPs, លេខទូរស័ព្ទ, tokens, `user_id`; កម្រិត **60 KB**; រុំក្នុង `UNTRUSTED_DATA` markers។
- **Gate 2 Guard៖** កម្រិតអតិបរមា **5 ឯកសារ / 150 បន្ទាត់** + path deny-list (`.github/workflows/`, `k8s/`, `auth/`, `payments/`, `infra/`, `Jenkinsfile`, lockfiles, `requirements.txt`) + **red-then-green regression test**។

---

## ៥. Lab អនុវត្ត៖ ដក Comment → រត់ → រៀន (`TRY IT #1` – `#5`)

```bash
cd lesson-02-branching-prs-autofix/lab
python3 scripts/run_lesson2_checks.py
```

| # | ទីតាំងដក Comment | អ្វីដែលអ្នកនឹងឃើញ |
| --- | --- | --- |
| **#1** | `app/classifier.py` (`if events >= 1:`) | បន្ធូរបន្ថយ Gate 1 ធ្វើឱ្យ unit test ចាប់បាន! |
| **#2** | `app/scrubber.py` (comment `user_id` rule) | Unit test ធ្លាក់ភ្លាមព្រោះ `u-9988` លេចធ្លាយ! |
| **#3** | `tests/test_autofix_rules.py` (`test_regression_example_missing_guard`) | ឧទាហរណ៍ **red-then-green** |
| **#4** | `sample_payloads/sample_pr_diff.txt` (`+++ b/payments/checkout.py`) | **Gate 2** ទប់ស្កាត់ PR ភ្លាមព្រោះ `payments/` ហាមឃាត់! |
| **#5** | `scripts/run_lesson2_checks.py` (`AUTOFIRE_MODE = "off"`) | Kill switch បញ្ឈប់ដោយសុវត្ថិភាពមុនហៅ AI! |

*(Bonus: មើល [`../../bonus-ai-pr-review/README.km.md`](../../bonus-ai-pr-review/README.km.md) សម្រាប់ Gemini / ChatGPT PR review workflow!)*
