# តម្រុយជាជំហានៗ (សាកល្បងដោយខ្លួនឯងមុនពេលបើក!)

> **គ្មានកូដដំណោះស្រាយនៅទីនេះទេ** — មានតែការណែនាំស្រាលៗពី Hint 1 ដល់ Hint 3។ ចុចបើកតែពេលអ្នកជាប់គាំងពិតប្រាកដ!

---

## តម្រុយជំហានទី ១ — Branching, Module បញ្ជាទិញស្នូល & Unit Tests

<details>
<summary><strong>Hint 1 — ការរៀបចំ folder & Python imports</strong></summary>

ដាក់ឯកសារសម្គាល់ package ទទេមួយក្នុង folder `app` របស់អ្នក ដើម្បីឱ្យ tests អាច import module បានស្រួល ហើយបន្ថែមទីតាំង `workspace/` ទៅក្នុង module search path របស់ Python ក្នុងឯកសារ test (ឬដំណើរការ `python3 -m unittest discover` ពីក្នុង `workspace/`)។
</details>

<details>
<summary><strong>Hint 2 — ការដោះស្រាយទិន្នន័យខុសឱ្យស្អាត</strong></summary>

ពិនិត្យទិន្នន័យមិនត្រឹមត្រូវ*នៅផ្នែកខាងលើបង្អស់*នៃ function ("guard clause") ហើយ raise `ValueError` ជាមួយសារខ្លីច្បាស់លាស់ (ឧ. តម្លៃអវិជ្ជមាន vs បរិមាណ `<= 0`)។ សម្រាប់បញ្ជីទំនិញទទេ/បាត់ ពិនិត្យ truthiness មុនពេល loop។
</details>

<details>
<summary><strong>Hint 3 — លេខទសភាគ & ការតេស្ត exceptions</strong></summary>

ពេលតេស្តភាគរយដូចជា `10%` ឬពន្ធ `7%` លេខ floating-point អាចចេញ `10.999999999999998`។ ស្រាវជ្រាវ `assertAlmostEqual` ក្នុង `unittest` (ឬ rounding / `Decimal`) និង `with self.assertRaises(ValueError):` សម្រាប់ទិន្នន័យមិនត្រឹមត្រូវ។
</details>

---

## តម្រុយជំហានទី ២ — Linter & Git Hooks

<details>
<summary><strong>Hint 1 — ការរកកំហុស syntax ដោយសុវត្ថិភាព</strong></summary>

ប្រើ module `ast` មានស្រាប់របស់ Python ដើម្បី parse អត្ថបទកូដទៅជា syntax tree ដោយមិនបាច់រត់ឯកសារនោះ។ ចាប់ `SyntaxError` ហើយបង្ហាញឈ្មោះឯកសារ និងលេខបន្ទាត់។
</details>

<details>
<summary><strong>Hint 2 — ការអានសារ commit ក្នុង `commit-msg`</strong></summary>

Git បញ្ជូនផ្លូវឯកសារបណ្តោះអាសន្ននៃសារ commit ជា argument ទីមួយ (`$1`) ទៅកាន់ hook `commit-msg`។ អានតែបន្ទាត់ទីមួយ ហើយកុំភ្លេចរំលងបន្ទាត់ដែលចាប់ផ្តើមដោយ `Merge ` ដើម្បីកុំឱ្យរាំងស្ទះ merge commits ធម្មតា។
</details>

---

## តម្រុយជំហានទី ៣ — CI Simulator, Jenkinsfile & GitHub Actions

<details>
<summary><strong>Hint 1 — ការឈប់នៅកំហុសដំបូង</strong></summary>

រក្សាបញ្ជី stages តាមលំដាប់ក្នុង simulator របស់អ្នក។ Loop តាមលំដាប់នោះ; ភ្លាមៗដែល stage ណាមួយត្រឡប់ exit code មិនមែនសូន្យ ចូរបង្ហាញសារ BLOCKED ហើយ return `1` ភ្លាមជំនួសឱ្យការរត់ stages បន្ទាប់។
</details>

