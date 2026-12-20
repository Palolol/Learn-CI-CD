# មេរៀនទី ១៖ មូលដ្ឋាន CI/CD, Git Workflow & Jenkins Basics

> **វឌ្ឍនភាពវគ្គសិក្សា៖** មេរៀនទី ១ នៃ ៥  
> **គោលដៅស្នូល៖** យល់ពីរបៀបដែលក្រុមបច្ចេកទេសធ្វើស្វ័យប្រវត្តិកម្ម **commit checking** និង **merge checking** ដោយប្រើ **Git**, **Jenkins** និងឧបករណ៍ CI/CD ទំនើបផ្សេងៗ។

---

## ១. ហេតុអ្វីបានជា CI/CD កើតមាន?

ស្រមៃថាមានអ្នកអភិវឌ្ឍ ៣ នាក់កែគម្រោងតែមួយដោយដៃ៖
- អ្នកទី ១ កែ function ហើយភ្លេចរត់ tests។
- អ្នកទី ២ commit កូដដែលមានកំហុស syntax ឬ import ខូច។
- អ្នកទី ៣ upload ឯកសារទៅ server ម៉ោង ២ យប់ ហើយធ្វើឱ្យ production គាំង។

**CI/CD** ដោះស្រាយបញ្ហានេះដោយដាក់ **មនុស្សយន្តស្វ័យប្រវត្តិ (pipeline)** នៅចន្លោះកូដដែលអ្នកកែ និង codebase រួម/server។ រាល់ពេលនរណាម្នាក់ commit, push ឬបើក Pull Request (PR) ប្រព័ន្ធស្វ័យប្រវត្តិនឹងពិនិត្យការងារនោះភ្លាមៗ។

### ពាក្យ ៣ ដែលមនុស្សតែងច្រឡំ

| ពាក្យ | ឈ្មោះពេញ | អត្ថន័យ | ឧទាហរណ៍ |
| --- | --- | --- | --- |
| **CI** | Continuous Integration | ផ្ទៀងផ្ទាត់កូដដោយស្វ័យប្រវត្តិរាល់ push/PR (lint, build, test) ដើម្បីចាប់ bug *មុន* merge ចូល `main` | រត់ `lint_check.py` + `unittest` លើគ្រប់ PR |
| **CD (1)** | Continuous Delivery | រៀបចំ release ដែលបានតេស្តរួចដោយស្វ័យប្រវត្តិ (Docker image, ZIP, package)។ មនុស្សចុច "Approve" ដើម្បី release ទៅ production | Build artifact & deploy ទៅ staging; រង់ចាំអនុម័តទៅ prod |
| **CD (2)** | Continuous Deployment | ដូច Continuous Delivery ដែរ **លើកលែងតែ** កូដដែលជាប់ត្រូវបានបញ្ជូនទៅ production **ស្វ័យប្រវត្តិ** គ្មានការចុចដោយដៃ | Push ទៅ `main` → auto-test → live ក្នុង ៥ នាទី |

> **វិធីចងចាំ៖** **CI** គឺជា *អ្នកត្រួតពិនិត្យសុវត្ថិភាពមុន merge* ហើយ **CD** គឺជា *ក្រុមដឹកជញ្ជូនក្រោយ merge*។

---

## ២. លំហូរស្វ័យប្រវត្តិពី Commit ទៅ Merge

```mermaid
flowchart LR
    A["1. កែកូដលើ Feature Branch"] --> B["2. git commit (Local Git Hooks)"]
    B -->|ជាប់| C["3. git push ទៅ Remote"]
    B -.->|ធ្លាក់| A
    C --> D["4. បើក Pull Request"]
    D --> E["5. CI Server ដំណើរការ (Jenkins / GH Actions)"]
    E --> F{"Lint + Build + Tests ជាប់?"}
    F -->|បាទ: Green Check| G["6. Review & Merge ចូល main"]
    F -->|ទេ: Red X| H["Merge ត្រូវបានទប់ស្កាត់! កែ & Push ម្តងទៀត"]
    H --> A
```

