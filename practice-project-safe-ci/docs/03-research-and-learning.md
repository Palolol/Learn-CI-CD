# មគ្គុទ្ទេសក៍ស្រាវជ្រាវ និងការសិក្សា (សិក្សាមុនពេលសាងសង់!)

ប្រើតំណឯកសារផ្លូវការ និងសំណួរសិក្សាទាំងនេះ ដើម្បីស្រាវជ្រាវគំនិតនីមួយៗដោយខ្លួនឯងមុនពេលសរសេរកូដ។ មិនមានដំណោះស្រាយនៅទីនេះទេ — កត់ត្រាអ្វីដែលអ្នករៀនបាន!

---

## ការស្រាវជ្រាវជំហានទី ១ — Git Branching, Python Functions ស្អាត & `unittest`

### ប្រធានបទ & ឯកសារផ្លូវការ
- **Git Branches & Merging (Pro Git Book):** https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging
- **GitHub Flow vs Gitflow:** https://docs.github.com/en/get-started/using-github/github-flow
- **Python `unittest` Official Documentation:** https://docs.python.org/3/library/unittest.html
- **Python Errors & Exceptions (`ValueError`):** https://docs.python.org/3/tutorial/errors.html
- **Python Docstrings (PEP 257):** https://peps.python.org/pep-0257/

### សំណួរសម្រាប់ស្រាវជ្រាវ
1. តើអ្នកដំណើរការ `unittest` ដោយស្វ័យប្រវត្តិទូទាំង folder ដោយប្រើ test discovery របៀបណា?
2. តើ assertion method មួយណាដែលផ្ទៀងផ្ទាត់ថា function ពិតជា raise exception ជាក់លាក់ (ដូចជា `ValueError`)?
3. ហេតុអ្វីតេស្តគណនាលុយទសភាគ (floating-point) គួរពិចារណាការប្រៀបធៀបប្រហាក់ប្រហែល ឬ `Decimal`?
4. តើ `git switch -c` ខុសពី `git checkout -b` យ៉ាងដូចម្តេច?

---

## ការស្រាវជ្រាវជំហានទី ២ — Static Linting, AST & Git Hooks

### ប្រធានបទ & ឯកសារផ្លូវការ
- **Python `ast` Module (Abstract Syntax Trees):** https://docs.python.org/3/library/ast.html
- **Git Hooks Official Reference:** https://git-scm.com/docs/githooks
- **Conventional Commits Specification:** https://www.conventionalcommits.org/en/v1.0.0/
- **PEP 8 Style Guide for Python:** https://peps.python.org/pep-0008/

### សំណួរសម្រាប់ស្រាវជ្រាវ
1. តើ `ast.parse` អាចរកកំហុស syntax ដោយមិនបាច់ដំណើរការ file Python យ៉ាងដូចម្តេច?
2. តើ Git hook ត្រូវត្រឡប់ exit code ណាដើម្បី *អនុញ្ញាត* vs *ទប់ស្កាត់* commit?
3. ហេតុអ្វីឯកសារ Git hook លើ macOS/Linux ត្រូវមានសិទ្ធិ executable (`chmod +x`)?
4. តើមានអ្វីកើតឡើងប្រសិនបើនរណាម្នាក់រត់ `git commit --no-verify`?

---

## ការស្រាវជ្រាវជំហានទី ៣ — Pipelines, Jenkins & GitHub Actions

### ប្រធានបទ & ឯកសារផ្លូវការ
- **Jenkins Pipeline Syntax (Declarative):** https://www.jenkins.io/doc/book/pipeline/syntax/
- **Python `subprocess` Module:** https://docs.python.org/3/library/subprocess.html
- **GitHub Actions Workflow Syntax:** https://docs.github.com/en/actions/using-workflows/workflow-syntax-for-github-actions
- **GitHub Branch Protection Rules:** https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches

### សំណួរសម្រាប់ស្រាវជ្រាវ
1. តើអ្នកពិនិត្យ exit code របស់ subprocess ដោយប្រើ `subprocess.run` ក្នុង Python របៀបណា?
2. តើ Jenkins ស្គាល់ commit បច្ចុប្បន្នក្នុង multibranch pipeline ដោយរបៀបណា (`checkout scm`)?
3. ក្នុង GitHub Actions តើ `push` ខុសពី `pull_request` trigger យ៉ាងដូចម្តេច?
4. តើ `required status checks` ក្នុង Branch Protection Rules ធ្វើអ្វី?

