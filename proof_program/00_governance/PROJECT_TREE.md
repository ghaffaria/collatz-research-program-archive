# درخت پروژه

## درخت سطح بالا

```text
proof_program/
├── 00_governance/          سیاست، roadmap، prompt، state، template و تصمیم‌ها
├── 01_knowledge_base/      registry پژوهش‌های پروژه/جهان، محیط، skill و claimها
├── 02_phase_0_baseline/    snapshot، target lock، map convention، DAG و GO/NO_GO
├── 03_discovery/           obstruction-first discovery و representation tournament
│   └── branches/
│       ├── F_first_descent/
│       ├── E_failure_modes/
│       ├── D_direct_or_new/
│       └── X_exploratory_nonroute/
├── 04_multidisciplinary/   brief مشترک، memoهای sealed و meta-synthesis غیرتلفیقی
├── 05_interdisciplinary/   shared object، translation، bridge و مدل تلفیقی
├── 06_obligations/         DAG snapshot، node packet، open cut و TCB ledger
├── 07_compilation_runs/    artifactهای author-side و packageهای candidate
├── 08_verification_runs/   checker و replay مستقل
├── 09_audits/              ممیزی claim، route و artifact
├── 10_readiness/           node ledger، decisive cut و release gate
├── 11_iteration_cycles/    تصمیم continue/rework/kill و handoff چرخهٔ بعد
├── 12_formalization/       index/promotion برای Lean statement-alignment، axiom و build evidence
├── 13_release_candidates/  فقط نتایج محلی یا proof candidate عبورکرده از gate
├── 90_obstructions/        خانواده‌های مانع، counterexample و no-go محدود
├── 91_rejected_routes/     routeهای refuted/strategy-blocked/superseded
├── 92_external_review/     بازتولید و داوری انسانی/بیرونی
├── 98_scratch/not_evidence/
└── 99_archive/             snapshot و artifact نامعتبر یا superseded
```

## معنای شاخه‌ها

| شاخه | نقش منطقی | وضعیت آغازین |
|---|---|---|
| `F_first_descent` | مسیر کامل `F0 AND F1 AND F2`؛ تمرکز کنونی روی `F1-X` | زنده ولی باز |
| `E_failure_modes` | مسیر کامل `E0 AND E1 AND E2` | زنده؛ `E1` و `E2` هر دو باز |
| `D_direct_or_new` | هر مسیر مستقیم تازه با DAG کامل | هنوز candidate ندارد |
| `X_exploratory_nonroute` | representation یا experiment بدون implication کامل | proof route نیست تا promotion رسمی |

پوشهٔ `F_first_descent/07_directions/inverse_tree_lp` یک جهت پژوهشی غیرجامع به‌سوی `F1` است، نه فرزند لازم DAG. همین قاعده برای `adaptive_ranking` برقرار است. معماری دقیق finite-state bounded-correction با block length سراسراً محدود در archive مانعها می‌ماند و نباید با نام تازه دوباره زنده شود.

## ساختار canonical هر run

هر فاز پوشهٔ `runs/` دارد. نام run:

```text
YYYYMMDDTHHMMSSZ__Pxx__branch-or-node__short-slug__rNN
```

داخل run از template زیر استفاده شود:

```text
00_input/        input packet، upstream refs و hashها
01_contract/     task، prompt، acceptance، budget و execution contract
02_source/       notes، code، encoder یا formal source نویسنده
03_output/       result و outputهای اصلی
04_certificate/  witness/certificate/proof-log در صورت وجود
05_tests/        microcase، property، mutation و failure evidence
06_logs/         commands، rejected candidates، stderr/stdout و telemetry
07_environment/  platform، dependency و toolchain probe
08_manifest/     file ledger، SHA-256 و sidecar
09_handoff/      narrow claim، open bridges، next owner و next phase
```

Generator، verifier و auditor باید runهای جدا داشته باشند. verifier حق ندارد output خود را داخل package نویسنده بنویسد.

در workflow فعلی Lean، source author-side در run فاز `07` و replay مستقل در run فاز `08` canonical است. پوشه‌های `12_formalization/lean/` و `12_formalization/builds/` bytes را کپی نمی‌کنند و فقط pointer/promotion index با path، size و SHA-256 نگه می‌دارند؛ statement-alignment و axiom reportهای تازه می‌توانند artifact مستقل همان حوزه باشند.
