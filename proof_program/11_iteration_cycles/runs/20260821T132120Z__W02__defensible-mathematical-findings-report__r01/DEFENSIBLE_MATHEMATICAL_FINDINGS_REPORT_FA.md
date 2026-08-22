# گزارش جامع یافته‌های ریاضی قابل‌دفاع برنامهٔ پژوهشی کولاتز

**شناسهٔ گزارش:** `20260821T132120Z__W02__defensible-mathematical-findings-report__r01`  
**تاریخ snapshot:** 2026-08-21  
**نوع سند:** synthesis ثانویهٔ read-only از artifactهای ممیزی‌شده؛ این سند ممیزی تازه یا proof artifact نیست.  
**ریشهٔ canonical:** `[LOCAL_PROJECT_ROOT]/proof_program`  
**cutoff ادبیات در آخرین readiness:** بستهٔ منجمد 2026-08-13؛ در این گزارش جست‌وجوی شبکه‌ای تازه انجام نشده است.  
**proof state در snapshot:** `proof_loop_admitted=false`، `root_claim_changed=false`، `proof_candidate=none`.

## 1. حکم مدیریتی و علمی

برنامه تا این تاریخ چند نتیجهٔ ریاضی محلی معتبر، چند کاهش دقیق، چند obstruction مفید و چند محاسبهٔ متناهی بازپخش‌پذیر تولید کرده است. قوی‌ترین خروجی‌ها دربارهٔ این موضوع‌ها هستند:

1. معناشناسی دقیق cylinderهای valuation و جداسازی totalized از terminalized؛
2. شکافت دقیق شاخهٔ دوره‌ای/نادوره‌ای یک witness فرضی؛
3. نرمال‌سازی دقیق چرخهٔ فردی به هستهٔ primitive و minimum-rotated؛
4. envelopeهای ضربی برای حالت‌های فرد متمایز؛
5. کاهش متناهی جداگانه برای هر دورهٔ ثابت؛
6. یک فیلتر survival-sorted که در دامنهٔ ثابت‌دوره از فیلتر قبلی سخت‌تر است؛
7. no-goهای دقیق علیه عمق ثابت، نمایندهٔ residue، افق محدود و ترفیع محاسبهٔ متناهی به حکم جهان‌شمول.

این مجموعه **اثبات حدس کولاتز، proof candidate، یا بستهٔ آمادهٔ انتشار به‌عنوان اثبات نیست**. آخرین readiness، ریشه را `open` و release gate را `FAIL` اعلام کرده است. دو شکاف تعیین‌کننده باقی مانده‌اند:

- حذف چرخه‌های غیرنهایی برای همهٔ دوره‌های نامحدود، نه صرفاً برای هر `p` ثابت؛
- حذف مدار واگرای نادوره‌ای برای یک شروع مثبت ثابت، بدون تغییر شروع، بدون oracle آینده و بدون استدلال میانگینی.

نتیجهٔ ارزشی این است: پروژه به‌عنوان برنامهٔ استخراج لم‌های محلی و obstructionها ارزش علمی دارد؛ اما تداوم خودکار variantهای ثابت‌دوره یا finite-state بدون theorem advantage تازه، پیشرفت روی ریشه محسوب نمی‌شود.

## 2. استاندارد پذیرش در این گزارش

یک مورد فقط وقتی «قابل‌دفاع» شمرده شده که دست‌کم یکی از وضعیت‌های زیر را در artifact ثابت داشته باشد:

- `AUDIT_PASS` در یک claim ledger با statement و دامنهٔ دقیق؛
- `valid-local-result` در گزارش مستقل auditor؛
- `verified-finite-computation` فقط در یک دامنهٔ متناهی صریح و بازپخش‌شده؛
- obstruction یا counterexample دقیق با scope محدود؛
- `conditional-result` با همهٔ فرض‌های باز به‌صراحت نام‌گذاری‌شده.

موارد زیر نتیجهٔ اثباتی محسوب نشده‌اند:

- ایده، analogy، graph navigation یا representation tournament بدون audit؛
- نبود counterexample در بازهٔ متناهی؛
- `PASS` فنی controller، manifest، schema یا test؛
- توافق چند عامل هوش مصنوعی؛
- محاسبهٔ author-side بدون source و replay پایدار؛
- کاهش برای هر `p` ثابت که به حذف همهٔ `p`ها ترفیع داده شود؛
- حذف چرخه‌ها بدون حذف مدارهای نادوره‌ای.

## 3. قفل تعریف و هدف نهایی

### 3.1 نگاشت خام

برای اعداد صحیح مثبت:

```text
C_RAW(n) = n/2     اگر n زوج باشد
C_RAW(n) = 3n+1    اگر n فرد باشد
```

هدف ریشه:

```text
R: برای هر n>0، عددی k>=0 وجود دارد که C_RAW^k(n)=1.
```

### 3.2 نگاشت shortcut

```text
T_HALF(n) = n/2       اگر n زوج باشد
T_HALF(n) = (3n+1)/2  اگر n فرد باشد
```

### 3.3 نگاشت فردبه‌فرد Syracuse

برای `u` فرد مثبت:

```text
S_ODD(u) = (3u+1) / 2^v2(3u+1).
```

هر ادعای زیر در دامنه و clock خودش گزارش شده است. تغییر میان `C_RAW`، `T_HALF` و `S_ODD` فقط با bridge صریح مجاز است.

### 3.4 مسیرهای کامل شناخته‌شده در DAG

یک مسیر کامل از first descent چنین است:

```text
F1_RAW: برای هر n>1، یک j>=1 وجود دارد که C_RAW^j(n)<n.
F1_RAW + strong induction => R.
```

یک شکافت کامل failure mode نیز چنین است:

```text
counterexample به R
=> چرخهٔ مثبت غیرنهایی
   OR مدار نامحدود نادوره‌ای.
```

پس حذف یکی از این دو شاخه، جای حذف دیگری را نمی‌گیرد.

## 4. نمای کلی claim ledger قابل‌دفاع

