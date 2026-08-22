# خلاصهٔ اجرایی فارسی مقاله

## تصمیم انتشار

`ARTICLE_REDUCED_TO_SURVIVING_NOVEL_RESULTS`

نسخهٔ قابل‌دفاع، مقاله‌ای دربارهٔ **قدرت و محدودیت یک خانوادهٔ مشخص از شروط
لازم برای چرخه‌های فرضی کولاتز** است؛ مقاله‌ای دربارهٔ اثبات حدس کولاتز نیست.

## نتیجه‌های اصلی

1. برای minimum پیشنهادی `m` و عمق `L`، مجموعهٔ `C_{m,L}` از اعداد فردی که
   `L` گام بالای `m` می‌مانند تعریف می‌شود. مرتب‌کردن این مجموعه یک envelope
   معتبر برای هر segment واقعی با sourceهای متمایز می‌دهد.
2. برای هر دورهٔ جداگانهٔ ثابت `p`، کمینهٔ هر cycle فرضی در مجموعهٔ متناهی
   `K_p` قرار می‌گیرد. این یک نتیجهٔ fixed-period است، نه elimination همهٔ `p`.
3. در `(p,m)=(5,27)`، محاسبهٔ دقیق نشان می‌دهد Route E candidate را حذف
   می‌کند درحالی‌که envelope ساده‌تر Route D نگه می‌دارد.
4. هر عمق ثابت survival، برای طول‌های کافی بزرگ candidateهایی دارد که شرط لازم
   مستقل‌فاکتوری را عبور می‌دهند.
5. در نسخهٔ تطبیقی، اگر `2^(L+1)<=ln(p+1)/(4ln2)` باشد، یک candidate صریح
   `m=2^(L+1)-1` همهٔ تست‌های independently sorted تا عمق `L` را عبور می‌دهد.
   برای دوری از همین obstruction، در همین subclass عمق
   `L>=log_2 log p-O(1)` لازم است؛ کافی نیست.

## چیزی که ثابت نشده است

- candidate صریح یک cycle یا counterexample نیست.
- هیچ چرخه‌ای برای همهٔ دوره‌های نامحدود حذف نشده است.
- هیچ orbit نادوره‌ای ثابت‌شده‌ای کنترل نشده است.
- هیچ نتیجه‌ای دربارهٔ روش‌های دارای exact closure، joint compatibility، state
  نامحدود یا عمق synchronized مانند `L=p` از no-go مقاله حاصل نمی‌شود.
- novelty قطعی نیست؛ فقط `APPARENTLY_NOVEL` با بازبینی انسانی اجباری است.

## وضعیت قفل‌شده

`R-RAW-COLLATZ-v1`، `F1-RAW-FIRST-DESCENT-v1`،
`E3P-ALL-UNBOUNDED-PERIODS-v1` و
`E3A-FIXED-POSITIVE-APERIODIC-ESCAPE-v1` همگی `OPEN`؛
`proof_candidate=none` و
`root_claim_changed=false`.

وضعیت بستهٔ مقاله: `READY_FOR_HUMAN_REVIEW` و **ارسال‌نشده**.
