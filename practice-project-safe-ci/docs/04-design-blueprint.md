# ប្លង់រចនាប្រព័ន្ធ (Design Blueprint) — SafeOrder Guard (គ្មានកូដ)

ប្រើប្លង់នេះជាលក្ខណៈបច្ចេកទេស (specification) របស់អ្នក។ អ្នកអាចជ្រើសរើសឈ្មោះ variable, រចនាបថ និងវិធីសរសេរផ្ទាល់ខ្លួនបាន — ឱ្យតែគម្រោងរបស់អ្នកបំពេញតាមកិច្ចសន្យាលក្ខខណ្ឌខាងក្រោម។

---

## លំហូរប្រព័ន្ធគោលដៅ

```mermaid
flowchart TD
    A["អ្នកអភិវឌ្ឍ / Branch (feature/*)"] --> B["ស្រទាប់ម៉ាស៊ីនផ្ទាល់: Linter + Git Hooks (ជំហាន 2)"]
    B -->|ជាប់| C["Push & Pull Request -> develop"]
    B -.->|ធ្លាក់| A
    C --> D["ស្រទាប់ CI: Local Runner / Jenkins / GH Actions (ជំហាន 3)"]
    D --> E["Order Core + Matrix Unit Tests (ជំហាន 1 & 4)"]
    E --> F["Incident Triage + Gate 1 Policy (ជំហាន 4)"]
    F --> G["PII Scrubber <= Size Cap (ជំហាន 5)"]
    G --> H["Gate 2 PR Guard: Deny-List + File/Line Caps (ជំហាន 5)"]
    H -->|ជាប់| I["មនុស្សពិនិត្យ & Merge (Gate 2) -> main (ជំហាន 6)"]
    H -.->|ធ្លាក់| A
```

---

## រចនាសម្ព័ន្ធ Folder ដែលណែនាំ (`workspace/`)

បង្កើតទាំងនេះក្នុង `practice-project-safe-ci/workspace/` តាមដំណើរជំហានទី ១–៦ (មិនបាច់បង្កើតឯកសារជំហានក្រោយៗមុនទេ)៖

- `workspace/README.md` — ទិដ្ឋភាពទូទៅ, ផែនការ branching និងរបៀបរត់ checks
- `workspace/app/`
  - Order module *(ជំហានទី ១)*
  - Incident classifier, severity & Gate 1 module *(ជំហានទី ៤)*
  - Evidence scrubber module *(ជំហានទី ៥)*
  - Gate 2 PR guard module *(ជំហានទី ៥)*
- `workspace/tests/`
  - Order unit tests *(ជំហានទី ១)*
  - Triage/severity/Gate 1 matrix tests *(ជំហានទី ៤)*
  - Scrubber & PR guard tests *(ជំហានទី ៥)*
  - Red-then-green regression test *(ជំហានទី ៦)*
- `workspace/scripts/`
  - Static linter script *(ជំហានទី ២)*
  - Local CI pipeline simulator *(ជំហានទី ៣)*
- `workspace/hooks/`
  - `pre-commit` hook *(ជំហានទី ២)*
  - `commit-msg` hook *(ជំហានទី ២)*
- `workspace/ci-configs/`
  - Declarative `Jenkinsfile` *(ជំហានទី ៣)*
  - GitHub Actions workflow YAML *(ជំហានទី ៣)*
- `workspace/samples/`
  - Sample incident payload JSON *(ជំហានទី ៤–៥)*
  - Sample unified PR diff text file *(ជំហានទី ៥)*
- `workspace/pr-summary.md` — សង្ខេប Pull Request ខ្លីជាមួយភស្តុតាង red/green *(ជំហានទី ៦)*

---

## កិច្ចសន្យាលក្ខខណ្ឌ (អ្វីដែលគម្រោងអ្នកត្រូវធានា)

