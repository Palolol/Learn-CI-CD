# គម្រោងអនុវត្ត៖ SafeOrder Guard (បូកសរុបមេរៀនទី ១ + មេរៀនទី ២)

> **ទម្រង់៖** **សាងសង់ដោយខ្លួនឯង (មានតែឯកសារ Docs — មិនផ្តល់កូដទេ)**  
> **វិសាលភាព៖** ប្រើប្រាស់ **មេរៀនទី ១** (មូលដ្ឋាន CI/CD, linting, unit tests, Git hooks, `Jenkinsfile`, exit codes) + **មេរៀនទី ២** (branching, Pull Requests, ការបែងចែកបញ្ហាដោយកូដធម្មតា, `scrubBundle()`, របាំងការពារ Gate 1 & Gate 2)។  
> **ច្បាប់៖** អ្នកជាអ្នករចនា និងសរសេរកូដ/ឯកសារ config ទាំងអស់ដោយខ្លួនឯង។ ខ្ញុំ**មិន**ផ្តល់កូដនៅទីនេះទេ — ខ្ញុំនឹងពិនិត្យការងាររបស់អ្នក ដាក់ពិន្ទុ quiz ផ្តល់តម្រុយ (hints) ជាជំហានៗ និងសរសេរឯកសារមតិយោបល់ (feedback) ទុកក្នុង [`reviews/`](reviews/README.md)។

---

## គោលដៅគម្រោង

សាងសង់គម្រោង Python តូចមួយ (មិនបាច់ដំឡើង package ខាងក្រៅ) ឈ្មោះថា **`SafeOrder Guard`** (កម្មវិធីជំនួយការបញ្ជាទិញ/កំណត់តម្លៃតូចមួយ ដែលការពារដោយ pipeline សុវត្ថិភាពពេញលេញពី **commit ដល់ merge**)៖

1. កម្មវិធីបញ្ជាទិញ/គណនាតម្លៃតូចមួយ ដែលមាន unit tests ស្វ័យប្រវត្តិ និងការពិនិត្យទម្រង់កូដ (linting)។
2. ស្វ័យប្រវត្តិកម្ម Git លើម៉ាស៊ីនផ្ទាល់ (`pre-commit` និង `commit-msg` hooks)។
3. កម្មវិធីសាកល្បង CI លើម៉ាស៊ីន (local CI runner) **បូកនឹង** `Jenkinsfile` និង GitHub Actions workflow ដែលត្រូវគ្នា។
4. កម្មវិធីបែងចែកប្រភេទឧប្បត្តិហេតុដោយកូដធម្មតា, ការដាក់កម្រិតធ្ងន់ធ្ងរ (`severity`) និងគោលការណ៍ Gate 1។
5. កម្មវិធីលុប/បិទបាំងទិន្នន័យសម្ងាត់ (`scrubBundle`) និងរបាំងការពារ Gate 2 Pull Request (deny-list + កម្រិតទំហំ diff)។
6. ការអនុវត្តពិតពី branch → PR → ការកែកំហុសបែប **red-then-green** ដោយផ្ទៀងផ្ទាត់ពីដើមដល់ចប់។

*(ដាក់កូដពិតរបស់អ្នកនៅក្នុង subfolder ដែលអ្នកបង្កើតខ្លួនឯង ឧទាហរណ៍ `practice-project-safe-ci/workspace/` — ឬ repo ដាច់ដោយឡែកបើអ្នកចង់!)*

---

## ផែនទីបង្ហាញផ្លូវ ៦ ជំហាន

| ជំហាន | ប្រធានបទ | មេរៀនដែលប្រើ | ស្ថានភាព |
| --- | --- | --- | --- |
| **ជំហានទី ១** | **ការរៀបចំ Branching, រចនាសម្ព័ន្ធគម្រោង, Module បញ្ជាទិញស្នូល & Unit Tests** | មេរៀនទី ១ + មេរៀនទី ២ | **ចាប់ផ្តើមទីនេះ** |
| ជំហានទី ២ | ស្គ្រីប Linter ផ្ទាល់ខ្លួន & Git Hooks ស្វ័យប្រវត្តិ (`pre-commit`, `commit-msg`) | មេរៀនទី ១ | បន្ទាប់ពីពិនិត្យជំហានទី ១ |
| ជំហានទី ៣ | Local CI Pipeline Simulator, `Jenkinsfile` & GitHub Actions Config | មេរៀនទី ១ | មិនទាន់បើក |
| ជំហានទី ៤ | Classifier កូដធម្មតា, Severity Matrix & គោលការណ៍ Gate 1 + Tests | មេរៀនទី ២ | មិនទាន់បើក |
| ជំហានទី ៥ | កម្មវិធីលុបទិន្នន័យសម្ងាត់ (`scrubBundle`) & Gate 2 PR Guard (Deny-List + Caps) | មេរៀនទី ២ | មិនទាន់បើក |
| ជំហានទី ៦ | Branch → Draft PR → ការកែកំហុស Red-Then-Green (+ AI Review ជាជម្រើស) | មេរៀនទី ១ + ២ (+ Bonus) | មិនទាន់បើក |

