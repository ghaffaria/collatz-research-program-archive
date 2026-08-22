# تصمیم ۰۰۳۵ — نقشهٔ راه W2 برای کامپایلر خلاف‌نمونه و رتبهٔ renewal

تاریخ: `2026-08-17`

## حکم

کارگاه پهن W1 با وضعیت `PORTFOLIO_SCOPE_COMPLETE_NOT_SATURATED` پایان یافته است، اما پایان آن پایان علمی جست‌وجو نیست. توقف‌های دورهای ۸ تا ۲۴ عمدتاً عملیاتی/قراردادی بودند و ۷۶ گزارش تخصصی خام به متای نهایی و ممیزی مستقل نرسیدند. W2 یک successor باریک و evidence-driven است؛ هیچ artifact منجمد W1 را بازنویسی نمی‌کند و state اصلی proof loop را تغییر نمی‌دهد.

## هدف قفل‌شده

هدف ریشه همچنان باز است:

`R: forall n in Z_{>0}, exists k >= 0: C_RAW^k(n)=1`.

هدف عملیاتی W2 بستن R نیست. گره فوری:

`F1: forall n>1, exists k>=1: C_RAW^k(n)<n`.

اگر reduction پیمانه‌ای استفاده شود، `F1-X` باید تمام liftهای `7,11,15 mod 16` را پوشش دهد. decisive bridge همان `OBL-MODEL-TO-FIXED-POSITIVE-POINTWISE-LIFT` است.

## دو مسیر رقیب

### Route A — کامپایلر خلاف‌نمونه

یک خلاف‌نمونهٔ مثبت فرضی باید به یک شیء دقیق شامل valuation word، affine cocycle، شرط realizability برای همان شروع ثابت و قیود عدم‌نزول تبدیل شود. مزیت لازم: تبدیل شاخهٔ نامتناوب به یک تضاد ساختاری یا گواه متناهی چرخه. ضدقیاس: نام‌گذاری یک Frey-like object یا استفاده از Cobham بدون compiler کل و future-free مزیت محسوب نمی‌شود.

### Route B — رتبهٔ renewal با حافظهٔ نامحدود

رتبه فقط در cutهای renewal محاسبه‌پذیر از گذشته کاهش می‌یابد؛ bounded-state، bounded-window و future oracle ممنوع‌اند. دو قضیه باید جدا باشند: صحت/تمامیت ابزار و اتصال آن به نزول زیر شروع اصلی.

## DAG اجرایی

```text
S01A..D four independent 19-report Mind salvages, one per frozen knowledge lens
 -> S02 independent audit of the four salvaged claim-family ledgers and cited raw bytes
 -> S03 obstruction-first two-route tournament
 -> S04 Route A candidate development
 -> S05 Route B candidate development
 -> S06 interdisciplinary comparison/bridge-or-bypass
 -> S07 independent semantic audit and selection
 -> deterministic W2 record + handoff
```

در هر مرحله فقط یک scientific task فعال است. هر مرحله artifact قبلی را hash-pin می‌کند. خطای schema به‌تنهایی حکم علمی نیست؛ bytes خام حفظ می‌شود و retry نسخه‌دار است.

## gateهای پذیرش route

هر route پیش از ادامه باید هم‌زمان داشته باشد:

1. statement و نقیض دقیق؛
2. falsifier کم‌هزینه و bound آن؛
3. theorem advantage که obligation را واقعاً آسان‌تر کند؛
4. map/quantifier/terminal semantics دقیق؛
5. آزمون `2^N-1` و همهٔ liftهای لازم؛
6. تمایز `N` ثابت از `Z2`/ensemble؛
7. جداسازی periodic و aperiodic؛
8. عدم وابستگی به آینده یا زمان پایان ناشناخته؛
9. duplicate test نسبت به W1؛
10. ممیزی مستقل.

اگر bridge همان F1/E2 را با واژگان تازه تکرار کند، route متوقف می‌شود. توافق عامل‌ها، محاسبهٔ محدود و compile موفق هیچ verdict اثباتی نمی‌سازند.

## ظرفیت و تداوم

- آستانهٔ توقف provider: `75%`؛ زیر آن حداکثر یک task تازه ساخته می‌شود.
- در آستانه یا نبود snapshot معتبر: `WAIT_CAPACITY_AUTO_RESUME` و بدون حکم علمی.
- حداکثر دو attempt برای هر stage؛ failure خام قرنطینه می‌شود.
- هدف، ده نتیجهٔ canonical مرحله‌ای است (چهار نجات مستقل + شش مرحلهٔ مقایسه/تعمیق/ممیزی)؛ با حداکثر یک replacement نسخه‌دار برای هر مرحله، سقف سخت materialization برابر ۲۰ scientific session و همواره حداکثر یک task ready/running است.
- پس از reset ظرفیت، cron موجود بدون فرمان تازه ادامه می‌دهد.

## خروجی مجاز

W2 می‌تواند obstruction، valid-local-result، candidate route یا `NO_ROUTE_SURVIVED` تولید کند. هیچ‌یک proof candidate، W2-to-proof-loop admission یا تغییر root نیست. ثابت‌ها:

```text
proof_loop_admitted=false
root_claim_changed=false
proof_candidate=none
```
