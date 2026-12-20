# Learn CI/CD — វគ្គសិក្សាអនុវត្ត ៥ មេរៀន

វគ្គសិក្សាតាមជំហានដើម្បីយល់ពីរបៀបដែល **CI/CD** ដំណើរការក្នុងក្រុមអភិវឌ្ឍកម្មវិធីពិតប្រាកដ — ចាប់ពីការ commit កូដជាមួយ Git រហូតដល់ merge checking ស្វ័យប្រវត្តិ, Jenkins pipelines, cloud AI PR review និងការ deploy។

## ផែនទី ៥ មេរៀន

| មេរៀន | ប្រធានបទ | ស្ថានភាព |
| --- | --- | --- |
| **មេរៀនទី ១** | **មូលដ្ឋាន CI/CD, Git Workflow, Jenkins & Automated Merge Checks** | រួចរាល់ |
| **មេរៀនទី ២** | **Git Branching, Pull Requests & Guarded Auto-Fix Pipelines** *(ករណីសិក្សា From Alert to Auto-Fix)* | រួចរាល់ |
| មេរៀនទី ៣ | Jenkins Pipelines (`Jenkinsfile`), Agents & Red-Then-Green Testing | បន្តពេលអ្នកប្រាប់ `next lesson` |
| មេរៀនទី ៤ | GitHub Actions, Docker Sandboxes & Cloud AI Review/Fix Workflows | មិនទាន់បើក |
| មេរៀនទី ៥ | Continuous Delivery/Deployment, Environments & Monitoring | មិនទាន់បើក |

## Folder អនុវត្ត & Bonus

- **គម្រោងអនុវត្តសាងសង់ដោយខ្លួនឯង (មេរៀន ១ + ២, មានតែ Docs ជាភាសាខ្មែរ)៖** [practice-project-safe-ci/README.md](practice-project-safe-ci/README.md) — បេសកកម្ម ៦ ជំហាន, quizzes, research guide, hints, daily quiz & ផែនការ ១ ម៉ោង។
- **Cloud AI PR Review (Gemini / ChatGPT)៖** [README.km.md](bonus-ai-pr-review/README.km.md) ([English](bonus-ai-pr-review/README.md)) — GitHub Actions workflow រួចរាល់សម្រាប់ប្រើ + Python reviewer មាន offline `--dry-run`។
- **ផែនទីបង្ហាញផ្លូវពេញលេញ (គ្រប់ folder & file)៖** [ROADMAP.km.md](ROADMAP.km.md)

---

## ចាប់ផ្តើមរហ័ស — មេរៀនទី ១
- **ឯកសារ៖** [MD (ខ្មែរ)](lesson-01-cicd-basics-git-jenkins/docs/lesson-01-guide.km.md) · [MD (EN)](lesson-01-cicd-basics-git-jenkins/docs/lesson-01-guide.md) · [PDF (EN)](lesson-01-cicd-basics-git-jenkins/docs/lesson-01-guide.pdf) · [PPTX (EN)](lesson-01-cicd-basics-git-jenkins/docs/lesson-01-slides.pptx)
- **Lab៖** [lab/README.km.md](lesson-01-cicd-basics-git-jenkins/lab/README.km.md) → `python3 scripts/run_ci_check.py`

## ចាប់ផ្តើមរហ័ស — មេរៀនទី ២
- **ឯកសារ៖** [MD (ខ្មែរ)](lesson-02-branching-prs-autofix/docs/lesson-02-guide.km.md) · [MD (EN)](lesson-02-branching-prs-autofix/docs/lesson-02-guide.md) · [PDF (EN)](lesson-02-branching-prs-autofix/docs/lesson-02-guide.pdf) · [PPTX (EN)](lesson-02-branching-prs-autofix/docs/lesson-02-guide.pptx)
- **Lab៖** [lab/README.km.md](lesson-02-branching-prs-autofix/lab/README.km.md) → `python3 scripts/run_lesson2_checks.py`

ពេលអ្នករួចរាល់បន្តទៅ **មេរៀនទី ៣** សូមប្រាប់ **`next lesson`**។
