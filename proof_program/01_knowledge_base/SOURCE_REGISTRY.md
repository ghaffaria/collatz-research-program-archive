# Registry منابع پایه

تاریخ snapshot اولیه: `2026-08-04`. Phase 0 باید hashها و وضعیت محیط را دوباره probe کند؛ این جدول baseline است، نه ادعای immutable بودن آینده.

## گزارش‌های اصلی

| فایل در پوشهٔ والد | نقش | SHA-256 |
|---|---|---|
| `01_project_history_and_findings.md` | تاریخ پروژه، artifactها و failureها | `70bd7d25500576748a916ad34d35d24a7ef27e4a6e6b5f31dd018fceca0eeaaf` |
| `02_global_history_of_collatz_proof_attempts.md` | پژوهش‌ها و تلاش‌های جهانی | `2b176b1f70c5729d0fdb2a643732fa59fa45f8367a60a0224510863cf7b372aa` |
| `03_cross_disciplinary_methods_and_codex_skills.md` | روش‌ها و skillهای تیمی | `2e293ea226875cc65997618c48f460777dff936c8ca14faabeabd6c9257b3b7c` |
| `04_ultimate_collatz_proof_standard_and_readiness.md` | standard، DAG و readiness baseline | `8d8df3b9e0e2dfdc2c1da91cc8ceaafc7bf050fb4ca1f2fa14e5f7bef2fd4a56` |
| `05_the_mind_of_a_mathematician_skill_and_evaluation.md` | discovery skill و ارزیابی آن | `3acddb796e91bb27fba3aa188c1ea858ab7f11bbd5a13736ff64f9fdc7f39e49` |
| `06_compile_proof_obligation_skill_and_evaluation.md` | compiler، benchmark، retest و forward | `c093b1ebd22c2fefc044adf8f2e09f21e2d019eac68ddf664cf12b04167204b8` |

## محیط و formalization

| فایل/پوشه | نقش | SHA-256 در صورت تک‌فایل |
|---|---|---|
| `RESEARCH_ENVIRONMENT.md` | دستورهای محیط و محدودیت reproducibility | `e6e1c4dd44d7705bc3085dafeb87e8eb36302b396e4dea177cdb25f77e8b65f8` |
| `environment_validation_2026-08-04.md` | probe و smoke evidence | `22c6cd6ac79c74be486b39fb8e746e9f7594fac94607515af87269d85e7831a9` |
| `requirements-research.lock.txt` | Python dependency snapshot | `ebed12e55f3a7c360bdbf9bcb378df3ede72dd692897407af52400e4bc0f2b28` |
| `Brewfile.research` | native tool inventory | `303111bed541e7c7e811e5d0100a95803c139436bc14038d65f92db10dd25cc7` |
| `collatz_project/` | Lean/mathlib project و lockfileها | Phase 0 باید tree hash و clean build تازه ثبت کند |

## گزارش‌های مستقل forward `L13/16`

| فایل | verdict/scope | SHA-256 |
|---|---|---|
| `compile_proof_obligation_evaluation/forward_collatz/verifier/report.md` | `verified-exact-certificate` فقط برای claim محلی | `97fe3111b60ff2e09cbf06b8d49a49d310fd613d6be72b4c9c8e56f16c65f417` |
| `compile_proof_obligation_evaluation/forward_collatz/auditor/report.md` | `valid-local-result`؛ provenance تاریخی incomplete | `d5ed815642220a7fb4227ab5bd12a45410ffcd375a467f4e2ca0e48cf204a749` |
| `compile_proof_obligation_evaluation/forward_collatz/readiness/report.md` | `L13/16` level 9 محلی؛ root gate FAIL | `d4d2ce4e4fec9ab8c2dbcc922b347e7f7a83849d9a3edab93b045ba3b04ace35` |

## skillها

نسخه‌های installed در `[LOCAL_USER_HOME]/.codex/skills/` و source-local در `[LOCAL_PROJECT_ROOT]/codex_skills/` قرار دارند. Phase 0 باید `SKILL.md` و referenceهای routed نسخهٔ جاری را بخواند و hash بگیرد. skillهای اصلی:

- `the-mind-of-a-mathematician`
- `collatz-multidisciplinary`
- `collatz-interdisciplinary`
- `compile-proof-obligation`
- `collatz-certificate-verifier`
- `collatz-proof-auditor`
- `collatz-proof-readiness-assessor`

## precedence

گزارش `06` و readiness forward فقط assurance همان `L13/16` را نسبت به snapshot قدیمی‌تر گزارش `04` به‌روز می‌کنند. آن‌ها theorem strength یا وضعیت `F1`، `E1`، `E2` و `R` را تغییر نداده‌اند. هر تعارض آینده باید با node version، تاریخ، path و hash حل شود؛ «فایل جدیدتر» به‌تنهایی حق تقویت claim ندارد.
