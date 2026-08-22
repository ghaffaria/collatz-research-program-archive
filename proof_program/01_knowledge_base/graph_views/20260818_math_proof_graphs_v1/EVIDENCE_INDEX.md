# نمایهٔ شواهد

همهٔ pathها نسبت به ریشهٔ `proof_program/` هستند. lineها مربوط به bytes مشاهده‌شده در `2026-08-18` هستند.

| ID | منبع و line | نقش |
|---|---|---|
| `E01` | `00_governance/ROADMAP.md:42-67` | تعریف routeهای F/E/D/X و جدایی cycle از aperiodic |
| `E02` | `00_governance/ROADMAP.md:69-95` | bridge نقطه‌ای، open cut و دو مصرف‌کنندهٔ مستقل |
| `E03` | `00_governance/state/CURRENT_STATE.md:3-18` | snapshot، root status، open cut و gate |
| `E04` | `02_phase_0_baseline/runs/20260804T153207Z__P00__baseline__target-dag-lock__r01/03_output/target_and_negation_card.md:1-63` | R، نقیض، F1، F1-X و الزامات map bridge |
| `E05` | `01_knowledge_base/literature_refresh/runs/20260813T084539Z__KB__literature-refresh__chang-v6-crosswalk__r01/03_output/readiness/LITERATURE_REFRESH_PROOF_OBLIGATION_DAG.json:1-50` | DAG ادبیات، status گره‌ها و open cut |
| `E06` | `01_knowledge_base/literature_refresh/runs/20260813T084539Z__KB__literature-refresh__chang-v6-crosswalk__r01/03_output/audits/arithmetic_model_to_integers_audit.md:39-58` | ledger ادعاها و شکست bridge مدل به اعداد مثبت |
| `E07` | همان فایل `:60-86` | آزمون‌های adversarial، نتایج محلی و repairهای لازم |
| `E08` | `10_readiness/runs/20260807T041620Z__P08__F1-X__n8-pd-core-r01-envelope-audit-readiness__r01/03_output/node_ledger.json:29-215` | R/F/F0/F1/F2 با dependencies و scope |
| `E09` | همان فایل `:217-280` | F1-X، زیرتعهد‌ها و audit محدود envelope |
| `E10` | `00_governance/prompts/NEW_CHAT_MASTER_PROMPT_FA.md:79-108` | معماری اولیهٔ proof DAG |
| `E11` | همان فایل `:135-165` | adversarial suite و routeهای strategy-blocked |
| `E12` | `00_governance/decisions/DECISION-0035-w2-focused-counterexample-renewal-roadmap.md:9-79` | دو route فرضی W2، gateها و ثابت‌ماندن root |

## هشدار provenance

- `E03` snapshot رسمی `2026-08-13T09:42:12Z` است؛ رخدادهای عملیاتی بعدی به‌طور خودکار status ریاضی آن را تغییر نمی‌دهند.
- routeهای W2 در `E12` فقط `HYP/candidate` هستند و طبق همان منبع `proof_candidate=none` باقی می‌ماند.
- edgeهایی با برچسب `working_cut` یا `suggests_next` تحلیل این projection هستند، نه theorem یا verdict canonical.