| گروه | نتیجهٔ قابل‌دفاع | دامنه | وضعیت/بلوغ | اثر بر ریشه |
|---|---|---|---|---|
| Exact cylinders | هم‌ارزی residue cylinder با recurrence valuation دقیق | کلمهٔ valuation متناهی؛ totalized | `AUDIT_PASS` / valid local | هیچ edge ریشه‌ای بسته نمی‌شود |
| Terminal semantics | cylinder دقیق همراه mask پیش از رسیدن به 1 | prefix متناهی terminalized | `AUDIT_PASS` / valid local | فقط معناشناسی را اصلاح می‌کند |
| 2-adic diagonal | معیار stabilization برای عضویت diagonal در `Z_2` | chain سازگار و یک `n` ثابت | `AUDIT_PASS` / valid local | هیچ نتیجهٔ مداری به‌تنهایی ندارد |
| Periodic/aperiodic split | شکافت typed و exhaustively partitioned | witness فرضی N8 | `AUDIT_PASS` / local conditional | هر دو exclusion هنوز بازند |
| Cycle arithmetic | roundtrip از word به چرخهٔ فردی دقیق | word مرتب متناهی | `AUDIT_PASS` / valid local | عدم وجود چرخه ثابت نشده است |
| Canonicalization | primitive root، unique minimum، rotation/power lifts | چرخهٔ مثبت غیرنهایی | `AUDIT_PASS` / valid local | core emptiness باز است |
| Distinct-state envelope | کران ضربی لازم برای هر core | دورهٔ متناهی دلخواه | `AUDIT_PASS` / valid local | شرط لازم، نه وجود/عدم وجود |
| Fixed-period reduction | مجموعهٔ متناهی minima برای هر `p` ثابت | یک `p` جداگانه | `AUDIT_PASS` / valid local | all-`p` باز است |
| Route D envelope | کران harmonic برای prefix متمایز بدون descent | پنجرهٔ متناهی واقعی | `valid-local-result` | aperiodic و all-`p` باز |
| Route E sieve | envelope survival-sorted و `K_p` | پنجرهٔ متناهی و `p` ثابت | `valid-local-result` | سخت‌تر محلی، بدون root closure |
| Strict witness | حذف `(p,m)=(5,27)` توسط Route E | یک witness دقیق | reproducible finite computation | برتری محلی واقعی |
| Fixed-depth no-go | عمق ثابت `L` کران یکنواخت نمی‌دهد | کل کلاس fixed-`L` | valid local obstruction | یک معماری را مسدود می‌کند |
| Mersenne obstruction | پیشوندهای فرد و صعودی با طول دلخواه | `n_N=2^N-1` | exact symbolic obstruction | افق محدود را رد می‌کند |
| FSM cut no-go | rank finite-configuration اعلام‌شده با progress پنجره‌ای ناممکن است | فقط با premise صریح `PC_B` و class مشخص | `valid-local-result` | rankingهای عمومی و ریشه بازند |
| MEXIT family kill | هر 156 code منجمد idempotent فاقد `DOWN` دارد | 6 feature و 18 guard دقیق | finite/combinatorial no-go | فقط همان خانواده حذف می‌شود |

## 5. یافتهٔ گروه A: cylinderهای valuation و terminal semantics

منبع اصلی این گروه claim ledger ممیزی PIIS-r02 است.

### A1. exact cylinder برای recurrence totalized

برای هر کلمهٔ مثبت `a_0,...,a_{j-1}` و هر عدد صحیح مثبت `n`، کمیت‌های affine

```text
A_k = sum_{i<k} a_i,
D_k = 3^k n + B_k,
tilde(m)_k = D_k / 2^A_k
```

و کلاس residue نهایی `n ≡ r_j (mod M_j)` به‌گونه‌ای تعریف می‌شوند که گزارهٔ زیر ممیزی را پاس کرده است:

```text
n ≡ r_j (mod M_j)
iff
تمام tilde(m)_k برای 0<=k<=j فرد و مثبت‌اند
و recurrence دقیق با valuationهای a_0,...,a_{j-1} تحقق دارد.
```

این یک هم‌ارزی جبری دقیق برای recurrence **totalized** است. در اینجا ادامهٔ جبری از حالت `1` مجاز است؛ بنابراین این گزاره به‌تنهایی terminality را ثبت نمی‌کند.

**قوی‌ترین نتیجهٔ زنده:** `R02-C1/BL-PIIS-R02-01-TOTALIZED-EXACT-CYLINDER` با `AUDIT_PASS`.

### A2. اصلاح دقیق terminal shadow

شروع‌های فرد مثبت که prefix terminalized واقعی با طول `j` و valuation word داده‌شده دارند، دقیقاً برابرند با:

```text
{ n>0 فرد : n ≡ r_j (mod M_j)
  و tilde(m)_k(n) != 1 برای هر 0<=k<j }.
```

در endpoint، `tilde(m)_j=1` مجاز است. اهمیت نتیجه این است که totalized cylinder و orbit terminalized دیگر یکی فرض نمی‌شوند؛ mask دقیق `k<j` terminal shadowهای کاذب را حذف می‌کند.

**قوی‌ترین نتیجهٔ زنده:** `R02-C2/BL-PIIS-R02-02-TERMINAL-AWARE-EXACT-CYLINDER` با `AUDIT_PASS`.

### A3. معیار diagonal stabilization در `Z_2`

برای یک chain سازگار از cylinderها که modulusهای آن cofinal میان توان‌های دو هستند، یک `x∈Z_2` تعریف می‌شود. برای هر عدد صحیح مثبت ثابت `n`:

```text
x تصویر diagonal عدد n است
iff
کمترین residueها r_j از جایی به بعد دقیقاً برابر n شوند.
```

این معیار pure `Z_2` صحیح است، ولی **هیچ نتیجه‌ای دربارهٔ terminality یا مدار صحیح مثبت به‌تنهایی نمی‌دهد**.

### A4. عضویت در تصویر terminalized نامتناهی

برای یک chain سازگار و یک `n` فرد مثبت ثابت، ترکیب دو شرط

```text
r_j از جایی به بعد برابر n است
AND
tilde(m)_k(n) != 1 برای همهٔ k>=0
```

