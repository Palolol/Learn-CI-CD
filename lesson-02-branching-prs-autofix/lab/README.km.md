# Lab មេរៀនទី ២៖ Branching, PR Guards & Alert-to-Auto-Fix Rules

បំផុសគំនិតពី **"From Alert to Auto-Fix"** (Kim Ang Kheang / TFDevs, CODE-C 2026)។  
ដំណើរការលើម៉ាស៊ីនផ្ទាល់ (មិនបាច់ `pip install`) និង**ជាប់ទាំងអស់ពេលរត់ដំបូង**!

```bash
cd lesson-02-branching-prs-autofix/lab
python3 scripts/run_lesson2_checks.py
```

## ការពិសោធន៍ ដក Comment ដើម្បីតេស្ត (`TRY IT #1` – `#5`)

| # | ទីតាំងដក Comment | អ្វីដែលអ្នកនឹងឃើញ |
| --- | --- | --- |
| **#1** | `app/classifier.py` (`if events >= 1:`) | Unit test ចាប់ការបន្ធូរបន្ថយ Gate 1! |
| **#2** | `app/scrubber.py` (comment `user_id` rule) | Unit test ធ្លាក់ភ្លាមព្រោះ PII (`u-9988`) លេចធ្លាយ! |
| **#3** | `tests/test_autofix_rules.py` (`test_regression_example_missing_guard`) | **Red-then-green**៖ test បរាជ័យទប់ស្កាត់ merge រហូតកែកូដ |
| **#4** | `sample_payloads/sample_pr_diff.txt` (`+++ b/payments/checkout.py`) | **Gate 2** ទប់ស្កាត់ PR ព្រោះ `payments/` នៅលើ deny-list! |
| **#5** | `scripts/run_lesson2_checks.py` (`AUTOFIRE_MODE = "off"`) | Kill switch បញ្ឈប់ដោយសុវត្ថិភាពមុនការហៅ AI! |
