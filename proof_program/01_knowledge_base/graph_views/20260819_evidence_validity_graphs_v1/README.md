# مجموعهٔ گراف‌های شواهد و اعتبار کولاتز — نسخهٔ ۱

تاریخ projection: `2026-08-19`

این پوشه یک **نمای مشتق‌شده از evidenceهای canonical** است؛ نه registry، نه gate، نه proof artifact و نه source of truth. ساخت این گراف‌ها هیچ status ریاضی را تغییر نمی‌دهد. snapshot مرجع همچنان `R=open`، `proof_candidate=none` و `root_release_gate=FAIL` است.

## اصل محوری

«اعتبار» یک عدد واحد نیست. این مجموعه پنج محور مستقل را جدا نگه می‌دارد:

1. هویت و integrity بایت‌ها؛
2. reproducibility و replay؛
3. صحت statement یا computation در scope محدود؛
4. صحت implication ریاضی به تعهد بالادستی؛
5. publication/peer-review/community status.

Hash صحیح، build موفق، peer review یا audit مستقل هیچ‌کدام به‌تنهایی implication به `R` نیستند. واژگان دقیق در [VALIDITY_VOCABULARY.md](VALIDITY_VOCABULARY.md) آمده است.

## فهرست گراف‌ها

| # | گراف | پرسش محوری |
|---|---|---|
| 16 | [Claim–Evidence–Audit](graphs/16_claim_evidence_audit.md) | هر claim با چه شاهدی و چه verdict محدودی پشتیبانی یا رد شده است؟ |
| 17 | [Artifact Provenance](graphs/17_artifact_provenance.md) | یک منبع چگونه از retrieval و hash تا DAG/readiness ردیابی می‌شود؟ |
| 18 | [TCB و مرز اعتماد](graphs/18_tcb_trust_boundary.md) | صحت هر artifact به اعتماد به کدام اجزا وابسته است؟ |
| 19 | [Statement Alignment](graphs/19_statement_alignment.md) | ادعای انسانی، statement دقیق، artifact ماشینی و implication audited کجا از هم جدا می‌شوند؟ |
| 20 | [Literature-to-Obligation Crosswalk](graphs/20_literature_to_obligation.md) | هر منبع بیرونی کدام obligation داخلی را روشن، محدود یا مسدود می‌کند؟ |

## فایل‌های کنترل

- [EVIDENCE_INDEX.md](EVIDENCE_INDEX.md): شواهد `file:line`.
- [SOURCE_PROVENANCE.json](SOURCE_PROVENANCE.json): path مطلق، اندازه، SHA-256 و scope منابع.
- [graph_catalog.json](graph_catalog.json): کاتالوگ machine-readable و واژگان یال‌ها.
- `OUTPUT_MANIFEST.sha256`: هش همهٔ خروجی‌ها؛ خود manifest از ledger خودش مستثناست.

## ترتیب پیشنهادی خواندن

برای ارزیابی یک claim تازه: ابتدا `19` برای قفل statement، سپس `16` برای شاهد/verdict، بعد `18` برای TCB و در پایان `20` برای اثر واقعی بر proof DAG. گراف `17` برای بررسی provenance و stale/superseded بودن ورودی‌هاست.

## قاعدهٔ به‌روزرسانی

نسخهٔ بعدی فقط به‌صورت پوشهٔ تازه ساخته شود و باید:

1. bytes منبع، cutoff، path، size و SHA-256 را دوباره ثبت کند؛
2. تغییر هر verdict را به audit یا readiness تازه متصل کند؛
3. statusهای هویت، replay، mathematics و publication را در هم ادغام نکند؛
4. تعارض و `UNKNOWN` را حفظ کند؛
5. نسخهٔ حاضر را بازنویسی نکند.

