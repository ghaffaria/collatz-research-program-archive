# P3 gate synthesis candidate v1

## 1. حکم answer-first

```text
KILL-CANDIDATES
promotion_count = 0
P4_freeze = NOT_AUTHORIZED
E3P = OPEN
E3A = OPEN
raw_root = OPEN
```

هیچ‌یک از سه candidate همهٔ گیت‌ها را هم‌زمان عبور نکرد. این حکم از رأی عامل‌ها به‌دست نیامده است؛ برای هر candidate یک شکست مستقل و مشخص وجود دارد.

## 2. جدول مقایسه

| Candidate | Coverage | دادهٔ joint واقعی | strict advantage نسبت به Route E | دادهٔ exact-cycle حذف‌شده | all-`p` mechanism | target-equivalence / gate verdict |
|---|---|---|---|---|---|---|
| A — `CA-OJS-BCR-v1` | مستقیم از minimum rotation چرخه | یک orbit segment مرتب، transition/valuation دقیق، distinctness، minimum، `L=p` | `(17,31)` Route E را پاس می‌کند ولی bottom-cell re-entry را رد می‌کند | return، `d>0`، `d|B`، primitive return | `A-EMPTY` | non-target-equivalent ولی **refuted** با `(27,41)`, endpoint `31`; `KILL` |
| B — `CAND-B-VC3-v1` | مستقیم از چرخه و exact closure | orbit واقعی، word و partial sum دقیق، minimum/distinctness، `L=p`، `d>0`، return mod `3` | `(17,27)` Route E را پاس می‌کند ولی `A_17=23<alpha_17=27` | endpoint equality، `dm=B`، `d|B` | first-supercritical-crossing/residue | predicate دقیقاً target نیست، اما bridge ناکامل است و emptiness را نتیجه نمی‌دهد؛ `KILL` |
| C — `C-RR-TWO-BLOCK-POSITIVE-DEFECT-v1` | با دو بار فهرست‌کردن یک چرخه | یک segment واقعی `2p`-گامی، word/partial sums، minimum/distinctness، primitive word، `d>0` | همان `(17,27)` را رد می‌کند؛ `R_C subset K_p` | defect صفر، return، divisibility، block repetition | two-block delayed descent | bridge دقیقاً نقیض تعریف witness است و mechanism مستقل نیست؛ `KILL` |

## 3. گزارش target-equivalence

### A

Coverage ساده و درست است و predicate واقعاً از full cycle ضعیف‌تر است. همچنین noncycle witness صریح دارد، پس target-equivalent نیست. اما همان witness theorem حذف را می‌شکند:

```text
27 -> 41 -> 31 -> 47 -> 71,
p=2,
27 <= 31 < 41.
```

تمام survivalهای لازم تا عمق دو بالای `27` می‌مانند، ولی `31!=27`. بنابراین `A-EMPTY` refuted است. پس A فقط یک فیلتر joint برای fixed `p` باقی می‌ماند و all-`p` route ندارد.

### B

B exact return و full divisibility را حذف می‌کند، پس در سطح تعریف بازنویسی کامل cycle نیست. بااین‌حال شرط closure مد `3` از آخرین transition به

```text
z_p = (-1)^b_(p-1) (mod 3)
```

تقلیل می‌یابد؛ یعنی نسبت به `m` فقط parity آخرین valuation را نگه می‌دارد و coupling جهانی partial sumها را در خود ندارد.

bridge پیشنهادی `OBL-B-CROSSING-RESIDUE` نیز `tau`، `p` و بازهٔ descent/repeat را دقیق قفل نمی‌کند. مهم‌تر، `VC3` اجازه می‌دهد `z_p` با یکی از `z_i`, `1<=i<p`, برابر شود؛ منابع `z_0,...,z_(p-1)` متمایزند ولی endpoint جداگانه منع نشده است. پس alternative «early repeat» می‌تواند با یک witness سازگار باشد. حذف چنین tail cycleای دوباره E3P را وارد premise می‌کند. در نتیجه bridge فعلی نه freeze-ready است و نه emptiness B را نتیجه می‌دهد.

### C

برای C بگذار:

```text
H(p,m) = first-block exact hypotheses + minimum/distinctness/primitive + 2^A>3^p,
D(p,m) = y_j>=m for every p<j<=2p.
```

آنگاه تعریف frozen دقیقاً