با عضویت `n` در infinite terminalized exact word هم‌ارز است. این نتیجه fixed-positive semantics را حفظ می‌کند، اما هیچ نرخ یا theorem حذف تصویر زیرcritical تولید نمی‌کند.

### A5. پل‌های محلی همراه

- روی هر شروع فرد مثبت ثابت، گزارهٔ «یا terminality یا نامحدودشدن `E_j`» به نبود itinerary نامتناهی غیرنهایی با `E_j` کراندار منجر می‌شود (`N6=>N7`).
- ترجمهٔ chain انتزاعی به infinite terminalized word فقط با diagonal membership، all-stage nonterminality و bridge معتبر C1 دقیق است.

**محدودیت گروه A:** این نتایج عمدتاً معناشناسی و representation را صحیح می‌کنند. آن‌ها `N8`، checkpoint totality، `F1-X`، `F1_RAW` یا `R` را ثابت نمی‌کنند.

## 6. یافتهٔ گروه B: recoding بودجه و شکافت دوره‌ای/نادوره‌ای

### B1. recoding دقیق بودجهٔ هر prefix

اگر valuationهای فردی `a_i>=1` و

```text
E_j = sum_{i<j}(a_i-1),
U_j = max{e>=0 : 3^j 2^(j+e) <= 10^j},
```

آنگاه:

```text
U_j = floor(j log_2(5/3)),
E_j <= U_j
```

دقیقاً recoding صحیح inequality منبع در دامنهٔ valuation است، و افزایش‌های متوالی `U_j` فقط صفر یا یک‌اند.

این نتیجه اطلاعات positive-image یا termination را در خود ندارد.

### B2. compiler لازم برای tail دوره‌ای

هر tail valuation دقیق و eventually periodic از یک witness فرضی fixed-start، به یک block برگشتی با فرم

```text
x = B / (2^A - 3^p)
```

نگاشت می‌شود؛ در صورت تحقق witness، denominator مثبت، `x` فرد صحیح بزرگ‌تر از 1، block غیرنهایی و بازگشت در `p` دقیق است. inequality بودجهٔ لازم نیز برقرار می‌شود.

این جهت **فقط forward necessary compiler** است. tuple متناهی، شروع اولیه، preperiod و slack پیش از tail را از دست می‌دهد و decoder معکوس به witness عمومی ندارد.

### B3. شکافت exhaustively typed

هر witness فرضی دقیقاً در یکی از دو شاخه قرار می‌گیرد:

```text
eventually periodic
OR
not eventually periodic.
```

این case split صحیح است؛ ولی هیچ‌یک از دو شاخه صرفاً با نام‌گذاری حذف نشده است.

### B4. نتیجهٔ شرطی

ترکیب compiler دوره‌ای با دو theorem بازِ

```text
OBL-N8-R01-PERIODIC-DIVISIBILITY
AND
OBL-N8-R01-APERIODIC-IMAGE
```

به نتیجهٔ N8 موردنظر منجر می‌شود. این edge از نظر منطقی درست است، اما چون هر دو premise بازند، تنها `conditional-result` است.

## 7. یافتهٔ گروه C: نرمال‌سازی دقیق چرخه‌های فردی

### C1. arithmetic roundtrip

برای یک word مرتب مثبت `b_0,...,b_{p-1}`، اگر

```text
A = sum b_i,
d = 2^A - 3^p > 0,
d | B,
B > d,
x = B/d,
```

آنگاه حالت‌های بازسازی‌شده `m_i` همگی اعداد فرد مثبت بزرگ‌تر از 1 هستند، valuation دقیق `b_i` را تحقق می‌دهند و در گام `p` دقیقاً بازمی‌گردند.

این نتیجه نشان می‌دهد سه predicate بالا برای roundtrip روی همان block کافی‌اند. اما `d|B` به‌تنهایی کافی نیست و نتیجه هیچ starting integer عمومی یا preperiod را بازسازی نمی‌کند.

### C2. budget redundancy

هر چرخهٔ مثبت غیرنهایی بازسازی‌شده inequality بودجهٔ

```text
3^p 2^A <= 10^p
```

را برآورده می‌کند. جهت implication فقط

```text
cycle => budget
```

است. بنابراین بودجه قدرت exclusion مستقل ندارد.

### C3. primitive/minimum normalization

هر word برگشتی که proper power باشد، به primitive root خود کاهش می‌یابد و predicateهای دقیق حفظ می‌شوند. در چرخهٔ primitive:

- حالت‌ها متمایزند؛
- minimum یکتا است؛
- rotation به minimum دقیق و قابل‌برگشت است؛
- valuation نخست پس از minimum برابر `b_0=1` است؛
- prefix-minimum inequalityها strict هستند؛
- اطلاعات power و rotation به‌عنوان lift data حفظ می‌شود.

### C4. canonical equivalence

وجود counterexample در خانوادهٔ دوره‌ای انتخاب‌شده با nonemptiness هستهٔ primitive minimum-normalized هم‌ارز است. پس emptiness آن هسته، شاخهٔ دوره‌ای انتخاب‌شده را حذف می‌کند.

**open cut:** خود `OBL-PD-R01-CANONICAL-CORE-EMPTY` ثابت نشده است. نرمال‌سازی دقیق، empty بودن مجموعهٔ نرمال‌شده را نتیجه نمی‌دهد.

## 8. یافتهٔ گروه D: distinct-state envelope و کاهش fixed-period

### D1. envelope لازم برای canonical core

برای هر full primitive minimum-normalized core با دورهٔ متناهی دلخواه `p>=2`، اگر `m` minimum و `m_i` حالت‌های فرد متمایز باشند، نتیجهٔ زیر ممیزی را پاس کرده است:

```text
rho_p <= 2^A/3^p
      = product_i (1 + 1/(3m_i))
      <= E_p(m),

E_p(m) = product_{0<=r<p} (1 + 1/(3(m+2r))).
```

نامساوی آخر از مرتب‌سازی حالت‌های فرد متمایز و monotonicity عامل‌ها حاصل می‌شود. این envelope شرط لازم برای core فرض‌شده است، نه proof وجود یا عدم وجود آن.