មាន**ស្រទាប់ការពារ ២ ជាន់**៖
1. **Local Check (Commit Checking)៖** Git hooks រត់លើ*កុំព្យូទ័រផ្ទាល់*ពេលអ្នកវាយ `git commit`។ ផ្តល់មតិត្រឡប់រហ័សក្នុងប៉ុន្មានវិនាទី!
2. **Server Check (Merge Checking)៖** Jenkins ឬ GitHub Actions រត់លើ *server ស្អាតមួយ* ពេលអ្នក push ឬបើក PR។ គ្មានអ្នកណាអាចរំលងវាបានទេ!

---

## ៣. មូលដ្ឋាន Git & Git Hooks

- **Repository (`repo`)**៖ folder គម្រោង + ប្រវត្តិទាំងមូលក្នុង `.git/`។
- **Branch**៖ ខ្សែការងារដាច់ដោយឡែក (ឧ. `feature/add-divide`) ដើម្បីរក្សា `main` ឱ្យស្អាត។
- **Commit**៖ snapshot នៃការផ្លាស់ប្តូរជាមួយសារពន្យល់។
- **Push & Pull Request (PR)**៖ ផ្ញើ branch ទៅ GitHub/GitLab ដើម្បីសុំ review + CI check មុន merge ចូល `main`។
- **Branch Protection Rule**៖ ច្បាប់ GitHub/GitLab ដែល**បិទប៊ូតុង Merge** រហូតទាល់តែមានការអនុម័ត និង CI checks ជាប់ទាំងអស់។

### Git Hooks ក្នុង Lab មេរៀនទី ១
- `pre-commit` → រត់ `scripts/run_ci_check.py` (ទប់ស្កាត់ commit បើ lint ឬ tests ធ្លាក់)
- `commit-msg` → បង្ខំទម្រង់ **Conventional Commits** (`feat:`, `fix:`, `docs:`, `test:`, `chore:`...)
- `pre-push` → ប្រើសម្រាប់ checks យឺតៗមុនពេល push ចេញពីម៉ាស៊ីន

> **ចំណុចសំខាន់៖** Local hooks អាចត្រូវបានរំលងដោយ `git commit --no-verify`។ ដូច្នេះក្រុមតែងប្រើ hooks រួមជាមួយ **central CI server** ដូចជា Jenkins ឬ GitHub Actions!

---

## ៤. តើ Jenkins គឺជាអ្វី?

**Jenkins** គឺជា open-source automation server ល្បីល្បាញបំផុតសម្រាប់ CI/CD។
1. **Controller (ខួរក្បាល)៖** បង្ហាញ web UI, ទទួល Git webhooks, កំណត់កាលវិភាគ jobs និងរក្សា logs។
2. **Agent / Node (កម្មករ)៖** ម៉ាស៊ីន ឬ container ដែលរត់ពាក្យបញ្ជាពិត (`python3`, `npm test`, `docker build`)។
3. **Webhook៖** សារជូនដំណឹងស្វ័យប្រវត្តិពី GitHub/GitLab ទៅ Jenkins ពេលមាន push/PR។
4. **Pipeline (`Jenkinsfile`)៖** ឯកសារអត្ថបទក្នុង Git repo ដែលកំណត់ stages ទាំងអស់ជាកូដ (*Pipeline as Code*)។