```text
R_C(p,m) iff H(p,m) AND D(p,m)
```

است. «two-block delayed-descent lemma» می‌گوید

```text
H(p,m) => NOT D(p,m).
```

پس پس از universal quantification دقیقاً همان `NOT R_C` یا `THM-C-RR-v1` است. این یک bridge مستقل به emptiness نیست؛ خود emptiness با نام first descent بازنویسی شده است. افزون بر این، حکم خواسته‌شده یک bound جهان‌شمول first descent تا زمان `2p` روی شروع‌ها و periodهای نامحدود است و هیچ invariant/order/induction تازه‌ای برای آن عرضه نشده است.

## 4. قوی‌ترین نتایج باقی‌مانده

1. هر سه family coverage forward و دست‌کم سه دادهٔ joint واقعی دارند؛ از subclass مستقل-factorwise حذف‌شده بیرون‌اند.
2. strictnessهای متناهی A در `(17,31)` و B/C در `(17,27)` با arithmetic دقیق replay شده‌اند.
3. A یک counterexample دقیق برای emptiness خودش دارد؛ این فقط route A را می‌کشد، نه E3P را.
4. برای B، تقلیل return mod `3` به شرط محلیِ parity آخرین valuation یک `valid-local-result` محدود است.
5. برای C، affine defect identity و inclusion `R_C subset K_p` معتبرند؛ universal emptiness همچنان `incomplete` است.
6. scan منفی B/C فقط finite falsification/regression است و هیچ وزن جهان‌شمول ندارد.

## 5. اثر دقیق بر E3P

هیچ cycle واقعی حذف نشده و هیچ all-period quantifier بسته نشده است. تنها اثر روی ledger این است:

```text
JOINT-CYCLE-PREDICATE-AND-COVERAGE-v1 remains UNSCOPED/OPEN,
A frozen candidate is refuted,
B and C frozen candidates are incomplete and not promotion-ready.
```

بنابراین `E3P-ALL-UNBOUNDED-PERIODS-v1` همان `OPEN / precise-conjecture` باقی می‌ماند. E3A جدا و دست‌نخورده است؛ root نیز `OPEN` است.

## 6. earliest open bridge

در این branch هیچ predicate منتخب وجود ندارد. earliest bridge دیگر «اثبات emptiness یکی از A/B/C» نیست، بلکه پیش‌شرط طراحی زیر است:

```text
یک candidate تازه باید پیش از promotion یک lemma دقیق عرضه کند که
(الف) واقعاً emptiness predicate را نتیجه دهد،
(ب) خودش معادل نقیض predicate یا first descent بازنویسی‌شده نباشد،
(ج) بخشی مادی از دادهٔ orbit/core را از hypotheses حذف کند،
(د) یک invariant، order، congruence family یا reduction all-p مستقل داشته باشد.
```

اما طبق stop rule این مأموریت candidate تازه‌ای تولید نمی‌کند و branch بعدی به E3A handoff می‌شود.

## 7. P4 decision

چون promotion count صفر است:

```text
هیچ freeze-ready P4 packet ساخته نمی‌شود.
هیچ obligation مبهمی به P4 منتقل نمی‌شود.
```

## 8. handoff به E3A

node بعدی فقط برای یک P1 discovery/scoping تازه است:

```text
E3A-FIXED-POSITIVE-APERIODIC-ESCAPE-v1
```

هدف آن باید طراحی **حداکثر یک statement غیرtautological** دربارهٔ یک start مثبت ثابت با orbit injective و بدون descent باشد. candidate باید یک pointwise mechanism مشخص ارائه کند که violation یک شرط ضروری synchronized را نتیجه دهد، بدون اینکه خودِ «چنین orbitی وجود ندارد» را در تعریف یا lemma تکرار کند. Mersenne prefixes، all-lift failure، تغییر start با depth، fixed-depth obstruction، density/average drift و terminal semantics باید از ابتدا در stress suite باشند. این handoff dispatch authority یا P4 authority نیست.

## 9. محدودیت استقلال

سه designer و سه reviewer به‌صورت operationally sealed اجرا شدند و reviewerها خروجی همتای خود را ندیدند. همهٔ آن‌ها مدل/آموزش پایهٔ هم‌بسته دارند؛ توافقشان peer review انسانی یا proof نیست. حکم بالا بر exact counterexample و implication-gapهای مشخص تکیه دارد، نه consensus.
