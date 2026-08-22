# نمایهٔ شواهد

همهٔ pathها نسبت به ریشهٔ `proof_program/` هستند. lineها برای bytes مشاهده‌شده در `2026-08-19` ثبت شده‌اند.

| ID | منبع و line | نقش |
|---|---|---|
| `V01` | `00_governance/ARTIFACT_ROUTING.md:3-31` | ownership و محل canonical artifactها |
| `V02` | `00_governance/RUN_PROTOCOL.md:3-27,48-70` | freeze، manifest، نقش‌های مستقل و gate انتقال |
| `V03` | `00_governance/state/CURRENT_STATE.md:3-26` | status ریشه و قوی‌ترین evidence فعلی |
| `V04` | `01_knowledge_base/literature_refresh/runs/20260813T084539Z__KB__literature-refresh__chang-v6-crosswalk__r01/03_output/intake/SOURCE_MANIFEST.json:1-35,147-278` | هویت Chang، Collatz Lab، Barina، Tao و Terras |
| `V05` | همان run، `03_output/intake/REPRODUCIBILITY_LEDGER.json:1-117` | status و limitationهای replay |
| `V06` | همان run، `03_output/intake/CLAIM_INVENTORY.jsonl:1-14` | claimهای normalized و verdictهای scope-limited |
| `V07` | همان run، `03_output/audits/EXTERNAL_EVIDENCE_VERDICTS.json:1-23` | verdict کلی و strongest survivors |
| `V08` | همان run، `03_output/crosswalk/LITERATURE_PROJECT_CROSSWALK.json:814-947` | نگاشت Chang/Lean/Barina به nodeهای پروژه |
| `V09` | همان run، `03_output/readiness/LITERATURE_REFRESH_PROOF_OBLIGATION_DAG.json:22-50` | status نهایی گره‌های evidence/obligation |
| `V10` | همان run، `03_output/readiness/READINESS_REPORT_FA.md:3-45` | محورهای مستقل readiness و عدم root closure |
| `V11` | همان run، `03_output/audits/LEAN_EXTERNAL_ARTIFACT_VERIFICATION.md:3-23` | statement دقیق Lean و مرز Barina replay |
| `V12` | همان run، `03_output/audits/code_lean_repro_audit.md:76-111,126-189` | B71، findings، replay، TCB و non-claims |
| `V13` | `12_formalization/lean_sandbox/SCOPE.md:1-5` | smoke theorem و منع استناد به آن به‌عنوان proof progress |

## محدودیت زمانی

- snapshot رسمی state و literature cutoff مربوط به `2026-08-13` است.
- این projection در `2026-08-19` bytes را دوباره hash کرده، اما verdict ریاضی تازه صادر نکرده است.
- هیچ فایل canonical در `state/readiness/literature_refresh` پس از `2026-08-18T00:00` تغییر نکرده بود.