---

## ឯកសារណែនាំ (អានតាមលំដាប់)

| ឯកសារ | គោលបំណង |
| --- | --- |
| [`docs/01-step-by-step-mission.md`](docs/01-step-by-step-mission.md) | តម្រូវការលម្អិត និងបញ្ជីត្រួតពិនិត្យសម្រាប់ជំហាននីមួយៗ |
| [`docs/02-quizzes.md`](docs/02-quizzes.md) | សំណួរ quiz តាមជំហាន (សរសេរចម្លើយមុនពេលសុំពិនិត្យ) |
| [`docs/03-research-and-learning.md`](docs/03-research-and-learning.md) | ប្រធានបទស្រាវជ្រាវ, តំណឯកសារផ្លូវការ & សំណួរសិក្សា |
| [`docs/04-design-blueprint.md`](docs/04-design-blueprint.md) | ដ្យាក្រាមស្ថាបត្យកម្ម, រចនាសម្ព័ន្ធ folder & កិច្ចសន្យាលក្ខខណ្ឌ (គ្មានកូដ) |
| [`docs/05-hints-locked.md`](docs/05-hints-locked.md) | តម្រុយជាជំហានៗ (Hint 1 → 2 → 3) — បើកអានតែពេលជាប់គាំង |
| [`docs/06-daily-test-quiz.md`](docs/06-daily-test-quiz.md) | កម្រង quiz សាកល្បងប្រចាំថ្ងៃ ៧ ថ្ងៃ (១០ នាទី/ថ្ងៃ) មានតារាងពិន្ទុ |
| [`docs/07-1hour-study-plan-and-deadlines.md`](docs/07-1hour-study-plan-and-deadlines.md) | ផែនការ ១ ម៉ោងសម្រាប់ថ្ងៃនេះ (២០ ធ្នូ) & ថ្ងៃស្អែក (២១ ធ្នូ) ព្រមទាំងកាលកំណត់ និងគោលដៅចុងក្រោយ |
| [`reviews/README.md`](reviews/README.md) | ទីតាំងរក្សាទុកឯកសារមតិយោបល់ (`step-01-review.md` ជាដើម) |

---

## របៀបពិនិត្យ និងផ្តល់មតិយោបល់

1. អាន **ជំហានទី ១** ក្នុង [`docs/01-step-by-step-mission.md`](docs/01-step-by-step-mission.md) និងស្រាវជ្រាវចំណុចដែលមិនទាន់ច្បាស់ក្នុង [`docs/03-research-and-learning.md`](docs/03-research-and-learning.md)។
2. បង្កើតឯកសារ**ដោយខ្លួនឯង**ក្នុង `practice-project-safe-ci/workspace/` (ឬប្រាប់ខ្ញុំពីទីតាំង folder/repo ដែលអ្នកប្រើ)។
3. ឆ្លើយ **Quiz ជំហានទី ១** ក្នុង [`docs/02-quizzes.md`](docs/02-quizzes.md)។
4. ប្រាប់ខ្ញុំថា៖ ***"Check Step 1"*** (ឬ ***"ជាប់គាំងជំហានទី ១ — សុំ hint"***)។
5. ខ្ញុំនឹងពិនិត្យអ្វីដែលអ្នកបានបង្កើត សាកល្បងដំណើរការ ហើយរក្សាទុកឯកសារមតិយោបល់នៅ `reviews/step-01-review.md` ដែលមាន៖
   - ចំណុចដែលជាប់ vs ចំណុចដែលត្រូវកែ
   - ការពិនិត្យចម្លើយ quiz និងការពន្យល់
   - តម្រុយបន្ទាប់ (ឬការពន្យល់ដំណោះស្រាយពេញ *តែនៅពេលអ្នកសុំឱ្យខ្ញុំជួយដោះស្រាយប៉ុណ្ណោះ!*)
