# گزارش ممیزی ادعاهای اولویت‌دار

حکم کلی: `incomplete`. مقالهٔ Chang کولاتز را اثبات نمی‌کند و چند ادعای مرکزی آن طبق statement دقیق refuted یا incomplete هستند. این حکم blanket rejection برای همهٔ ۶۳۰ مورد نیست؛ نتیجه‌های محلیِ محدود جداگانه حفظ شده‌اند.

## earliest decisive failures

1. Theorem C.52 تحت فرض ergodicity خودش نتیجه را وارونه می‌گیرد: هر cylinder با measure مثبت تقریباً حتماً بارها بازدید می‌شود.
2. Theorem 9.143 روی یک مدار deterministic از `Pr`، expectation و LLN بدون probability space/bridge مداری استفاده می‌کند؛ بنابراین 9.144 و density-1 chain بسته نیستند.
3. `CIC => Collatz` نادرست است: CIC فقط تضمین می‌کند یک valuation حداقل ۳ رخ دهد. در مدار ۲۷، `445 -> 167` contraction محلی است ولی `167 > 27`.
4. WMH با quantifier نوشته‌شده برای `n0=1` و هر مدار همگرا نادرست است؛ empirical measure نهایی `delta_1` است نه uniform.
5. Corollary 10.5 در `D=2` شش واژهٔ binary ادعا می‌کند، درحالی‌که فقط چهار واژه ممکن‌اند.
6. Fiber-57 B.13 مثال نقض دقیق دارد: `r=2,s=59,L=12,n0=52985` پیش از absorption به core برمی‌گردد.
7. شرط `R_r<1` با `-log2(R_r)<c0` معادل نیست.
8. dichotomy مربوط به `C_infinity` از finite cycle bound برای حذف همهٔ چرخه‌ها استفاده می‌کند و unbounded را با tending-to-infinity یکی می‌گیرد.

## ادعاهای محدودِ باقی‌مانده

- برای یک valuation word متناهیِ realizable، cylinder دوآدیک و finite product law معتبر است؛ fixed-orbit independence از آن نتیجه نمی‌شود.
- `2^N-1` arbitrarily long all-`v=1` increasing prefixes می‌سازد.
- endpoint permutation برای چهار high lift در دامنهٔ اصلاح‌شده یک نتیجهٔ local است.
- چند identity کوچک Fiber-57 صحیح‌اند، ولی absorption/anti-concentration همگانی نه.
- `D>2^F` در بازپخش مستقلِ متناهی تا `L=10000` پاس شد؛ theorem برای همهٔ L از این محاسبه نتیجه نمی‌شود.

## ادعاهای provenance

«Paradigm Exhaustion» با universe و coverage theorem تعریف نشده و `not-a-formal-claim` است. «external review» خودگزارش‌شده journal peer review یا audit مستقل قابل مشاهده نیست. ۱۰۱۴ script در bundle رسمی موجود نیست و claims وابسته به آنها `reproducibility unavailable` می‌مانند.

## اثر بر پروژه

هیچ external claim به‌عنوان `proved` یا `machine-checked universal` وارد state نشد. `R/F0/F1/F1-X` باز، `proof_candidate=none` و `root_release_gate=FAIL` باقی می‌مانند.