### ការអាន `Jenkinsfile` (Groovy)
```groovy
pipeline {
    agent any                            // 1. រត់លើ worker node ណាដែលទំនេរ
    stages {
        stage('Checkout') {              // 2. ទាញកូដចុងក្រោយពី Git
            steps { checkout scm }
        }
        stage('Lint & Syntax Check') {   // 3. ពិនិត្យ syntax & ទម្រង់កូដ
            steps { sh 'python3 scripts/lint_check.py' }
        }
        stage('Unit Tests') {            // 4. រត់ unit tests ស្វ័យប្រវត្តិ
            steps { sh 'python3 -m unittest discover -s tests -v' }
        }
        // --- TRY IT #6: ដក comment ដើម្បីបន្ថែម stage សាកល្បង smoke check ---
        // stage('Smoke Run') {
        //     steps { sh 'python3 app/calculator.py' }
        // }
    }
    post {
        success { echo 'Safe to merge!' }
        failure { echo 'Merge blocked!' }
    }
}
```

---

## ៥. ការប្រៀបធៀបឧបករណ៍ CI/CD

| ឧបករណ៍ | ឯកសារ Config | ភាសា | Hosting | ចំណុចខ្លាំង |
| --- | --- | --- | --- | --- |
| **Jenkins** | `Jenkinsfile` | Groovy | Self-hosted | Plugin ច្រើន, គ្រប់គ្រងបានពេញ, free open-source |
| **GitHub Actions** | `.github/workflows/*.yml` | YAML | Cloud / self | មិនបាច់រៀបចំច្រើនលើ GitHub, PR checks មានស្រាប់ |
| **GitLab CI/CD** | `.gitlab-ci.yml` | YAML | Cloud / self | រួមបញ្ចូល Git + CI + container registry |
| **CircleCI** | `.circleci/config.yml` | YAML | Cloud / server | Caching លឿន & parallel test jobs |

---

## ៦. របៀបដែល Pass/Fail ដំណើរការ៖ Exit Codes

- **Exit code `0`** → **PASS** (បន្តទៅ stage បន្ទាប់)
- **Exit code មិនមែនសូន្យ (`1`, `2`...)** → **FAIL** (ឈប់ភ្លាម, ទប់ស្កាត់ commit/merge!)

---

## ៧. Lab អនុវត្ត៖ ដក Comment → រត់ → រៀន (`TRY IT #1` – `#6`)

Lab នៅក្នុង [`../lab/README.km.md`](../lab/README.km.md) ជាប់ទាំងអស់ពេលរត់ដំបូង។ គ្រាន់តែ**ដក comment**, **រត់**, មើលលទ្ធផល ហើយ**ដាក់ comment វិញ**៖

| # | ទីតាំងដក Comment | ពាក្យបញ្ជា | លទ្ធផលដែលនឹងឃើញ |
| --- | --- | --- | --- |
| **#1** | `app/calculator.py` (`return a - b`, comment `return a + b`) | `python3 scripts/run_ci_check.py` | Lint ជាប់, Tests **ធ្លាក់** → `BLOCKED [X]` |
| **#2** | `app/calculator.py` (`breakpoint()`) | `python3 scripts/run_ci_check.py` | Lint **ធ្លាក់ភ្លាម**; tests ត្រូវបានរំលង (fail-fast) |
| **#3** | `scripts/lint_check.py` (`print(` rule) | `python3 scripts/lint_check.py` | ច្បាប់ lint ផ្ទាល់ខ្លួនចាប់ `print(` ក្នុង `app/` |
| **#4** | `app/calculator.py` (`power`) + `tests/test_calculator.py` (`test_power`) | `python3 scripts/run_ci_check.py` | បន្ថែម feature + unit test |
| **#5** | `tests/test_calculator.py` (`test_intentional_fail`) | `python3 scripts/run_ci_check.py` | Assertion ខុស (`2 + 2 != 5`) ទប់ស្កាត់ merge |
| **#6** | `scripts/run_ci_check.py` (`"Smoke Run"` stage) | `python3 scripts/run_ci_check.py` | បន្ថែម stage ទី ៣ (ប្រៀបធៀបជាមួយ `Jenkinsfile` & YAML) |

---

## បន្តទៅមេរៀនទី ២
អាន [lesson-02-guide.km.md](../../lesson-02-branching-prs-autofix/docs/lesson-02-guide.km.md)។