### D2. کران متناهی برای هر دورهٔ ثابت

برای هر `p>=2` که جداگانه ثابت شود، `E_p(m)` روی `m`های فرد بزرگ‌تر از 1 نزولی است و به 1 میل می‌کند، در حالی که `rho_p>1`. بنابراین:

- اگر مجموعهٔ admissible خالی باشد، همان `p` حذف می‌شود؛
- در غیر این صورت یک maximum دقیق `M_p` وجود دارد؛
- minimum هر core باید شرط‌های

```text
3 <= m <= M_p,
m ≡ 3 (mod 4)
```

را داشته باشد.

این یک **finite reduction برای هر `p` ثابت** است. مجموعهٔ متناهی واحد برای همهٔ `p`ها به‌دست نمی‌دهد.

### D3. congruence اولیهٔ runهای valuation-one

اگر `ell` valuation نخست برابر یک باشند، آنگاه:

```text
m ≡ -1 (mod 2^(ell+1)).
```

این یک pruning lemma صحیح است، اما طول `ell` را کران نمی‌زند و termination یا descent نمی‌دهد.

### D4. شکل Route D برای prefixهای بدون descent

ممیزی بعدی نتیجه را از cycle core به هر prefix متناهی متمایز بدون descent گسترش داده است. اگر `x_0,...,x_{k-1}` متمایز و همگی دست‌کم `n` باشند و `s` تعداد حالت‌های فرد باشد، با `m` کوچک‌ترین عدد فرد دست‌کم `n`:

```text
x_k/n <= 2^(-k) P_m(s),
P_m(s)=product_{r=0}^{s-1}(3+1/(m+2r)).
```

برای هر دورهٔ فرد ثابت `p`، minimum چرخه باید در مجموعهٔ متناهی odd `m<=V_p` باشد. این bound از repeated-minimum Route C سخت‌تر است و برای `p>=2` product strict دارد.

**حکم:** `valid-local-result`. هیچ theorem all-`p` و هیچ escape theorem نادوره‌ای از آن نتیجه نشده است.

## 9. یافتهٔ گروه E: survival-sorted envelope، قوی‌ترین نتیجهٔ اخیر

### E1. تعریف survival set

برای `m` فرد مثبت و `L>=0`:

```text
C_{m,L} = { y>=m فرد : S_ODD^i(y)>=m برای 1<=i<=L }.
```

اعضای آن را صعودی با `c_{m,L}(r)` شماره‌گذاری و تعریف می‌کنیم:

```text
Q_{m,L}(s) = product_{r=0}^{s-1}(3+1/c_{m,L}(r)).
```

### E2. survival-sorted envelope

اگر

```text
y_0=m, y_1, ..., y_{s+L-1}
```

یک پنجرهٔ واقعی `S_ODD` باشد، تمام این حالت‌ها دست‌کم `m` باشند و `y_0,...,y_{s-1}` متمایز باشند، آنگاه با

```text
A_s = sum_{i<s} v2(3y_i+1)
```

داریم:

```text
y_s/m <= 2^(-A_s) Q_{m,L}(s).
```

دلیل ساختاری این است که هر source واقعی `L` حالت آیندهٔ بالای `m` دارد، پس عضو `C_{m,L}` است؛ مرتب‌سازی sourceهای متمایز و نزولی‌بودن `3+1/y` envelope را می‌دهد.

### E3. کاهش fixed-period به `K_p`

برای یک چرخهٔ minimum با دورهٔ ثابت `p`، انتخاب synchronized `s=L=p` minimum را به مجموعهٔ متناهی `K_p` محدود می‌کند. `K_p` زیرمجموعهٔ candidateهای Route D است.

### E4. strict theorem advantage دقیق

در `(p,m)=(5,27)`:

```text
اولین پنج عضو C_{27,5}: [27,31,41,47,55]
Q = 377152/1485 < 256,
P_27(5) = 130727680/509733 > 256.
```

پس Route E این candidate را حذف می‌کند، در حالی که Route D نگه می‌دارد. این یک برتری ریاضی واقعی و بازپخش‌پذیر در **دامنهٔ محلی fixed-period** است.

### E5. قوی‌ترین statement قابل‌دفاع فعلی

به زبان فشرده:

> برای هر `m` فرد مثبت و `L` متناهی، هر پنجرهٔ endpoint-complete واقعی `S_ODD` با `s` source متمایز و `L` آیندهٔ بالای `m`، envelope survival-sorted را برآورده می‌کند. برای هر `p` که جداگانه ثابت شده باشد، minimum هر چرخهٔ مثبت با دورهٔ کمینهٔ `p` در `K_p` متناهی قرار دارد؛ `K_p` داخل candidateهای Route D است و inclusion در `(5,27)` strict است.

حکم مستقل: `valid-local-result plus independently reproduced finite computation`.

## 10. obstructionها و no-goهای قابل‌دفاع

نتیجهٔ منفی دقیق گاهی ارزشمندتر از candidate ضعیف است، زیرا یک کلاس کامل از مسیرهای بی‌ثمر را حذف می‌کند.

### O1. پیشوندهای فرد و صعودی Mersenne

برای

```text
n_N = 2^N - 1
```

و `0<=j<=N` تحت `T_HALF`:

```text
T_HALF^j(n_N) = 3^j 2^(N-j) - 1.
```

پس طول پیشوندهای فرد و صعودی دلخواه است. این خانواده counterexample به کولاتز نیست، اما نتایج زیر را می‌دهد:

- هیچ افق ثابت finite-prefix نمی‌تواند همهٔ شروع‌ها را مجبور به descent کند؛
- potentialهای مانده‌ای/حافظه‌محدودی که کاهش را فقط از یک افق ثابت یا همان featureهای منجمد نتیجه می‌گیرند، با این خانواده falsify می‌شوند؛ حکم عام دربارهٔ هر rank تاریخچه‌حساس یا هر well-order مجاز نیست؛
- صرف rarity یک parity word آن را حذف نمی‌کند.

سه خانوادهٔ مثبت دقیق نیز ممیزی شده‌اند که پس از تعداد ثابتی گام به یک Mersenne landing می‌رسند:

