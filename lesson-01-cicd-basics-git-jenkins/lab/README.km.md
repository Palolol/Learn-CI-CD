# Lab មេរៀនទី ១៖ Local CI, Git Hooks & Jenkinsfile

គម្រោងតូចនេះជួយអ្នកសាកល្បង **automated commit & merge checking** លើម៉ាស៊ីនផ្ទាល់ ដោយមិនបាច់ដំឡើង Jenkins server ទេ។

## ឯកសារខាងក្នុង
| Path | តួនាទី |
| --- | --- |
| `app/calculator.py` | កម្មវិធី Python គំរូ (`add`, `subtract`, `multiply`, `divide`) |
| `tests/test_calculator.py` | unit tests ស្វ័យប្រវត្តិ (Python `unittest`) |
| `scripts/lint_check.py` | ពិនិត្យ syntax & ទម្រង់កូដ (មិនបាច់ `pip install`) |
| `scripts/run_ci_check.py` | Local CI simulator តំណាង Jenkins stages + Merge Gate |
| `hooks/pre-commit` | Git hook ទប់ស្កាត់ commit ពេល lint/tests ធ្លាក់ |
| `hooks/commit-msg` | Git hook ពិនិត្យទម្រង់សារ commit (Conventional Commits) |
| `scripts/install_hooks.sh` | ដំឡើង hooks ចូល `.git/hooks/` |
| `ci-configs/Jenkinsfile` | Declarative Jenkins Pipeline |
| `ci-configs/github-actions-ci.yml` | GitHub Actions workflow ដូចគ្នាសម្រាប់ប្រៀបធៀប |

## ការពិសោធន៍ ដក Comment ដើម្បីតេស្ត (`TRY IT #1` – `#6`)

| # | ទីតាំងដក Comment | ពាក្យបញ្ជា | អ្វីដែលអ្នកនឹងឃើញ |
| --- | --- | --- | --- |
| **#1** | `app/calculator.py` (`return a - b`, comment `return a + b`) | `python3 scripts/run_ci_check.py` | Lint ជាប់, Unit Tests **FAIL** → `MERGE GATE: BLOCKED [X]` |
| **#2** | `app/calculator.py` (`breakpoint()`) | `python3 scripts/run_ci_check.py` | Lint **FAIL** ភ្លាមៗ; Tests ត្រូវរំលង (fail-fast!) |
| **#3** | `scripts/lint_check.py` (`print(` rule) | `python3 scripts/lint_check.py` | ច្បាប់ lint ផ្ទាល់ខ្លួន |
| **#4** | `app/calculator.py` (`power()`) + `tests/test_calculator.py` (`test_power()`) | `python3 scripts/run_ci_check.py` | បន្ថែម feature + test |
| **#5** | `tests/test_calculator.py` (`test_intentional_fail()`) | `python3 scripts/run_ci_check.py` | Assertion ខុស (`2 + 2 != 5`) ទប់ស្កាត់ merge |
| **#6** | `scripts/run_ci_check.py` (`"Smoke Run"`) | `python3 scripts/run_ci_check.py` | បន្ថែម stage ទី ៣ |

## ដំណើរការ Baseline
```bash
cd lesson-01-cicd-basics-git-jenkins/lab
python3 scripts/run_ci_check.py
```
លទ្ធផលរំពឹងទុក៖ `MERGE GATE: PASSED [OK]`។
