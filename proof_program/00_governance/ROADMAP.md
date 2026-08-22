# نقشهٔ راه فازبندی‌شده

این برنامه تضمین نمی‌کند proof پیدا شود. هدف آن بیشینه‌کردن ارزش اطلاعاتی، حذف سریع routeهای نامعتبر، استخراج lemmaهای محدود معتبر و تلاش نظام‌مند برای بستن decisive open cutهاست.

## درخت کلان

```text
P0 — snapshot و target lock مشترک
├── P1 — The Mind: obstruction-first discovery و representation tournament
└── P2 — scouting چندرشته‌ای sealed از همان P0
     (P1 و P2 در زمان اجرا خروجی یکدیگر را نمی‌بینند)

پس از seal:
P3 — انتخاب survivor و integration در صورت interaction واقعی؛ در غیر این صورت handoff صریح `no-genuine-integration-bypass`
P4 — freeze یک node/obligation نسخه‌دار و DAG update
├── obstruction/refutation → Audit → Archive
├── candidate نمادین → P7 Auditor
├── obligation-not-ready → بازگشت نسخه‌دار به P1/P3
└── obligation ماشینی → P5 Compiler → P6 Verifier → P7 Auditor

P8 — Readiness و تصمیم kill/rework/continue
├── decisive cut باز → P9 cycle handoff → P1/P2/P3 مناسب
└── root gate واقعاً pass → P10 external review/release candidate
```

## قرارداد فازها

| فاز | ورودی frozen | کار اصلی | خروجی اجباری | گیت |
|---|---|---|---|---|
| `P0 Baseline` | گزارش‌ها، artifactها، skillها و محیط فعلی | inventory، target/map lock، DAG، archive و common brief | snapshot، target card، node ledger، obstruction suite، `COMMON_BRIEF-v1`، detached gate attestation | بدون همهٔ اقلام یا identity نهایی: `NO_GO` |
| `P1 Discovery` | فقط handoff P0 | The Mind، morphology، obstruction-first، 3–6 representation و tournament | حداکثر 1–2 survivor، bridge deficit و falsifier | exact advantage و bridge viability لازم است |
| `P2 Multidisciplinary` | همان brief P0 | 4–8 memo مستقل sealed، synthesis غیرتلفیقی و ممیزی تازهٔ scope پس از seal | memoها، run manifest، dissent، synthesis و audit fixed | leakage، brief drift یا audit نشدن synthesis ⇒ rerun/NO_GO |
| `P3 Interdisciplinary` | survivorهای sealed P1/P2 | shared object، translation contract، interaction و deletion test | bridge lemmas، integration matrix، falsification result یا bypass صریح | نبود interaction واقعی ⇒ `no-genuine-integration-bypass` به P4، نه deadlock |
| `P4 Obligation freeze` | route/lemma candidate | یک statement نسخه‌دار، quantifier، dependency، acceptance و cut | node packet و DAG snapshot | هر semantic field مفقود ⇒ not ready |
| `P5 Compilation` | فقط machine-ready node | backend کوچک، exact reference، artifact و package | candidate artifact، manifest، TCB، resource ledger و verifier question | omission حسابداری یا binding ناقص ⇒ FAIL؛ هیچ proof verdict author-side |
| `P6 Verification` | bytes/hash fixed | checker مستقل، exact replay، mutation و scope | verifier verdict محدود | generator trusted نیست |
| `P7 Audit` | claim + verifier report یا symbolic packet | implication، quantifier، map، lifting و terminal audit | strongest surviving result و findings | earliest decisive failure تعیین شود |
| `P8 Readiness` | fixed audit/verifier reports | DAG/node ledger/update cut و release gate | readiness snapshot و priority | بدون درصد؛ root gate evidence-based |
| `P9 Iteration` | readiness handoff | kill، rework یا انتخاب cut بعدی | cycle plan نسخه‌دار | frozen bytes حفظ شوند |
| `P10 External` | فقط candidate عبورکرده از gate | diverse replay، human audit، manuscript/review | release package | peer/community status بیرونی است |

## شاخه‌های شروع

### F — first descent

- target مرکزی: `F1-X` برای **تمام liftهای** residueهای `{7,11,15}`، نه سه case متناهی؛
- `2^N-1` آزمون اجباری residue 15 است؛
- inverse-tree/rational-LP می‌تواند نتیجهٔ جزئی دقیق یا بازتولید `KL84` بدهد، اما `P6` یعنی پل counting-to-universal-coverage جدا و باز است؛
- ranking تازه باید بیرون کلاس no-go محدودِ finite state + bounded correction + globally bounded block باشد.

### E — failure modes

مسیر کامل به هر دو نیاز دارد:

```text
E0 AND E1(no nontrivial cycles) AND E2(no unbounded nonperiodic orbit)
```

کران چرخه یا حذف چرخه به‌تنهایی `E2` را نمی‌بندد.

### D — direct/new

هر route تازه باید از ابتدا root implication، coverage، transition، well-foundedness، lifting و dependencies را در DAG بیاورد. تغییر representation بدون theorem advantage route نیست.

### X — exploratory

ML، Markov، visualization، drift، phase pattern و محاسبهٔ محدود فقط برای hypothesis/falsification هستند تا وقتی promotion packet و audit مستقل ساخته شود.

## تغییر راهبردی پس از literature refresh ۲۰۲۶-۰۸-۱۳

بستهٔ canonical این بازبینی در
`01_knowledge_base/literature_refresh/runs/20260813T084539Z__KB__literature-refresh__chang-v6-crosswalk__r01`
است. اعتبار package فقط identity/provenance را می‌سنجد و هیچ ادعای ریاضی را خودکار
وارد state نمی‌کند.

- تولید خام paradigm یا sibling شماره‌دار متوقف می‌شود؛ سه zero-survivor هم‌خانواده
  literature hold می‌سازد.
- در major branch pivot، ورود منبع کاربر، کهنه‌شدن cutoff و پیش از readiness/publication
  یک freshness gate لازم است.
- prior-art crosswalk، عدم تکرار، target باز، falsifier و theorem advantage دقیق پیش از
  هر dispatch اجباری‌اند.
- اولویت علمی با bridge نقطه‌ای از model/ensemble/`Z₂` به یک شروع مثبت ثابت است؛
  varying-start cylinder، Haar-a.e.، density-one و average drift این node را نمی‌بندند.
- cycle و unbounded aperiodic divergence دو شاخهٔ مستقل‌اند. حذف چرخه جای حذف شاخهٔ
  غیردوره‌ای را نمی‌گیرد.
- Lean و computation فقط node محدود خود را می‌بندند: Collatz Lab یک no-go حسابی محدود
  و Barina یک بررسی متناهی تا `n < 2^71` است.
- مسیرهای refuted/strategy-blocked/duplicate backlog زنده نیستند. بازکردن دوبارهٔ آنها
  فقط با mechanism تازه و مزیت قضیه‌ای قابل سنجش مجاز است.

Decisive open cut فعلی:
`OBL-MODEL-TO-FIXED-POSITIVE-POINTWISE-LIFT`، با دو مصرف‌کنندهٔ مستقل
`OBL-APERIODIC-POSITIVE-IMAGE-EXCLUSION` و `OBL-PERIODIC-UNIFORM-CYCLE-EXCLUSION`.
تا بسته‌شدن این cut، `R/F0/F1/F1-X` باز، `proof_candidate=none` و
`root_release_gate=FAIL` می‌مانند.