```text
r=7:  N ≡ 17 (mod 18), n=(16·2^N-35)/27, T_HALF^4(n)=2^N-1
r=11: N ≡ 5  (mod 6),  n=(8·2^N-13)/9,  T_HALF^3(n)=2^N-1
r=15: n=2^N-1, N≥4
```

این‌ها در هر سه کلاس `7,11,15 mod 16` پیشوندهای بدون نزول با طول دلخواه می‌سازند. نتیجه فقط شکست معماری‌های fixed-horizon و برخی rankهای finite-observation است؛ نه مدار واگرا، نه رد هر rank تطبیقی.

### O1a. no-go دقیق scheduler متناهی در cutها

قضیهٔ محلی `FSM-CUT-NOGO-v1` می‌گوید برای هر scheduler قطعی با تعداد متناهی state که روی ورودی ثابت `-1` productive باشد، rankای که فقط به configuration متناهی/مانده وابسته است نمی‌تواند بین همهٔ cutهای متوالیِ همهٔ مدارهای مثبت strict decrease داشته باشد. برهان از functional graph و pigeonhole استفاده می‌کند؛ replayهای کوچک فقط regression هستند و نیروی همگانی از برهان نمادین می‌آید.

نسخهٔ تقویت‌شدهٔ دور 06، تحت premise صریح `PC_B` که `qh+1` cut روی همان residue فراهم می‌کند، نشان می‌دهد `q` state دو configuration یکسان با فاصلهٔ دست‌کم `h` می‌سازد؛ این با «weak descent در cutها و دست‌کم یک strict step در هر پنجرهٔ `h`» ناسازگار است. این نتیجه:

- برای کلاس finite-configuration اعلام‌شده `valid-local-result` است؛
- بدون certificate/decider برای `PC_B` یک verifier عمومی submission به‌دست نمی‌دهد؛
- هیچ حکمی دربارهٔ rankهای دارای حافظهٔ نامحدود، state دقیق عددی، یا termination کولاتز ندارد.

### O1b. no-go خانوادهٔ منجمد MEXIT

برای specification دقیق شامل 6 feature، 18 guard و 156 feature-code، سلول `O111→O111` هر 156 code را به idempotent فاقد `DOWN` می‌رساند: 130 کد در توان 1 و 26 کد در توان 2. چون witnessهای متناهی هر edge قوی‌تر را رد می‌کنند، این یک no-go متناهی/ترکیبی معتبر برای **همین خانوادهٔ منجمد** است.

این نتیجه SCT عمومی، تمام rankingها یا `F1` را رد نمی‌کند. افزون بر آن، byte grammar/parser و 324 record ادعاشده در candidate اصلی وجود نداشت؛ پس خود candidate کلی `incomplete` ماند، هرچند family-kill محلی معتبر است.

### O2. شکست نمایندهٔ residue برای همهٔ liftها

برای modulus زوج `M`، دو عدد `x` و `x+M` residue و parity یکسان دارند، ولی successorهای shortcut آن‌ها در quotient لزوماً یکسان نیستند. نمونه‌های دقیق same-residue با survival متفاوت نیز ثبت شده‌اند؛ از جمله `3` و `7` نسبت به floor `3 mod 4` که در عمق سه رفتار متفاوت دارند.

نتیجه: minimum representative یا یک edge وجودی quotient نمی‌تواند بدون all-lift bridge جای همهٔ اعداد یک کلاس را بگیرد.

### O3. no-go عمق ثابت survival

برای هر `L` ثابت، progression

```text
y = 2^(L+1) q - 1
```

تا `L` گام survival لازم را تأمین می‌کند. این progression باعث lower product هارمونیک واگرا می‌شود. بنابراین fixed `L` نمی‌تواند uniform all-period minimum cap بسازد.

انتخاب `L=p` این obstruction مشخص را دور می‌زند، ولی مشکل all-`p` را حل نمی‌کند.

### O4. unbounded fixed-period bounds

Route D برای هر `p` ثابت bound متناهی می‌دهد، اما خانوادهٔ `V_p` یکنواختاً کراندار نیست. برای `m` ثابت، product نرمال‌شدهٔ harmonic با `p` رشد می‌کند؛ بنابراین fixed-`p` finite sets به یک finite union جهان‌شمول تبدیل نمی‌شوند.

### O5. E3A target-equivalence

در Route E، E2 می‌گوید اگر یک orbit نامتناهی injective و بدون descent فرض شود، هر پنجرهٔ متناهی آن شرط synchronized ضروری را برآورده می‌کند. بنابراین مطالبهٔ این‌که همان orbit بالاخره آن شرط ضروری را نقض کند، بدون mechanism تازه تقریباً همان انکار وجود orbit است.

نتیجه: E3A در صورت فعلی bridge واسط نیست؛ یک بازنویسی target نادوره‌ای است و نباید به‌عنوان پیشرفت شمارش شود.

### O6. cycle exclusion کافی نیست

حتی حذف تمام چرخه‌های غیرنهایی، مدار نامحدود نادوره‌ای را حذف نمی‌کند. هر route کامل باید هر دو failure mode را پوشش دهد.

## 11. محاسبات متناهی و replayهای قابل‌استفاده

این جدول فقط scope متناهی را ثبت می‌کند و هیچ ترفیع جهان‌شمولی نمی‌دهد.

