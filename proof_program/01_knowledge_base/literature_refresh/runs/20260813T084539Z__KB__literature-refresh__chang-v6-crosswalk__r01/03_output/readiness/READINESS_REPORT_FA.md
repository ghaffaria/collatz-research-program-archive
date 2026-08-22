# گزارش آمادگی پس از بازبینی ادبیات

## نتیجهٔ ریشه

`R` باز است، `proof_candidate=none` و `root_release_gate=FAIL`.
هیچ ادعای Chang، Lean، Barina یا Collatz Challenge این وضعیت را تغییر نمی‌دهد.

## قوی‌ترین نتایج باقی‌مانده

- قانون‌های متناهی cylinder و Mersenne Bypass در دامنهٔ دقیق خود.
- no-go حسابی محدود Collatz Lab با build میان‌نسخه‌ای Lean؛ نه theorem همگانی.
- نتیجهٔ peer-reviewed متناهی Barina برای `n<2^71`؛ full replay محلی موجود نیست.
- سه ممیزی مستقل که چند ادعای مرکزی Chang را refuted/incomplete و چند نتیجهٔ محلی را
  valid-local-result طبقه‌بندی کرده‌اند.

## DAG و routeها

Route F به `F0 AND F1 AND F2` و Route E به `E0 AND E1 AND E2` نیاز دارد.
چرخه و واگرایی غیردوره‌ای مستقل‌اند. WMH literal، CIC=>Collatz و Fiber B.13 refuted
هستند. spectral/cylinder، Cantor و p-adic routeها در پل ثابت‌عدد-مثبت strategy-blocked
می‌شوند. r08 و r23 retired هستند؛ r23v2 بسته نشده است.

## decisive open cut

`OBL-MODEL-TO-FIXED-POSITIVE-POINTWISE-LIFT`:
پوشش، transition soundness و terminal semantics باید برای یک شروع مثبت ثابت و با همان
کمیت‌گذار همگانی ثابت شوند. هیچ نتیجهٔ finite، density-one، Haar-a.e.، ensemble یا
varying-start inverse limit این cut را بدون theorem پل نمی‌بندد.

در شاخهٔ E، دو گره مستقل بعدی نیز بازند:
`OBL-PERIODIC-UNIFORM-CYCLE-EXCLUSION` و
`OBL-APERIODIC-POSITIVE-IMAGE-EXCLUSION`.

## محورهای مستقل آمادگی

| محور | وضعیت |
|---|---|
| قدرت theorem ریشه | باز؛ هیچ proof candidate |
| audit منطقی منبع تازه | سه ممیزی sealed؛ چند P0/P1 منبع رد/قرنطینه شد |
| assurance ماشینی | Lean محدود machine-checked میان‌نسخه‌ای؛ Barina full replay unavailable |
| reproducibility intake | بستهٔ محلی replayable؛ ادعای ۱۰۱۴ script و full 2^71 replay نشده |
| publication | Chang preprint؛ Barina peer-reviewed finite |
| پذیرش جامعه | ارزیابی نشده؛ self-certified نیست |

درصد پیشرفت ارائه نمی‌شود؛ یک bridge همگانی باز برای باز ماندن ریشه کافی است.

## گیت release و resume

release gate ریاضی FAIL است. Resume حلقه نیز فقط با نامزد nonduplicate و theorem
advantage دقیق، prompt/hash و همهٔ preflightهای Hermes مجاز است. tournament این refresh
هیچ نامزد dispatch-ready را قبول نکرد؛ بنابراین کمترین اقدام لازم، ارائه یا کشف یک
mechanism دقیق است که cut بالا را واقعاً کوچک‌تر کند و از آزمون مرسن/دامنه/کمیت‌گذار
عبور کند.
