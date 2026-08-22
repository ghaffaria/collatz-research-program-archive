# تصمیم نهایی چرخهٔ JOINT-CYCLE-PREDICATE-AND-COVERAGE-v1

## حکم

```text
KILL-CANDIDATES
promotion_count=0
P4_authorized=false
```

سه candidate frozen در P1/P3 همگی از گیت افتادند:

- A: emptiness با witness دقیق `(27,41)` و endpoint `31` refuted شد.
- B: predicate joint و relaxed است، ولی bridge crossing/residue کامل و کافی نیست، endpoint repeat را حذف نمی‌کند و mechanism all-`p` مستقل عرضه نمی‌کند.
- C: delayed-descent lemma از نظر منطقی همان emptiness predicate است و mechanism جداگانه‌ای ایجاد نمی‌کند.

قوی‌ترین نتیجه فقط یک `valid-local-result` برای تصمیم همین tournament است. هیچ چرخهٔ واقعی حذف نشده و nodeهای زیر تغییر نکرده‌اند:

```text
JOINT-CYCLE-PREDICATE-AND-COVERAGE-v1 = UNSCOPED/OPEN
E3P-ALL-UNBOUNDED-PERIODS-v1 = OPEN
E3A-FIXED-POSITIVE-APERIODIC-ESCAPE-v1 = OPEN
R-RAW-COLLATZ-v1 = OPEN; proof_candidate=none
```

گزارش تفصیلی، target-equivalence matrix، ممیزی مستقل و dossier در P3 manifest هش‌بسته‌اند. هیچ P4 ساخته نشده است.

## handoff

next node فقط `E3A-FIXED-POSITIVE-APERIODIC-ESCAPE-v1` و next phase فقط P1 discovery/scoping تازه است. هدف باید حداکثر یک lemma pointwise غیرtautological برای یک start مثبت ثابت و orbit injective/no-descent باشد. اگر lemma فقط nonexistence/descent/repeat/violation را بدون mechanism تازه تکرار کند، خروجی باید صفر survivor باشد.

این handoff dispatch authority نیست و state/registry عملیاتی را تغییر نمی‌دهد.