| artifact/run | دامنهٔ replay | نتیجهٔ محدود | طبقه‌بندی |
|---|---|---|---|
| PIIS-r02 audit | بیش از یک میلیون مورد finite falsification به‌همراه fixtureهای terminal shadow | هیچ نقضی در چهار لم محلی پیدا نشد | پشتیبان ممیزی نمادین؛ نه proof مستقل ریشه |
| N8-r01 audit | boundaryها تا `j=512` و ده‌ها هزار case دقیق | recoding و split محلی پایدار | finite regression |
| PD-r01 audit | word/rotation/power regressions در دامنه‌های صریح | identities نرمال‌سازی بازپخش شدند | finite regression |
| r08 Route C | `p<=20` | 197 زوج شامل 20 مورد `m=1`؛ فقط 177 زوج غیرنهایی | finite exploration |
| Route D audit | `p<=40` و 482 زوج غیرنهایی؛ صدها هزار check cocycle/envelope | لم‌های ساختاری در دامنهٔ تست‌شده بازپخش شدند؛ return غیرنهایی یافت نشد | `verified-finite-computation` در همان scope |
| Route E author+audit | `p<=80`، 2263 زوج Route D شامل `m=1` | 14 candidate غیرنهایی Route E باقی ماند؛ هیچ return `p`-step در همان دامنه | finite exploration/replay |
| Route E independent audit | 20197 پنجرهٔ envelope، Mersenne تا `N=300`، fixed-depth تا `L=20`، 11 collision all-lift | local envelope، strict witness و no-goها در bounds صریح بازپخش شدند | reproducible finite computation |
| W1 round-04 audit | 33150 حالت Mersenne تا `N=256`، 120012 گام all-lift کراندار، 216 landing و 8256 fixed-horizon witness | همانی‌های پارامتری و scope خانواده‌های landing تأیید شد | finite regression پیرامون برهان جبری |
| W1 round-06 audit | 32767 CRT binary-word، 156 MEXIT code، 1920 FSM family-case، 61488 distant-repetition word | family-kill مربوط به MEXIT و no-go محلی FSM مستقل بازپخش شد | finite/combinatorial replay؛ بخش همگانی FSM نمادین است |

نکتهٔ provenance: بخشی از countهای بزرگ author-side Route D منبع پایدار نداشتند و ممیز صریحاً آن‌ها را authenticate نکرد. تنها replay تازه با scope مشخص در این گزارش پذیرفته شده است.

## 12. ادعاهای ردشده یا ترفیع‌های غیرمجاز

### 12.1 ادعاهای صریحاً نامعتبر

- totalized congruence cylinder به‌تنهایی terminalized prefix نیست؛ terminal mask لازم است.
- stabilization در `Z_2` به‌تنهایی infinite positive orbit نمی‌دهد.
- minimum CRT representative رفتار همهٔ liftها را نمایندگی نمی‌کند.
- negative average drift یا density-one نتیجهٔ pointwise برای هر orbit نیست.
- نبود چرخه، نبود divergence نادوره‌ای نیست.
- finite `p` scan، all-period theorem نیست.
- fixed `L` survival، uniform theorem نیست.
- changing lifts یا limit در `Z_2` یک starting integer مثبت ثابت تولید نمی‌کند.
- budget inequality که از cycle مشتق شده، cycle را مستقل حذف نمی‌کند.

### 12.2 مسیرهای strategy-blocked یا retired

- fixed-horizon یا residue/feature-limited Lyapunov correctionهایی که از پیشوندهای Mersenne جان سالم نمی‌برند؛ این بند no-go همهٔ rankهای finite-state نیست؛
- خانوادهٔ دقیق 156کدی MEXIT، به‌سبب idempotent بدون `DOWN` در `O111`؛
- rankهای finite-configuration دارای weak-at-cuts و strict-in-every-`h`-window تحت `PC_B`؛
- fixed-depth survival sieve به‌عنوان uniform all-period route؛
- bounded-period computation به‌عنوان proof چرخه‌ناپذیری؛
- residue representative graph بدون transition lifting؛
- statistical/spectral/entropy promotion بدون zero-exception theorem؛
- E3A target-equivalent در نقش bridge.

### 12.3 مواردی که «رد حدس کولاتز» نیستند

هیچ obstruction ثبت‌شده counterexample به خود حدس کولاتز نیست. بیشتر آن‌ها یک **معماری اثباتی خاص** یا یک ترفیع quantifier را رد می‌کنند. این تفاوت باید در هر گزارش عمومی حفظ شود.

## 13. DAG فشردهٔ نتایج و open cutها

```text
R: Collatz termination
OR
├── F1_RAW: first descent for every n>1                         [OPEN]
│   ├── exact-cylinder / terminal semantics                    [VALID LOCAL]
│   ├── finite-prefix budget recoding                          [VALID LOCAL]
│   └── fixed-positive aperiodic escape                        [OPEN / DECISIVE]
│
└── failure-mode route
    ├── periodic nonterminal cycles
    │   ├── arithmetic roundtrip and canonicalization          [VALID LOCAL]
    │   ├── distinct-state / harmonic / survival envelopes     [VALID LOCAL]
    │   ├── finite K_p for each fixed p                        [VALID LOCAL]
    │   └── elimination for all unbounded p                    [OPEN / DECISIVE]
    │
    └── unbounded aperiodic orbit
        ├── periodic/aperiodic typed split                     [VALID LOCAL]
        ├── bounded-horizon substitutes                        [BLOCKED]
        └── non-tautological fixed-positive pointwise theorem  [OPEN / DECISIVE]
```

minimal AND cut در آخرین readiness:

```text
E3P-ALL-UNBOUNDED-PERIODS-v1
AND
E3A-FIXED-POSITIVE-APERIODIC-ESCAPE-v1.
```

## 14. ارزیابی بلوغ مستقل هر کلاس ادعا

| ادعا | maturity |
|---|---|
| `R-RAW-COLLATZ-v1` | `precise-conjecture` |
| `F1-RAW-FIRST-DESCENT-v1` | `precise-conjecture` |
| exact-cylinder و terminal-mask lemmas | `valid-local-lemma` |
| periodic arithmetic normalization | `valid-local-lemma` |
| distinct-state envelope | `valid-local-lemma` |
| survival-sorted envelope | `valid-local-lemma` |
| fixed-`p` `K_p` reduction | `valid-local-lemma` |
| fixed-depth harmonic no-go | `valid-local-lemma` |
| `FSM-CUT-NOGO-v1` و نسخهٔ windowed تحت `PC_B` | `valid-local-lemma` در class دقیق |
| MEXIT 156-code family kill | `reproducible-finite-combinatorial-obstruction` |
| strict witness `(5,27)` | `reproducible-finite-computation` |
| bounded Route D/E replays | `reproducible-finite-computation` فقط در bounds ثبت‌شده |
| all-`p` elimination | `precise-conjecture` |
| fixed-positive aperiodic escape | `precise-conjecture` |
| fan-in به first descent با دو premise باز | `conditional-theorem` |