### លក្ខខណ្ឌជំហានទី ១ (Order Module)
- **តម្លៃតាមមុខទំនិញ (Line total)៖** បដិសេធតម្លៃអវិជ្ជមាន ឬបរិមាណ `<= 0` ដោយ raise error ច្បាស់លាស់។
- **បញ្ចុះតម្លៃ (Discount)៖** បដិសេធភាគរយ `< 0` ឬ `> 100`, បដិសេធ subtotal អវិជ្ជមាន; គណនា `0%` និង `100%` ឱ្យត្រូវ។
- **តម្លៃសរុបចុងក្រោយ (Final total)៖** បញ្ជីទំនិញទទេ ឬ `None` ត្រូវត្រឡប់ `0` ដោយសុវត្ថិភាព; គិតបញ្ចុះតម្លៃមុន ទើបគិតពន្ធជាជម្រើស; បដិសេធអត្រាពន្ធអវិជ្ជមាន។

### លក្ខខណ្ឌជំហានទី ២ (Lint & Hooks)
- Linter ត្រឡប់ exit code `0` លើឯកសារស្អាត និងមិនមែនសូន្យ (បង្ហាញឈ្មោះឯកសារ + លេខបន្ទាត់) ពេលមានកំហុស។
- Linter រំលងបន្ទាត់ comment ពេលស្វែងរក token/debug calls ហាមឃាត់។
- `pre-commit` ទប់ស្កាត់ការ commit កូដធ្លាក់; `commit-msg` បដិសេធសារមិនច្បាស់ដែលគ្មាន prefix Conventional Commit (តែអនុញ្ញាត merge commits របស់ Git)។

### លក្ខខណ្ឌជំហានទី ៣ (CI Simulator & Configs)
- Runner បង្ហាញ branch/commit metadata, រត់ lint, រត់ unit tests, ឈប់ភ្លាមៗបើ lint ធ្លាក់ (fail-fast) និងបង្ហាញលទ្ធផល Merge Gate ច្បាស់។
- `Jenkinsfile` និង GitHub Actions YAML រត់ពាក្យបញ្ជា និងពិនិត្យ exit code ដូចគ្នា។

### លក្ខខណ្ឌជំហានទី ៤ (Triage, Severity & Gate 1)
- Alerts មិនស្គាល់ត្រូវ map ទៅ `"unclassified"` ដោយច្បាស់លាស់ (មិនទាយស្ងាត់ៗ!)។
- ឧប្បត្តិហេតុ `security` តែងតែទទួលបាន `SEV1` ទោះនៅលើ `dev` ក៏ដោយ។
- ឧប្បត្តិហេតុមិនមែន security លើ `dev` មិនលើសពី `SEV3` ឡើយ។
- មានតែ defect/regression ប៉ុណ្ណោះដែលអាចចូល lane AI Fix PR បាន។
- Gate 1 គោរព kill switch, environment flag, attempt limit, run caps, circuit breaker និង persistence threshold។

### លក្ខខណ្ឌជំហានទី ៥ (Scrubber & Gate 2 Guard)
- Scrubber លុប forbidden keys ទាំងស្រុង (`cookies`, `request_body`, `query_values`, `authorization`)។
- Scrubber បិទបាំង emails, IPs, លេខទូរស័ព្ទ, bearer/API tokens និង user IDs។
- Scrubber បដិសេធ payloads ធំជាង byte cap (ឧ. 60 KB) និងរុំទិន្នន័យក្នុង untrusted-data markers។
- Gate 2 guard បដិសេធ PR diffs ដែលលើសចំនួនឯកសារ, លើសចំនួនបន្ទាត់ ឬប៉ះពាល់ path/filename ក្នុង deny-list។

### លក្ខខណ្ឌជំហានទី ៦ (ភស្តុតាង PR ពីដើមដល់ចប់)
- Feature branch មាន regression test បង្ហាញលទ្ធផល **red (fail)** មុន បន្ទាប់មកការកែតូចបំផុតបង្ហាញលទ្ធផល **green (pass)**។
- `pr-summary.md` ពន្យល់ពី *អ្វីដែលខូច*, *របៀបតេស្ត*, *អ្វីដែលបានកែ*, និង *ហានិភ័យ/ដែនកំណត់*។
