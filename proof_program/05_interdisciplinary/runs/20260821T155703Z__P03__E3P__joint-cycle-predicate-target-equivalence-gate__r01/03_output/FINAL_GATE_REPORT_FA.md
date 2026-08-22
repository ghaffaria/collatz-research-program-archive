# گزارش نهایی گیت P1/P3 برای JOINT-CYCLE-PREDICATE-AND-COVERAGE-v1

## حکم

```text
KILL-CANDIDATES
promotion_count = 0
P4_freeze = NOT_AUTHORIZED
E3P = OPEN
E3A = OPEN
raw Collatz root = OPEN
```

ممیزی مستقل، این تصمیم را در scope سه candidate منجمد A/B/C یک `valid-local-result` طبقه‌بندی کرد. هیچ کلاس کلی از joint predicateها رد نشده و هیچ چرخهٔ واقعی حذف نشده است.

## جدول مقایسهٔ نهایی

| Candidate | Coverage و اطلاعات joint | strict advantage | دادهٔ حذف‌شده | شکست گیت | verdict |
|---|---|---|---|---|---|
| A — `CA-OJS-BCR-v1` | orbit مرتب واحد؛ transition/valuation دقیق؛ distinctness؛ minimum؛ `L=p` | `(17,31)` Route E را پاس و A را رد می‌کند | return، `d>0`، divisibility، primitive return | `A-EMPTY` با `(27,41)` و endpoint `31` دقیقاً refuted است | `refuted / KILL` |
| B — `CAND-B-VC3-v1` | orbit واقعی؛ word و partial sum؛ minimum/distinctness؛ `L=p`؛ `d>0`؛ endpoint mod `3` | `(17,27)` Route E را پاس ولی `A_17=23<alpha_17=27` | equality بازگشت، `dm=B`، `d|B` | bridge crossing/residue کامل کمیت‌گذاری نشده، endpoint repeat را حذف نمی‌کند و mechanism کوچک‌تری نشان نمی‌دهد | `incomplete / KILL` |
| C — `C-RR-TWO-BLOCK-POSITIVE-DEFECT-v1` | segment واقعی `2p`-گامی؛ word/partial sums؛ minimum/distinctness؛ primitive؛ `d>0` | `R_C subset K_p` و رد همان `(17,27)` | defect صفر، return، divisibility، block repetition | delayed-descent lemma از نظر منطقی دقیقاً نقیض witness predicate است، نه bridge مستقل | `incomplete / KILL` |

## target-equivalence report

### Candidate A

چرخه با unique-minimum rotation مستقیماً به witness نگاشت می‌شود. A نسبت به full cycle واقعاً relaxed و از Route E قوی‌تر است، اما theorem حذفش غلط است:

```text
27 -> 41 -> 31 -> 47 -> 71
```

برای `p=2`، tuple `(27,41)` تمام transition، minimum، bottom-cell و depth-two survivalها را برآورده می‌کند، ولی `31!=27`. بنابراین non-target-equivalence به‌طور صریح ثابت می‌شود، اما emptiness از بین می‌رود. خروجی باقی‌مانده فقط یک فیلتر joint محلی است.

### Candidate B

B از نظر تعریف exact cycle نیست، چون equality و full divisibility را حذف می‌کند. ولی closure fragment آن بسیار محلی است. از آخرین transition:

```text
z_p ≡ (-1)^b_(p-1) (mod 3).
```

پس شرط `z_p≡m (mod 3)` دقیقاً به جدول زیر کاهش می‌یابد:

```text
m≡0 mod3 : ناممکن؛
m≡1 mod3 : b_(p-1) زوج؛
m≡2 mod3 : b_(p-1) فرد.
```

partial sumهای پیشین در این residue test حضور ندارند. bridge پیشنهادی نیز بازه و quantifierهای `tau,p,m,b` را قفل نمی‌کند. اگر repeat شامل endpoint باشد، `VC3` اجازهٔ `z_p=z_i` برای `1<=i<p` را می‌دهد؛ حذف این tail cycle خودِ periodic target را دوباره وارد می‌کند. اگر repeat فقط پیش از endpoint باشد، distinctness منابع قبلاً آن را حذف کرده و remainder همان emptiness پشتیبانی‌نشده است.

### Candidate C

اگر `H` تمام شروط first block و `D` عدم descent در second block باشد، آنگاه:

```text
R_C(p,m) iff exists exact segment: H AND D.
```

و lemma پیشنهادی می‌گوید:

```text
for every exact segment: H => NOT D.
```

این دو نقیض منطقی یکدیگرند. بنابراین نام «two-block delayed descent» mechanism جدیدی نمی‌سازد؛ همان emptiness را به‌صورت یک bound جهان‌شمول first descent تا `2p` بیان می‌کند.

## قوی‌ترین نتایج باقی‌مانده

- coverage forward هر سه predicate برای چرخه‌های واقعی معتبر است؛ مورد `p=1` برای A/C خالی است چون تنها fixed point فرد مثبت `m=1,a=2` و terminal است.
- هر سه بیش از سه دادهٔ joint واقعی نگه می‌دارند و خارج از subclass shallow independent-factorwise هستند.
- strictnessهای `(17,31)` و `(17,27)` با arithmetic دقیق replay شدند.
- A-emptiness دقیقاً refuted است.
- reduction مد `3` در B، affine defect identity و `R_C subset K_p` در C نتایج محلی معتبرند.
- scanهای منفی محدود B/C هیچ نتیجهٔ جهان‌شمولی نمی‌دهند.

## اثر دقیق بر E3P و earliest open bridge

`JOINT-CYCLE-PREDICATE-AND-COVERAGE-v1` همچنان `UNSCOPED/OPEN` است. هیچ‌یک از A/B/C به DAG زنده منتقل نمی‌شود. در نتیجه `E3P-ALL-UNBOUNDED-PERIODS-v1` هیچ تغییر truth-state یا maturity ندارد.

earliest bridge برای هر طراحی آینده این است: یک lemma جداگانه، دقیق و all-`p` باید emptiness predicate را نتیجه دهد، بخشی مادی از دادهٔ orbit/core را در hypotheses نخواهد، و خودش صرفاً `not witness` یا first descent بازنویسی‌شده نباشد. این مأموریت طبق stop rule candidate تازه‌ای تولید نمی‌کند.

## P4 و handoff

چون survivor وجود ندارد، هیچ P4 یا freeze-ready P4 packet ساخته نشده است. handoff بعدی فقط discovery/scoping برای `E3A-FIXED-POSITIVE-APERIODIC-ESCAPE-v1` است و dispatch authority نیست. E3A باید یک mechanism pointwise غیرtautological برای یک start مثبت ثابت و orbit injective/no-descent بجوید؛ اگر candidate فقط می‌گوید همان orbit بالاخره descent/repeat/violation دارد، باید صفر survivor برگرداند.

## evidence و استقلال

سه designer و سه reviewer sealed بودند؛ یک auditor تازه نیز synthesis hash-fixed را بازپخش کرد. این جداسازی operational است و خطاهای مدل مشترک ممکن است هم‌بسته باشند. حکم از counterexample و implication-gapهای دقیق حاصل شده است، نه توافق عامل‌ها. verdict ممیزی synthesis: `valid-local-result`; SHA گزارش audit در manifest نهایی ثبت می‌شود.