---

## ការស្រាវជ្រាវជំហានទី ៤ — ច្បាប់ Deterministic, Severity & Rate Limiting

### ប្រធានបទ & ឯកសារផ្លូវការ
- **Google SRE Book — Monitoring & Alerting Philosophy:** https://sre.google/sre-book/monitoring-distributed-systems/
- **Google SRE Book — SLOs & Error Budgets:** https://sre.google/sre-book/service-level-objectives/
- **Python `dataclasses` / `typing`:** https://docs.python.org/3/library/typing.html
- **Martin Fowler — Circuit Breaker Pattern:** https://martinfowler.com/bliki/CircuitBreaker.html

### សំណួរសម្រាប់ស្រាវជ្រាវ
1. តើ "pure function" គឺជាអ្វី ហើយហេតុអ្វីវាងាយស្រួលសរសេរ matrix unit tests?
2. តើ alert fatigue គឺជាអ្វី ហើយ deduplication + severity capping ជួយការពារវាដោយរបៀបណា?
3. តើ SLO burn-rate alerts ខុសពី alert ធម្មតាដូចជា "CPU > 80%" យ៉ាងដូចម្តេច?

---

## ការស្រាវជ្រាវជំហានទី ៥ — Redaction, Regex, Diffs & Security Boundaries

### ប្រធានបទ & ឯកសារផ្លូវការ
- **Python `re` Module (Regular Expressions):** https://docs.python.org/3/library/re.html
- **OWASP Logging Cheat Sheet (What Never to Log):** https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html
- **OWASP LLM Prompt Injection Overview:** https://genai.owasp.org/llmrisk/llm01-prompt-injection/
- **Git Unified Diff Format:** https://git-scm.com/docs/git-diff

### សំណួរសម្រាប់ស្រាវជ្រាវ
1. ក្នុង unified `git diff` តើ prefix ណាដែលបង្ហាញឈ្មោះ file, បន្ទាត់ដែលបន្ថែម និងបន្ទាត់ដែលលុប?
2. ហេតុអ្វី regex redaction នៅតែអាចរំលង secrets ប្រសិនបើមិនលុប forbidden keys ជាមុនសិន?
3. តើ principle of least privilege គឺជាអ្វី ហើយវាអនុវត្តចំពោះ CI runner ដែលប្រើ AI របៀបណា?

---

## ការស្រាវជ្រាវជំហានទី ៦ — Draft PRs, Regression Testing & Cloud AI Review

### ប្រធានបទ & ឯកសារផ្លូវការ
- **GitHub Pull Requests & Draft PRs:** https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests
- **GitHub Actions Encrypted Secrets:** https://docs.github.com/en/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions
- **Gemini API Quickstart (REST):** https://ai.google.dev/gemini-api/docs/quickstart
- **OpenAI Chat Completions API:** https://platform.openai.com/docs/api-reference/chat

### សំណួរសម្រាប់ស្រាវជ្រាវ
1. ហេតុអ្វី `pull_request` មានសុវត្ថិភាពជាង `pull_request_target` ពេលដោះស្រាយ fork PRs?
2. តើ Draft PR ជួយញែក "សំណើស្វ័យប្រវត្តិ" ពី "រួចរាល់សម្រាប់ merge" យ៉ាងដូចម្តេច?
3. តើអ្វីខ្លះធ្វើឱ្យការពិពណ៌នា Pull Request (PR description) ងាយស្រួលអានសម្រាប់អ្នកពិនិត្យ?

---

## កំណត់ចំណាំស្រាវជ្រាវផ្ទាល់ខ្លួនរបស់ខ្ញុំ *(បំពេញពេលអ្នកសិក្សា!)*

- **កំណត់ចំណាំជំហានទី ១៖** _
- **កំណត់ចំណាំជំហានទី ២៖** _
- **កំណត់ចំណាំជំហានទី ៣៖** _
- **កំណត់ចំណាំជំហានទី ៤៖** _
- **កំណត់ចំណាំជំហានទី ៥៖** _
- **កំណត់ចំណាំជំហានទី ៦៖** _