<details>
<summary><strong>Hint 2 — រក្សា Jenkins & GitHub Actions ឱ្យស្របគ្នា</strong></summary>

ឯកសារ config ទាំងពីរគួរហៅផ្លូវ script ដូចគ្នាដែលអ្នករត់លើម៉ាស៊ីនផ្ទាល់។ វិធីនេះ អ្វីដែលជាប់ក្នុង terminal របស់អ្នក នឹងដំណើរការដូចគ្នាលើ server។
</details>

---

## តម្រុយជំហានទី ៤ — Classifier, Severity & Gate 1

<details>
<summary><strong>Hint 1 — ប្រើ lookup table ជំនួស `if/elif` វែងៗ</strong></summary>

រក្សាទុកការផ្គូផ្គងឈ្មោះ alert → ប្រភេទ ក្នុង dictionary។ ការប្រើ `.get(name, "unclassified")` ធ្វើឱ្យការបន្ថែម alert ថ្មីចំណាយតែមួយបន្ទាត់ និងការពារកុំឱ្យ alert មិនស្គាល់ធ្លាក់ចូលប្រភេទខុសស្ងាត់ៗ។
</details>

<details>
<summary><strong>Hint 2 — លំដាប់នៃការពិនិត្យក្នុង `severity()`</strong></summary>

ពិនិត្យច្បាប់ `security` *មុន*ពេលអនុវត្តកម្រិត `dev` cap — បើមិនដូច្នោះទេ `dev` នឹងបន្ទាប security compromise ពី `SEV1` មក `SEV3` ដោយអចេតនា!
</details>

---

## តម្រុយជំហានទី ៥ — Scrubber & Gate 2 PR Guard

<details>
<summary><strong>Hint 1 — លុបមុន, បិទបាំងទីពីរ, វាស់ទំហំទីបី</strong></summary>

ដក top-level dictionary keys ហាមឃាត់ចេញ*មុន*ពេលបំប្លែងជាអត្ថបទ និងប្រើ regex redaction។ វាស់ទំហំជា UTF-8 bytes (មិនមែនចំនួនតួអក្សរ!) ពេលប្រៀបធៀបនឹង byte cap របស់អ្នក។
</details>

<details>
<summary><strong>Hint 2 — ការអាន unified diff headers</strong></summary>

ក្នុង unified diff ស្តង់ដារ បន្ទាត់បន្ថែមចាប់ផ្តើមដោយ `+` (តែមិនមែន `+++`), បន្ទាត់លុបចាប់ផ្តើមដោយ `-` (តែមិនមែន `---`), ហើយ path របស់ file គោលដៅនៅលើបន្ទាត់ `+++ b/`។ រំលងបន្ទាត់ comment បើអ្នកដាក់កំណត់ចំណាំ `TRY IT` ក្នុង sample diff របស់អ្នក។
</details>

---

## តម្រុយជំហានទី ៦ — Red-Then-Green PR

<details>
<summary><strong>Hint 1 — ជ្រើសកំហុសតូច និងពិតប្រាកដ</strong></summary>

ឧទាហរណ៍ល្អ៖ ភ្លេចពិនិត្យ item `None` ក្នុងបញ្ជីទំនិញ, គិតពន្ធមុនបញ្ចុះតម្លៃ, ឬភ្លេចករណីគែម `discount == 100`។
</details>

<details>
<summary><strong>Hint 2 — រក្សាទុកលទ្ធផលទាំងពីរជាភស្តុតាង</strong></summary>

រត់ test suite ម្តងពេល bug នៅមាន (រក្សាទុកលទ្ធផល fail ខ្លី), កែដោយកូដតូចបំផុត ហើយរត់ម្តងទៀត (រក្សាទុកលទ្ធផល pass) ដើម្បីដាក់ក្នុង `pr-summary.md`។
</details>
