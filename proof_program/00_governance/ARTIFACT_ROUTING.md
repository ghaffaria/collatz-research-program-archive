# سیاست مسیریابی artifactها

## قاعدهٔ canonical

یک artifact فقط یک محل canonical دارد. indexها، branchها و synthesisها آن را با path، size و SHA-256 ارجاع می‌دهند؛ از کپی‌های بی‌هویت و تغییر هم‌زمان چند نسخه جلوگیری شود.

| محصول | محل canonical |
|---|---|
| roadmap، policy، prompt، state و تصمیم معماری | `00_governance/` |
| نمایهٔ گزارش‌ها و منابع موجود | `01_knowledge_base/` |
| intake ادبیات، snapshot منابع، crosswalk و novelty ledger | `01_knowledge_base/literature_refresh/runs/<run-id>/`؛ تصمیم route در `00_governance/decisions/` |
| snapshot و خروجی Phase 0 | `02_phase_0_baseline/runs/<run-id>/` |
| gate نهایی Phase 0 | attestation مستقل در `02_phase_0_baseline/baseline_handoff/<run-id>.gate-attestation.json`؛ run فقط gate candidate دارد |
| discovery packet و representation tournament | `03_discovery/runs/<run-id>/` |
| memoهای sealed و meta-synthesis | `04_multidisciplinary/runs/<run-id>/` |
| shared object، interaction ledger و bridge lemma | `05_interdisciplinary/runs/<run-id>/` |
| obligation/DAG packet منجمد | bytes canonical در `06_obligations/runs/<run-id>/`؛ `node_packets/` فقط pointer/index hash‌شده |
| generator/encoder/formal-source author-side | `07_compilation_runs/runs/<run-id>/` |
| candidate artifact قابل تحویل | bytes canonical در `07_compilation_runs/runs/<run-id>/`؛ `candidate_packages/` فقط pointer/index hash‌شده |
| checker و replay مستقل | `08_verification_runs/runs/<run-id>/` |
| scope/implication audit | `09_audits/runs/<run-id>/` |
| portfolio readiness snapshot | `10_readiness/runs/<run-id>/` |
| تصمیم چرخه و handoff بعدی | `11_iteration_cycles/runs/<run-id>/` |
| Lean source author-side و replay | source در run نویسندهٔ `07` و replay در run مستقل `08`؛ `12_formalization/` فقط statement-alignment، axiom report و pointerهای promotion |
| نتیجهٔ محلی آمادهٔ ارائه | `13_release_candidates/artifact_bundle/<release-id>/` |
| root proof candidate احتمالی | `13_release_candidates/review_packet/<release-id>/` فقط پس از gate |
| obstruction یا counterexample پایدار | bytes در run تولیدکننده/audit؛ `90_obstructions/` فقط pointer/index با scope و hash |
| route ردشده | bytes در run تولیدکننده/audit؛ `91_rejected_routes/` فقط pointer/index با witness و دلیل دقیق |
| review/replay واقعاً بیرونی | `92_external_review/` |
| فایل موقت | `98_scratch/not_evidence/` |
| artifact نامعتبر یا superseded | bytes در run اولیه؛ `99_archive/` فقط pointer/index و دلیل status |

## فایل‌های ممنوع در package نهایی

- `.DS_Store`، cache، virtual environment، build tree و فایل editor؛
- log موقت بدون provenance؛
- binary دانلودی opaque؛
- solver status بدون witness/proof log؛
- فایل از branch یا run دیگر بدون hash و dependency record؛
- نتیجه‌ای که بعد از manifest تغییر کرده است.

## archive و failure

run ناموفق حذف یا جابه‌جا نمی‌شود. status در manifest/registry تغییر می‌کند و یک pointer به `91_rejected_routes` یا `99_archive` افزوده می‌شود. repair همیشه node/run version تازه می‌سازد.

تفکیک مقصدها:

- counterexample یا no-go معتبر و audit‌شده در `90_obstructions/` index می‌شود؛
- تصمیم رد یک route با scope و witness در `91_rejected_routes/` pointer می‌گیرد؛
- artifact نامعتبر، ناقص یا superseded در `99_archive/` pointer می‌گیرد؛
- bytes اصلی run در هیچ‌یک از این انتقال‌ها move، delete یا duplicate نمی‌شوند.
