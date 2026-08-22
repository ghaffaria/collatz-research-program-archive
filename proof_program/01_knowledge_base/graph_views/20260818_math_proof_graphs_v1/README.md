# مجموعهٔ گراف‌های ریاضی و اثباتی کولاتز — نسخهٔ ۱

تاریخ projection: `2026-08-18`

این پوشه یک **نمای مشتق‌شده و read-only از شواهد canonical** است. هیچ گرافی در اینجا proof، proof candidate، gate، registry یا source of truth نیست و هیچ گرهٔ باز را نمی‌بندد. snapshot اصلی پروژه در زمان منبع، `R=open`، `proof_candidate=none` و `root_release_gate=FAIL` است.

## روش خواندن

- وضعیت‌های `OPEN` و `UNKNOWN` به‌ترتیب تعهد باز و فقدان شاهد کافی‌اند.
- `LOCAL` نتیجه‌ای معتبر فقط در scope محدود خودش است.
- `CONDITIONAL` فقط implication مشروط است.
- `REFUTED` یعنی همان صورت‌بندی ثبت‌شده رد شده است، نه هر صورت‌بندی آینده.
- `HYP` ایده یا route candidate است و هیچ اعتبار اثباتی ندارد.
- برچسب هر یال رابطهٔ دقیق آن را نشان می‌دهد؛ `related_to` عمداً استفاده نشده است.
- شناسه‌های `E01` تا `E12` به [EVIDENCE_INDEX.md](EVIDENCE_INDEX.md) ارجاع دارند.
- هویت دقیق منابع در [SOURCE_PROVENANCE.json](SOURCE_PROVENANCE.json) ثبت شده است.

## فهرست گراف‌ها

| # | گراف | پرسش محوری |
|---|---|---|
| 01 | [تعهدات اثباتی و open cut](graphs/01_proof_obligation_open_cut.md) | اکنون دقیقاً چه چیزهایی باید بسته شوند؟ |
| 02 | [برش‌های تعیین‌کننده](graphs/02_decisive_cut_sets.md) | کدام بسته‌های تعهد می‌توانند یک route را ببندند؟ |
| 03 | [پل‌های مفقود](graphs/03_missing_bridges.md) | کجا نتیجهٔ مدل/میانگین به ادعای نقطه‌ای نمی‌رسد؟ |
| 04 | [دامنه و کمیت‌گذارها](graphs/04_domains_and_quantifiers.md) | کدام تغییر دامنه استنتاج را می‌شکند؟ |
| 05 | [تبدیل نمایش‌ها](graphs/05_representation_translations.md) | نمایش‌ها چگونه به هم ترجمه می‌شوند؟ |
| 06 | [اطلاعات ازدست‌رفته](graphs/06_information_loss.md) | هر abstraction چه چیزی را فراموش می‌کند؟ |
| 07 | [حمله به ادعا](graphs/07_claim_attack_graph.md) | ارزان‌ترین falsifier برای هر خانوادهٔ ادعا چیست؟ |
| 08 | [انتشار ضد‌مثال](graphs/08_counterexample_propagation.md) | ابطال یک ادعا کدام نتایج پایین‌دستی را تضعیف می‌کند؟ |
| 09 | [periodic در برابر aperiodic](graphs/09_periodic_vs_aperiodic.md) | چرا حذف چرخه به‌تنهایی کافی نیست؟ |
| 10 | [نتیجه–مانع–تعهد بعدی](graphs/10_result_obstruction_next.md) | هر نتیجهٔ فعلی چه مانع بعدی را آشکار کرده است؟ |
| 11 | [فرض‌های حداقلی](graphs/11_minimal_assumptions.md) | هر implication به چه فرض‌های صریحی نیاز دارد؟ |
| 12 | [مسیرهای جایگزین اثبات](graphs/12_alternative_routes.md) | routeهای F/E/D و ایده‌های W2 چه جایگاهی دارند؟ |
| 13 | [نسب‌شناسی ایده‌ها](graphs/13_idea_genealogy.md) | کدام route refuted، duplicate یا superseded شده است؟ |
| 14 | [مرز UNKNOWNها](graphs/14_unknown_frontier.md) | مرز دقیق نادانسته‌های فعلی کجاست؟ |
| 15 | [آزمایش تا قضیه](graphs/15_experiment_to_theorem.md) | یک مشاهده چگونه مجاز است به evidence اثباتی ارتقا یابد؟ |

## پیشنهاد استفاده

برای انتخاب کار ریاضی بعدی، ابتدا گراف‌های `01`، `03`، `07` و `14` را کنار هم بخوانید. برای جلوگیری از خطای scope، گراف‌های `04` تا `06` را gate اجباری هر route candidate قرار دهید. گراف‌های `12` و `13` برای جلوگیری از بازتولید routeهای شکست‌خورده‌اند.

## قاعدهٔ به‌روزرسانی

این projection فقط با snapshot نسخه‌دار تازه به‌روزرسانی شود. نسخهٔ جدید باید:

1. path، SHA-256، تاریخ و scope منابع تازه را ثبت کند؛
2. نسخهٔ قبلی را بازنویسی نکند؛
3. تغییر status هر گره را به auditor/readiness evidence متصل کند؛
4. هر رابطهٔ استنباطی تازه را `HYP` یا `UNKNOWN` نگه دارد تا audit مستقل داشته باشد.

هش خروجی‌های همین projection در `OUTPUT_MANIFEST.sha256` ثبت می‌شود؛ خود manifest طبق معمول از ledger خود مستثناست.