هیچ ادعایی در این snapshot به سطح proof candidate بدون gap، machine-checked root statement، independent review-ready root package یا peer-reviewed/community-accepted root theorem نرسیده است.

## 15. assurance axes

| محور | وضعیت |
|---|---|
| قدرت theorem | چند لم محلی و reduction ثابت‌دوره؛ ریشه جهان‌شمول باز |
| ممیزی منطقی | چند ممیزی نقش‌جدا؛ دو P0 root gap در آخرین route |
| اطمینان ماشینی | Python integer/Fraction و replayهای bounded؛ universal certificate وجود ندارد |
| reproducibility | برخی replayهای تمیز و hash-bound؛ برخی countهای تاریخی author-side غیرقابل authenticate |
| formalization | proof-assistant formalization یا kernel-checked theorem برای نتایج اصلی ثبت نشده |
| publication maturity | بستهٔ proof candidate وجود ندارد |
| peer review | شواهدی ثبت نشده |
| community acceptance | ارزیابی نشده و قابل self-certify نیست |

## 16. ارزش علمی واقعی یافته‌ها

### 16.1 دستاوردهای مثبت

- چند ambiguity مهم map/terminal/quantifier به statementهای دقیق تبدیل شده‌اند.
- چرخه‌های فرضی با loss accounting دقیق به هسته‌های canonical کاهش یافته‌اند.
- envelopeهای Route D و Route E برتری محلی واقعی نسبت به predecessor دارند.
- strict witness `(5,27)` نشان می‌دهد Route E صرفاً تغییر نام Route D نیست.
- no-goهای fixed-depth و Mersenne از مصرف بودجه روی چند کلاس تکراری جلوگیری می‌کنند.
- no-goهای FSM/MEXIT دو خانوادهٔ معماری دقیق را می‌بندند، بدون آن‌که rankingهای عمومی را ناممکن اعلام کنند.
- open cut نادوره‌ای به‌صراحت از شاخهٔ دوره‌ای جدا شده است.

### 16.2 چیزی که هنوز حاصل نشده

- هیچ کاهش متناهی واحد برای تمام periodها؛
- هیچ bound جهان‌شمول روی `p`؛
- هیچ mechanism نقطه‌ای fixed-positive برای مدار نادوره‌ای؛
- هیچ bridge از density/average/finite data به `forall n`؛
- هیچ proof candidate ریشه؛
- هیچ بازبینی بیرونی متخصص.

### 16.3 قضاوت دربارهٔ ادامهٔ پژوهش

ادامه فقط وقتی ارزش marginal روشن دارد که candidate تازه دست‌کم یکی از این شروط را برآورده کند:

1. statement آن یک theorem واسط واقعی باشد، نه بازنویسی target؛
2. یکی از دو child تعیین‌کنندهٔ all-`p` یا fixed-positive aperiodic را strict کاهش دهد؛
3. نسبت به ledger موجود duplicate نباشد؛
4. آزمون‌های Mersenne، all-lift، fixed-positive و periodic/aperiodic را پاس کند؛
5. falsifier ارزان و exact داشته باشد؛
6. finite computation را فقط در scope خودش ادعا کند؛
7. پس از audit مستقل، readiness audit-bound دریافت کند.

ادامهٔ صرفِ افزایش `p`، افزایش modulus، افزودن stateهای finite یا ساخت variantهای statistical بدون theorem bridge، ارزش اثباتی افزودهٔ قابل‌دفاع ندارد.

## 17. محدودیت‌ها و omission ledger

### منابعی که عمداً evidence مستقیم تلقی نشدند

- graph collectionها: فقط navigation/provenance، نه proof evidence؛
- W1 cumulative raw ledger: عمدتاً observation، candidate و classification است؛ فقط مواردی که به audit ثابت متصل بودند وارد claim ledger این گزارش شدند؛
- `CURRENT_REPORT.json` تاریخی به package قدیمی‌تری اشاره می‌کرد و ledger جامع‌تر نیز semantic dedup کامل نداشت؛ بنابراین شمار eventهای موفق به شمار «قضیه‌های یکتا» ترفیع داده نشد؛
- artifactهای controller، cron، reporter و test: شواهد عملیاتی‌اند، نه ریاضی؛
- author-side bounded scans بدون checker مستقل: صرفاً exploration؛
- packageهای `98_scratch/not_evidence`: خارج از evidence؛
- routeهای historical superseded بدون audit-bound surviving statement: برای جلوگیری از double counting حذف شدند؛
- ادبیات پس از cutoff 2026-08-13: بررسی نشده است.

### محدودیت استقلال

ممیزی‌ها با role separation انجام شده‌اند، اما چند عامل نرم‌افزاری با زیرساخت مشابه، داوری مستقل انسانی یا peer review نیستند. عبارت `independent audit` در این سند به استقلال عملیاتی داخل برنامه اشاره دارد.

### محدودیت این synthesis

این گزارش claimهای موجود را بازصورت‌بندی و تجمیع می‌کند. هیچ برهان تازه، certificate تازه یا arithmetic replay تازه در آن ایجاد نشده است. اگر اختلافی میان این گزارش و artifact canonical رخ دهد، artifact hash-bound منبع مقدم است.

## 18. دفتر منابع canonical و SHA-256

مسیرها نسبت به ریشهٔ canonical هستند.

