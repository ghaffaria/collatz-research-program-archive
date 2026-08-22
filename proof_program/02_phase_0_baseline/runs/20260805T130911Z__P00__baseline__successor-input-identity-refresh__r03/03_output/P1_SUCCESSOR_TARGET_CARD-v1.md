# P1 SUCCESSOR TARGET CARD v1

- target_cycle: `OBJ-002-F1X-VALUATION-CHECKPOINT-TOTALITY-TRIAGE`
- card_version: `v1`
- status: `prepared-for-freeze; mathematical obligation open`
- p1_launch_started: `false`

## Raw Collatz map

```text
C(n)=n/2       اگر n زوج باشد
C(n)=3n+1      اگر n فرد باشد
```

## F1-X

```text
برای هر n>1 با
n mod 16 ∈ {7,11,15}
عددی k≥1 وجود دارد که
C^k(n)<n.
```

تمام liftهای

```text
n=16q+r
q≥0
r∈{7,11,15}
```

در scope هستند.

## Obligation aliases

```text
OBL-F1X-VALUATION-RENEWAL-v1
OBL-P2-S02-TOTALITY-v1
```

برای هر n فرد و بزرگ‌تر از 1 در این سه کلاس تعریف کن:

```text
m_0 = n
a_i = v2(3m_i+1)
m_{i+1} = (3m_i+1)/2^{a_i}
A_j = Σ_{i<j} a_i
```

obligation:

```text
برای هر چنین n، عددی j≥1 وجود دارد که:

m_j=1

یا

3^j · 2^{A_j} > 10^j
```

هیچ کران یکنواخت یا سراسری برای j فرض نمی‌شود.

## Raw-map bridge موردنیاز

```text
K_j = Σ_{i<j}(1+a_i)
C^{K_j}(n)=m_j<n
```

## محدودیت‌های claim

- checkpoint فقط یک شرط کافی برای F1-X است؛
- معادل‌بودن checkpoint با F1-X ادعا نمی‌شود؛
- شکست checkpoint به‌تنهایی ابطال F1-X نیست؛
- obligation همچنان open است؛
- هیچ node ریاضی با آماده‌سازی target card بسته نمی‌شود.

## falsifierهای اجباری

1. خانوادهٔ نمادین `n_N=2^N-1` برای N دلخواه؛
2. اثبات اینکه برای N فرد، پایان نخستین all-odd renewal الزاماً checkpoint را فعال نمی‌کند؛
3. odd-only witness: `7→11→17→13` که renewal نخست هنوز `13>7` است؛
4. raw witness: `27→82→41→124→62→31` که renewal طبیعی هنوز به زیر 27 نرسیده است؛
5. liftهای متفاوت از یک residue یکسان؛
6. هر سه کلاس 7، 11 و 15 modulo 16؛
7. raw-map expansion، original-start descent و terminal bridge؛
8. exceptional-set analysis و تفاوت density/probability با universal coverage.

## ممنوعیت‌های ارتقا

- نبود counterexample تا یک bound؛
- bounded search یا finite experiment؛
- average یا negative drift؛
- probability one یا density one؛
- genericity دوبعدی یا 2-adic؛
- توافق عامل‌ها؛
- بررسی minimum representative؛
- موفقیت فقط روی `2^N-1`.

معماری زیر نباید احیا شود:

```text
finite-state + bounded correction + globally bounded block length
```

## provenance declaration

```text
این target از P2 predecessor و obligation ثبت‌شدهٔ S02 انتخاب شده است.
کشف مستقل P1 محسوب نمی‌شود.
context آیندهٔ P1 فقط target card پاک‌سازی‌شده را می‌بیند و raw memo،
synthesis، audit، predecessor outputs، P3 proposal یا desired verdict
را دریافت نمی‌کند.
```

این target card در این task فقط آماده و freeze می‌شود؛ workflow ریاضی آن اجرا نمی‌شود.

## وضعیت ریاضی ثابت

```text
F1-X=open
F1=open
R=open
proof_candidate=none
root_release_gate=FAIL
```

