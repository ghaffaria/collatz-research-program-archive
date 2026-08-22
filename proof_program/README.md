# برنامهٔ سازمان‌یافتهٔ جست‌وجوی اثبات کولاتز

این پوشه ریشهٔ canonical همهٔ **خروجی‌های جدید** پژوهش از این تاریخ به بعد است:

`[LOCAL_PROJECT_ROOT]/proof_program`

گزارش‌های `01` تا `06`، ارزیابی‌های skillها، محیط مجازی، پروژهٔ Lean و artifactهای قبلی در پوشهٔ والد باقی می‌مانند. آن‌ها جابه‌جا یا تکثیر نمی‌شوند؛ هویت و scope آن‌ها در [SOURCE_REGISTRY.md](01_knowledge_base/SOURCE_REGISTRY.md) ثبت می‌شود.

## وضعیت فعلی

- حدس کولاتز و ریشهٔ DAG یعنی `R` باز است.
- در مسیر first-descent، گرهٔ `F1` باز و برش باقی‌ماندهٔ پیمانهٔ ۱۶، `F1-X` روی تمام liftهای `{7,11,15}` است.
- در مسیر failure-mode، هر دو `E1` و `E2` بازند.
- هیچ مسیر مستقیم کامل `D` وجود ندارد.
- `L13/16` یک نتیجهٔ محلی `certificate-verified` است؛ proof حدس نیست.
- `compile-proof-obligation` زیرساخت مفید ولی production-proven نیست؛ sealed retest آن در accounting بازتولیدپذیری شکست خورده است.

## نقطهٔ شروع

1. [PROJECT_TREE.md](00_governance/PROJECT_TREE.md)
2. [ARTIFACT_ROUTING.md](00_governance/ARTIFACT_ROUTING.md)
3. [RUN_PROTOCOL.md](00_governance/RUN_PROTOCOL.md)
4. [ROADMAP.md](00_governance/ROADMAP.md)
5. [CURRENT_STATE.md](00_governance/state/CURRENT_STATE.md)
6. [فهرست promptهای authoritative](00_governance/prompts/README.md)
7. [master prompt مخصوص Phase 0](00_governance/prompts/NEW_CHAT_MASTER_PROMPT_FA.md)
8. [qualification مستقل P0 برای ظرفیت input/output worker آیندهٔ P1](00_governance/prompts/P0_P1_WORKER_OUTPUT_CONTEXT_CAPACITY_QUALIFICATION_R01_PROMPT_FA.md) — هیچ مجوز launch P1 ندارد.
9. [قرارداد blocked مسیر P1-r02](00_governance/prompts/P1_F1X_VALUATION_CHECKPOINT_TOTALITY_TRIAGE_R02_LAUNCH_PROMPT_FA.md) — وضعیت جاری آن را پیش از اجرا بخوان.

## قاعدهٔ اصلی نگه‌داری

هر run یک شناسهٔ یکتا، input منجمد، contract، خروجی، آزمون، environment، log، manifest و handoff دارد. فایل canonical هر run در همان پوشهٔ run باقی می‌ماند. پوشه‌های branch، readiness، obstruction و release فقط artifactهای ارتقایافته یا ارجاع `path + SHA-256` را نگه می‌دارند؛ نسخه‌های frozen درجا اصلاح نمی‌شوند.

`98_scratch/not_evidence/` فقط برای کار موقت است و هیچ فایل آن بدون انتقال به یک run کامل و hash‌شده evidence محسوب نمی‌شود.