| شناسه | مسیر | SHA-256 | اندازه |
|---|---|---|---:|
| S01 | `09_audits/runs/20260806T192619Z__P07__F1-X__piis-r02-terminal-scope-symbolic-claim-audit__r01/03_output/claim_ledger.json` | `8cae540043592ba1c161d9cd3e97706adc0a00ccc203f0efce9f1e21ff2c807b` | 16133 |
| S02 | `09_audits/runs/20260806T224218Z__P07__F1-X__n8-r01-periodic-aperiodic-symbolic-claim-audit__r01/03_output/claim_ledger.json` | `a673a04f0d34f7d9a5946d4ee7c81f21e00a11788abfadbfb18212794b3033b7` | 11231 |
| S03 | `09_audits/runs/20260807T010426Z__P07__F1-X__n8-r01-periodic-divisibility-symbolic-claim-audit__r01/03_output/claim_ledger.json` | `7b6a4c45a339e91c5d322aff41b96f37e3b99c87454cacde9d89ccf6269089b1` | 14737 |
| S04 | `09_audits/runs/20260807T031557Z__P07__F1-X__n8-pd-core-r01-envelope-symbolic-claim-audit__r01/03_output/claim_ledger.json` | `1a6723d4d662b78e8f58024e5e0791d96a84027f9930497aed9353bcd77e63fd` | 12393 |
| S05 | `00_governance/automation/history/P7_PIIS_R02_AUDIT_PASS_t_2f1cf076.json` | `d7121d62377c3de5856d7cb7eb438e08286ccbeb9b521d06b68e76c983cb3efe` | 6067 |
| S06 | `00_governance/automation/history/P7_N8_R01_AUDIT_PASS_t_5e456cc6.json` | `951a5ce513776156af0a392df8b473d87a07b098d9c23f50c5365abccddd1183` | 6267 |
| S07 | `00_governance/automation/history/P7_N8_PERIODIC_DIVISIBILITY_R01_AUDIT_PASS_t_f4825c9b.json` | `995f08dfd3649505f70065e7a716a19f4998c7118f8d2f2fe097c8b1b0f5020f` | 7094 |
| S08 | `00_governance/automation/history/P7_N8_PD_CORE_R01_ENVELOPE_AUDIT_PASS_t_daa3aee6.json` | `2105c03ca9d27ab7bb41b52d56633293e9b85e08e25da3060191120690a37a39` | 9151 |
| S09 | `00_governance/automation/workshops/runs/20260820T130332Z__W02__graph-guided-identity-recovery__r08/03_output/results/T01_n05-auditor_RESULT.json` | `7f6f6361d381bb8006f2a017a7d9f6536ac08b2dfb9949c34da8ae25475fed51` | 8706 |
| S10 | `00_governance/automation/workshops/runs/20260820T130332Z__W02__graph-guided-identity-recovery__r08/03_output/results/T01_n06-readiness_RESULT.json` | `8bd428be2074af064bd8486bfffe24745189c9761a0e3e7c2f57be11984474f4` | 5163 |
| S11 | `00_governance/automation/workshops/runs/20260820T212243Z__W02__autonomous-successor-candidate__r40/03_output/AUDIT_REPORT_t_7f6831cf.json` | `2fd24ee1b93d501970f6f8b8682387333f9a59f8bb273a1a484f9b1e428ce343` | 12678 |
| S12 | `00_governance/automation/workshops/runs/20260821T094740Z__W02__autonomous-successor-runtime__r03/03_output/AUDIT_REPORT_t_bed5d6aa.json` | `2c00d81cd94c33583dd0b29219b9df1af7ed69ee92de8884262316b446a99da2` | 16164 |
| S13 | `00_governance/automation/workshops/runs/20260821T094740Z__W02__autonomous-successor-runtime__r03/03_output/AUDIT_REPLAY_t_bed5d6aa.json` | `56dfefa930e831ff4be5adcb4d8b3756e15e7926dd195c8b6fb86c63acdfc84a` | 7565 |
| S14 | `10_readiness/runs/20260821T094740Z__W02__autonomous-successor-runtime__r03/READINESS_ASSESSMENT_t_304c3735.json` | `5500e78716e51880e1300d1480c8df25c061cfe3fa146d43cef1cbe967140dc7` | 50992 |
| S15 | `09_audits/runs/20260815T054805Z__W01__hermes-ideation-workshop__round-04__r01/03_output/FOLLOWUP_AUDIT_REPORT.json` | `85853ee5d3581c9a8f42b670c7b2c506ffc97ce0dd649e7bbfc9f95c877ccaa7` | 15783 |
| S16 | `09_audits/runs/20260815T102834Z__W01__hermes-ideation-workshop__round-05__r01/03_output/RESCOUT_AUDIT_REPORT.json` | `d359032cca84103e885fa9f80bbb4f820fa8d09a490297831ff4f52ba8bc87df` | 13265 |
| S17 | `09_audits/runs/20260815T123353Z__W01__hermes-ideation-workshop__round-06__r01/03_output/RESCOUT_AUDIT_REPORT.json` | `3c2eb88e88ce3a94f6ea0f89674e48844a23842f65f632b1b0bb9d3335ab04d3` | 16392 |
| S18 | `09_audits/runs/20260815T123353Z__W01__hermes-ideation-workshop__round-06__r01/02_work/INDEPENDENT_REPLAY_RESULTS.json` | `74e2d889e181836fb59832f9e9edf4677ebb8c169f187ee2915a3b5c2684e5a4` | 10006 |

## 19. نتیجهٔ نهایی

قوی‌ترین دستاورد برنامه تا cutoff این گزارش، یک زنجیرهٔ coherent از exact semantics، canonical cycle reductions و envelopeهای محلی است که در Route E به یک فیلتر fixed-period واقعاً سخت‌تر رسیده است. این زنجیره برای پژوهش قابل‌استفاده است و چند معماری اشتباه را با obstruction دقیق حذف کرده است.

بااین‌حال هیچ edge جهان‌شمول به `F1_RAW` یا `R` بسته نشده است. دو theorem تازه و دشوار لازم‌اند: یک elimination هم‌زمان برای همهٔ periodهای نامحدود و یک mechanism نقطه‌ای غیرمدور برای مدار نادوره‌ای یک شروع مثبت ثابت. تا وقتی candidate تازه یکی از این دو cut را واقعاً کاهش ندهد، افزایش محاسبات یا تولید variantهای بیشتر را نباید پیشرفت اثباتی نامید.

**حکم نهایی سند:** مجموعهٔ حاضر شامل یافته‌های محلی قابل‌دفاع و obstructionهای پژوهشی ارزشمند است؛ حدس کولاتز همچنان باز است و proof candidate وجود ندارد.
