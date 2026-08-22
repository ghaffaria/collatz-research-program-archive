# کاتالوگ کامل نوآوری‌ها و میراث علمی برنامهٔ کولاتز

تاریخ قطع: **2026-08-21**. این کاتالوگ «نتیجهٔ محلی»، «ابزار»، «مانع روش»،
«ایدهٔ خام» و «ادعای ریشه» را از هم جدا نگه می‌دارد. برچسب
`APPARENTLY_NOVEL` فقط حاصل جست‌وجوی محدودِ ثبت‌شده است و گواه تقدم نیست.

## پوشش exhaustiveness

- `inventory/PROJECT_FILE_INVENTORY.jsonl`: 11,364 فایل تاریخی، 6,363,510,827
  بایت، با مسیر/اندازه/SHA-256؛ سه ریشهٔ self-generating مربوط به همین اختتام
  عمداً مستثنا و با manifestهای مستقل پوشش داده شده‌اند.
- `inventory/RAW_W1_EVIDENCE_INDEX.jsonl`: هر 1,456 رکورد دفتر W1، همراه با
  شمارهٔ خط و hash رکورد. این‌ها ترکیب‌های workshop هستند و 1:1 با قضیه یا
  نوآوری مستقل متناظر نیستند.
- `inventory/NORMALIZED_W2_IDEA_INDEX.jsonl`: هر 5 رکورد منبع W2، شامل 2
  `record_id` متمایز و تکرارهای provenance-preserving.
- `inventory/AUDITED_CLAIM_INDEX.jsonl`: هر 24 claim از پنج claim-ledger
  ممیزی‌شدهٔ اولیه.

بنابراین چیزی از دفترهای خام حذف نشده است؛ اما فقط خانواده‌های علمی متمایز و
قابل‌تفسیر در 30 مدخل زیر «نوآوری» شمرده شده‌اند. رکورد خامِ بدون ممیزی، claim
انتشاری محسوب نمی‌شود.

## کاتالوگ claim-by-claim

### C01 — سیلندر دقیق وارون برای واژهٔ valuation

- **دسته/تعریف دقیق:** لم نمادین؛ برای یک prefix متناهی از
  `a_i=v2(3x_i+1)`، تکرار affine یک کلاس ماندهٔ دقیق برای شروع‌های سازگار می‌دهد.
- **منبع canonical:** `09_audits/runs/20260806T192619Z__P07__F1-X__piis-r02-terminal-scope-symbolic-claim-audit__r01/03_output/claim_ledger.json`.
- **وضعیت:** `AUDIT_PASS_LOCAL_SYMBOLIC`؛ به ریشه تعمیم ندارد.
- **نوآوری/اطمینان:** `REDISCOVERED_EQUIVALENT / high`؛ هم‌پوشانی قوی با
  affine iterate و inverse-congruence کلاسیک.
- **مقاله:** خیر؛ فقط زمینه. **دلیل:** نتیجهٔ کلاسیک است.
- **وابستگی/محدودیت:** map lock و integrality/positivity؛ یک واژهٔ valuation
  به‌تنهایی چرخه نمی‌سازد.

### C02 — terminal-depth mask و بازسازی prefix

- **دسته/تعریف:** corollary؛ حالت‌هایی را که prefix به `1` رسیده یا سایهٔ
  terminal ایجاد می‌کنند جدا می‌کند و prefix سازگار را دقیق بازسازی می‌کند.
- **منبع:** همان ledgerِ C01، claimهای terminal-scope.
- **وضعیت:** `AUDIT_PASS_LOCAL_SYMBOLIC`.
- **نوآوری:** `KNOWN_COROLLARY / high`.
- **مقاله:** خیر؛ جلوگیری از خطای معناشناختی است نه contribution اصلی.
- **وابستگی:** C01 و قرارداد صریح `S_ODD(1)=1`.

### C03 — diagonal سازگار 2-adic

- **دسته/تعریف:** ساخت 2-adic؛ cylinderهای سازگارِ prefixهای یک واژهٔ نامتناهی
  یک نقطهٔ 2-adic تعیین می‌کنند.
- **منبع:** ledgerِ C01.
- **وضعیت:** `AUDIT_PASS_2ADIC_ONLY`؛ positive-integer realization تضمین نمی‌شود.
- **نوآوری:** `REDISCOVERED_EQUIVALENT / high`؛ در چارچوب conjugacy/coding
  2-adic کلاسیک.
- **مقاله:** خیر. **محدودیت:** نقطهٔ 2-adic الزاماً عدد صحیح مثبت نیست.

### C04 — واژهٔ نامتناهی terminalized

- **دسته/تعریف:** لم scope؛ اگر مدار به `1` برسد، valuation wordِ terminalized
  پس از آن `2,2,...` است.
- **منبع:** ledgerِ C01.
- **وضعیت:** `AUDIT_PASS_ELEMENTARY`.
- **نوآوری:** `KNOWN_COROLLARY / high`.
- **مقاله:** خیر؛ صرفاً قفل semantics.
- **وابستگی:** تعریف map در C02.

### C05 — recoding بودجهٔ valuation

- **دسته/تعریف:** ابزار جبری؛ برای چرخهٔ odd-only با دورهٔ `p`، مجموع
  `A=sum a_i` و رابطهٔ `2^A>3^p` بودجهٔ نمایی را تعیین می‌کند.
- **منبع:** `09_audits/runs/20260806T224218Z__P07__F1-X__n8-r01-periodic-aperiodic-symbolic-claim-audit__r01/03_output/claim_ledger.json`.
- **وضعیت:** `AUDIT_PASS_LOCAL`.
- **نوآوری:** `REDISCOVERED_EQUIVALENT / high`.
- **مقاله:** فقط notation کلاسیک.
- **محدودیت:** شاخهٔ periodic را از aperiodic جدا می‌کند ولی هیچ‌یک را نمی‌بندد.

### C06 — compiler دوره‌ای و split دوره‌ای/نادوره‌ای

- **دسته/تعریف:** reduction؛ واژهٔ valuation دوره‌ای را به معادلهٔ صحیح cycle
  و شاخهٔ نادوره‌ای را به obligation جدا تبدیل می‌کند.
- **منبع:** ledgerِ C05.
- **وضعیت:** `AUDIT_PASS_REDUCTION`; دو cut ریشه بازند.
- **نوآوری:** `REDISCOVERED_EQUIVALENT / high`.
- **مقاله:** فرمول cycle فقط به‌عنوان پیش‌نیاز.
- **وابستگی:** positivity، divisibility و exact closure؛ periodic reduction
  دربارهٔ E3A چیزی ثابت نمی‌کند.

### C07 — round trip حساب چرخه و فرم مقسوم‌علیه

- **دسته/تعریف:** هویت؛
  `n_0(2^A-3^p)=sum_j 3^(p-1-j)2^(a_0+...+a_{j-1})` و بازسازی دوری.
- **منبع:** `09_audits/runs/20260807T010426Z__P07__F1-X__n8-r01-periodic-divisibility-symbolic-claim-audit__r01/03_output/claim_ledger.json`.
- **وضعیت:** `AUDIT_PASS_SYMBOLIC`.
- **نوآوری:** `REDISCOVERED_EQUIVALENT / high`.
- **مقاله:** خیر، جز اشارهٔ محدود به exact closure.
- **محدودیت:** divisibility لازم است؛ relaxed words می‌توانند off-image باشند.

### C08 — نرمال‌سازی primitive/minimum و equivalence دوران‌ها

- **دسته/تعریف:** ابزار canonicalization؛ انتخاب دوران با کمینهٔ یکتا و حذف
  توان‌های واژه برای period کمینه.
- **منبع:** ledgerِ C07.
- **وضعیت:** `AUDIT_PASS_LOCAL`.
- **نوآوری:** `KNOWN_COROLLARY / high`.
- **مقاله:** خیر؛ استانداردسازی است.
- **وابستگی:** وجود یک cycle مثبت واقعی؛ روی واژهٔ آزاد کافی نیست.

### C09 — کمینهٔ یکتا، `b_0=1` و نامساوی‌های prefix

- **دسته/تعریف:** لم‌های normalized cycle دربارهٔ valuation اول و partial sums.
- **منبع:** ledgerِ C07.
- **وضعیت:** `AUDIT_PASS_LOCAL`.
- **نوآوری:** `KNOWN_COROLLARY / medium-high`.
- **مقاله:** فقط در صورت نیازِ اثباتی؛ در draft نهایی حذف شده است.
- **محدودیت:** هیچ elimination همهٔ دوره‌ها نمی‌دهد.

### C10 — exact cocycle و envelope حالت‌های متمایز (Route D)

- **دسته/تعریف:** لم دینامیکی؛ برای prefix واقعی injective/no-descent، مرتب‌سازی
  حالت‌های فرد واقعی کران `P_m(s)=prod_{r<s}(3+1/(m+2r))` می‌دهد.
- **منبع:** `00_governance/automation/workshops/runs/20260820T212243Z__W02__autonomous-successor-candidate__r40/03_output/AUDIT_REPORT_t_7f6831cf.json`.
- **وضعیت:** `VALID_LOCAL_RESULT`.
- **نوآوری:** `KNOWN_COROLLARY / medium`؛ بسته‌بندی ممکن است مستقل باشد ولی
  اجزا کلاسیک‌اند.
- **مقاله:** به‌عنوان comparison و لم پشتیبان.
- **محدودیت:** stateهای متمایز و clock دقیق؛ E3P-ALL و E3A باز.

### C11 — مجموعهٔ متناهی fixed-period در Route D

- **دسته/تعریف:** corollary؛ برای هر `p` ثابت، کمینهٔ cycle در مجموعهٔ متناهی
  تعریف‌شده با `2^alpha_p<=P_m(p)` است.
- **منبع:** auditِ C10.
- **وضعیت:** `VALID_LOCAL_FIXED_P`.
- **نوآوری:** `KNOWN_COROLLARY / high`؛ fixed-period finiteness کلاسیک است.
- **مقاله:** فقط برای قیاس با Route E.
- **محدودیت:** bound با `p` نامحدود است؛ اجتماع finiteها finite نیست.

### C12 — congruence برای run با valuation یک

- **دسته/تعریف:** خانوادهٔ هم‌نهشتی؛ prefixهای `a_i=1` با کلاس‌های `-1`
  modulo توان‌های دو و فرمول affine صریح.
- **منبع:** `09_audits/runs/20260807T031557Z__P07__F1-X__n8-pd-core-r01-envelope-symbolic-claim-audit__r01/03_output/claim_ledger.json`.
- **وضعیت:** `AUDIT_PASS_LOCAL`.
- **نوآوری:** `REDISCOVERED_EQUIVALENT / medium-high`.
- **مقاله:** فقط به‌صورت construction در اثبات، نه claim اولویت.
- **محدودیت:** یک prefix طولانی، مدار واگرا نیست.

### C13 — کران هارمونیک prefix در Route D

- **دسته/تعریف:** تحلیل مجانبی؛ محصول normalized روی کوچک‌ترین اعداد فرد رشد
  هارمونیک دارد و boundهای fixed-period یکنواخت نمی‌مانند.
- **منبع:** auditِ C10.
- **وضعیت:** `VALID_LOCAL_OBSTRUCTION`.
- **نوآوری:** `APPARENTLY_NOVEL / low-medium`.
- **مقاله:** زمینهٔ theoremهای عمیق‌تر؛ headline نیست.
- **محدودیت:** فقط ناتوانی یک envelope را نشان می‌دهد.

### C14 — envelope مرتب‌شده بر survivorهای واقعی (Route E)

- **دسته/تعریف:** قضیه؛ `C_{m,L}` اعداد فردی است که `L` گام بالای `m`
  می‌مانند؛ order statistics آن محصول هر segment واقعیِ متمایز را از بالا محدود
  می‌کند.
- **منبع:** `00_governance/automation/workshops/runs/20260821T094740Z__W02__autonomous-successor-runtime__r03/03_output/AUDIT_REPORT_t_bed5d6aa.json`.
- **وضعیت:** `VALID_LOCAL_RESULT` و finite replay مستقل.
- **نوآوری:** `APPARENTLY_NOVEL / medium`.
- **مقاله:** بله، نتیجهٔ اصلی 1.
- **وابستگی:** endpoint-complete window، distinctness و independent sorting؛
  priority انسانی لازم.

### C15 — مجموعهٔ متناهی `K_p`

- **دسته/تعریف:** corollary؛ minimum هر cycle با period ثابت `p` در
  `K_p={m:m in C_{m,p}, 2^alpha_p<=Q_{m,p}(p)}` و `K_p` زیرمجموعهٔ
  candidateهای Route D است.
- **منبع:** auditِ C14.
- **وضعیت:** `VALID_LOCAL_FIXED_P`.
- **نوآوری:** `APPARENTLY_NOVEL / medium` نسبت به survivor ordering؛ اصل finiteness
  جدید نیست.
- **مقاله:** بله با قید fixed `p`.
- **محدودیت:** هیچ bound یکنواخت برای همهٔ `p` ارائه نمی‌کند.

### C16 — شاهد strict دقیق `(p,m)=(5,27)`

- **دسته/تعریف:** computation exact؛ survivorها `[27,31,41,47,55]`،
  `Q=377152/1485<256` ولی `P=130727680/509733>256`.
- **منبع:** replayِ `.../AUDIT_REPLAY_t_bed5d6aa.json` و
  `evidence/CLAIM_REGRESSION.json` این release.
- **وضعیت:** `VERIFIED_FINITE_COMPUTATION`.
- **نوآوری:** `APPARENTLY_NOVEL / medium-high`.
- **مقاله:** بله، مثال exact.
- **محدودیت:** candidate حذف‌شده یک theorem جهان‌شمول نیست؛ segment 27 بسته نمی‌شود.

### C17 — خانوادهٔ Mersenne با prefix صعودی دلخواه

- **دسته/تعریف:** obstruction family برای آزمون‌های fixed horizon؛ برای
  `n_N=2^N-1`، `T_HALF^j(n_N)=3^j2^(N-j)-1` تا `j<=N`.
- **منبع:** `09_audits/runs/20260815T054805Z__W01__hermes-ideation-workshop__round-04__r01/03_output/FOLLOWUP_AUDIT_REPORT.json`.
- **وضعیت:** `AUDIT_PASS_PARAMETRIC_IDENTITY`.
- **نوآوری:** `REDISCOVERED_EQUIVALENT / high`؛ شناخته/folklore.
- **مقاله:** خیر؛ construction هم‌خانواده فقط در اثبات no-go آمده است.
- **محدودیت:** این خانواده counterexample به کولاتز یا rank نامحدود نیست.

### C18 — سه خانوادهٔ landing به Mersenne

- **دسته/تعریف:** خانواده‌های exact برای residueهای `7,11,15 mod 16` با
  فرمول‌های پارامتری و landing پس از 4، 3 و 0 گام.
- **منبع:** auditِ C17.
- **وضعیت:** `AUDIT_PASS_BOUNDED_FAMILY_SCOPE`.
- **نوآوری:** `NOVELTY_UNRESOLVED / low`.
- **مقاله:** خیر؛ specialist priority و صورت‌بندی مستقل لازم است.
- **محدودیت:** فقط fixed-horizon/finite-observationهای مشخص را می‌زند.

### C19 — no-go عمق ثابت survival

- **دسته/تعریف:** قضیهٔ روش؛ برای `L` ثابت و `m=2^(L+1)-1`، progression
  `z_r=2^(L+1)(r+1)-1` survivor می‌دهد و normalized product واگراست؛ پس
  طول‌های دلخواه از necessary test عبور می‌کنند.
- **منبع:** auditِ C14 و obligation تطبیقی C24.
- **وضعیت:** `VALID_SYMBOLIC_METHOD_OBSTRUCTION`.
- **نوآوری:** `APPARENTLY_NOVEL / medium`.
- **مقاله:** بله، نتیجهٔ اصلی 2.
- **محدودیت:** واژهٔ «false positive» مجاز نیست؛ منفی‌بودن candidate ثابت نشده.

### C20 — نامحدودبودن boundهای fixed-period

- **دسته/تعریف:** obstruction؛ خانوادهٔ boundهای `V_p`/`K_p` با رشد `p`
  یکنواختاً کراندار نیست.
- **منبع:** auditهای C10 و C14.
- **وضعیت:** `VALID_LOCAL_OBSTRUCTION`.
- **نوآوری:** `KNOWN_COROLLARY / high`.
- **مقاله:** در limitations، نه claim اصلی.
- **محدودیت:** نامحدودبودن bound به وجود cycle دلالت ندارد.

### C21 — شکست all-lift برای quotientهای residue

- **دسته/تعریف:** counterexample؛ دو lift با residue/parity یکسان می‌توانند
  successor یا survival متفاوت داشته باشند؛ representative کمینه جای همهٔ liftها نیست.
- **منبع:** auditِ C14.
- **وضعیت:** `VALID_LOCAL_COUNTEREXAMPLE`.
- **نوآوری:** `KNOWN_COROLLARY / high`.
- **مقاله:** خیر؛ در excluded/methodology ثبت می‌شود.
- **محدودیت:** quotient غنی‌تر یا bridge all-lift را رد نمی‌کند.

### C22 — no-go scheduler متناهی و FSM cut

- **دسته/تعریف:** قضیهٔ automata؛ scheduler قطعی finite-state روی ورودی ثابت
  productive نمی‌تواند rank وابسته فقط به configuration متناهی را در همهٔ cutها
  strict-decreasing کند؛ نسخهٔ windowed تحت premise `PC_B` تقویت می‌شود.
- **منبع:** `09_audits/runs/20260815T123353Z__W01__hermes-ideation-workshop__round-06__r01/03_output/RESCOUT_AUDIT_REPORT.json`.
- **وضعیت:** `VALID_LOCAL_RESULT_WITH_EXPLICIT_PREMISE`.
- **نوآوری:** `NOVELTY_UNRESOLVED / low`.
- **مقاله:** خیر؛ به manuscript دیگری و بررسی automata نیاز دارد.
- **محدودیت:** حافظهٔ نامحدود، state عددی دقیق و termination کولاتز را پوشش نمی‌دهد.

### C23 — family-kill متناهی MEXIT

- **دسته/تعریف:** exhaustive combinatorial no-go؛ در specification منجمدِ 6
  feature/18 guard/156 code، سلول `O111→O111` همهٔ codeها را به idempotent فاقد
  `DOWN` می‌برد.
- **منبع:** audit و replay دور 06 C22.
- **وضعیت:** `VALID_FINITE_FAMILY_KILL`; candidate کلی `INCOMPLETE`.
- **نوآوری:** `NOT_COMPARABLE / low`.
- **مقاله:** خیر؛ grammar/parser و 324 record ادعاشده موجود نبود.
- **محدودیت:** SCT عمومی یا همهٔ rankingها را رد نمی‌کند.

### C24 — no-go تطبیقی shallow independent-factorwise

- **دسته/تعریف:** قضیه؛ اگر `H=2^(L+1)<=ln(p+1)/(4ln2)` و عمق‌های متناهی
  مستقل حداکثر `L` باشند، `m=H-1` همهٔ `Q_{m,d}(p)`ها و Route-D normalized
  comparison را عبور می‌دهد.
- **منبع:** `06_obligations/runs/20260821T143302Z__P04__E3P__adaptive-shallow-factorwise-nogo-v3__r01/03_output/OBLIGATION_PACKET.md` و audit متناظر P7.
- **وضعیت:** `AUDIT_PASS_SYMBOLIC_METHOD_CLASS`.
- **نوآوری:** `APPARENTLY_NOVEL / medium-high`.
- **مقاله:** بله، نتیجهٔ اصلی 3.
- **محدودیت:** factorهای مستقل؛ exact closure/joint predicates خارج scope. `m`
  فقط non-excluded candidate است، نه cycle و نه نمونهٔ منفی اثبات‌شده.

### C25 — مانع ضروری `log_2 log p`

- **دسته/تعریف:** corollary؛ برای پرهیز از construction C24 در همان subclass،
  `2^L>ln(p+1)/(8ln2)` و بنابراین `L>=log_2 log p-O(1)` لازم است.
- **منبع:** obligation/auditِ C24.
- **وضعیت:** `AUDIT_PASS_NECESSARY_NOT_SUFFICIENT`.
- **نوآوری:** `APPARENTLY_NOVEL / medium-high`.
- **مقاله:** بله، با qualifier دقیق subclass.
- **محدودیت:** sufficiency یا cycle exclusion از آن نتیجه نمی‌شود.

### C26 — طرح‌های joint predicate اخیر

- **دسته/تعریف:** سه candidate برای ordered joint survivor، valuation closure و
  reconstruction relaxation.
- **منبع:** `03_discovery/runs/20260821T154353Z__P01__E3P__joint-cycle-predicate-theorem-design__r01/03_output/`.
- **وضعیت:** `INCOMPLETE_OR_TARGET_EQUIVALENT`; نتیجهٔ surviving ندارد.
- **نوآوری:** `NOT_COMPARABLE / high` چون claim معتبر نهایی نیست.
- **مقاله:** خیر؛ در rejected ledger.
- **محدودیت:** یا همان target را بازنویسی می‌کند یا bridge قابل‌اثبات ندارد.

### C27 — تفکیک رسمی periodic و aperiodic در proof-obligation DAG

- **دسته/تعریف:** زیرساخت علمی؛ root به دو cut مستقل E3P-ALL و E3A و edgeهای
  bridge تجزیه می‌شود تا حذف چرخه جای اثبات convergence ننشیند.
- **منبع:** `10_readiness/`، claim-ledgerهای C05--C07 و closureهای W2.
- **وضعیت:** `OPERATIONALLY_VALID_TRACEABILITY_TOOL`; هر دو cut باز.
- **نوآوری:** `NOT_COMPARABLE / high`؛ innovation فرایندی است، نه قضیه.
- **مقاله:** خیر.
- **محدودیت:** DAG اثبات نیست و technical PASS گرهٔ باز را نمی‌بندد.

### C28 — map registry و raw/half/odd clock accounting

- **دسته/تعریف:** زیرساخت معناشناختی؛ `C_RAW`, `T_HALF`, `S_ODD` و terminal
  conventionها را hash-bound می‌کند تا شمارش گام یا valuation مخلوط نشود.
- **منبع:** نسخهٔ hash-bound در `09_audits/runs/20260815T123353Z__W01__hermes-ideation-workshop__round-06__r01/00_input/COLLATZ_MAP_REGISTRY_V1.json` و نسخه‌های ورودی ممیزی.
- **وضعیت:** `CANONICAL_GOVERNANCE_ASSET`.
- **نوآوری:** `NOT_COMPARABLE / high`.
- **مقاله:** فقط تعریف `S_ODD`؛ زیرساخت منتشر نمی‌شود.
- **محدودیت:** registry صحت theorem را به‌تنهایی تضمین نمی‌کند.

### C29 — پروتکل certificate/replay و provenance immutable

- **دسته/تعریف:** زیرساخت بازتولید؛ source hash، manifest، role separation،
  exact arithmetic replay و ممنوعیت promotion از finite PASS به proof.
- **منبع:** `RUN_PROTOCOL.md`، audit/replayهای C14/C22 و این release.
- **وضعیت:** `OPERATIONALLY_VALID`; استقلال انسانی نیست.
- **نوآوری:** `NOT_COMPARABLE / high`.
- **مقاله:** ancillary exact verifier و reproducibility section.
- **محدودیت:** replay محاسباتی جای اثبات نمادی یا peer review را نمی‌گیرد.

### C30 — دفترهای evidence خام W1 و normalized W2

- **دسته/تعریف:** زیرساخت ایده‌پردازی/ردیابی؛ 1,456 رکورد W1 و 5 رکورد منبع W2
  با provenance و disposition.
- **منبع:** سه index exhaustiveness ابتدای این سند.
- **وضعیت:** W1 غالباً `NOT_AUDITED/NOT_ADMISSIBLE`; W2 دو نتیجهٔ متمایز
  normalized دارد.
- **نوآوری:** `NOT_COMPARABLE / high`.
- **مقاله:** خیر؛ فقط claimهای C10 و C14/C24 که audit مستقل دارند وارد شدند.
- **محدودیت:** تعداد رکورد، تعداد theorem یا میزان پیشرفت اثباتی نیست.

## ماتریس تکمیل فیلدهای الزامی

در زیر، `statement ساده` برای خوانندهٔ غیرپروژه‌ای و `statement رسمی` هستهٔ
quantified/فرمولی است. ستون‌های novelty، نزدیک‌ترین سابقه، confidence، تصمیم
مقاله و دلیل آن در subsection هم‌شناسه در بالا آمده‌اند. هیچ `اثر بر ریشه`ای
بیش از `NONE` وجود ندارد.

| ID | statement ساده | statement رسمی فشرده | نوع | نخستین artifact | قوی‌ترین artifact | scope / اثر بر ریشه | رابطه | کلیدواژهٔ ادبیات |
|---|---|---|---|---|---|---|---|---|
| C01 | یک valuation prefix شروع‌ها را در یک کلاس مانده قفل می‌کند | affine iterate یک residue یکتا modulo `2^A` می‌دهد | lemma | A01 | A02 | prefix finite / NONE | پایهٔ C02--C04 | parity vector; inverse congruence; 2-adic cylinder |
| C02 | رسیدن به 1 باید از nonterminal prefix جدا شود | terminal mask دقیقاً shadowهای پس از `S(1)=1` را علامت می‌زند | lemma | A01 | A02 | terminalized prefix / NONE | وابسته C01 | terminalized Collatz; totalized semantics |
| C03 | prefixهای سازگار یک نقطهٔ 2-adic می‌سازند | nested cylinders دارای diagonal limit در `Z_2` هستند | reduction | A01 | A02 | 2-adic only / NONE | وابسته C01 | 2-adic conjugacy; parity sequence |
| C04 | word یک orbit ختم‌شده پس از 1 ثابت می‌شود | پس از hitting time، `a_j=2` برای همهٔ `j` بعدی | lemma | A01 | A02 | terminal orbit / NONE | وابسته C02 | terminal Collatz word; valuation tail |
| C05 | cycle یک بودجهٔ valuation دارد | `A=sum a_i` و `2^A>3^p` | reduction | A03 | A04 | fixed cycle / NONE | پایه C06 | cycle exponent; valuation budget |
| C06 | periodic و aperiodic دو obligation جدا هستند | periodic word به exact cycle equation compile می‌شود؛ aperiodic خارج آن است | reduction | A03 | A04 | typed split / NONE | پایه C07,C27 | periodic parity vector; aperiodic orbit |
| C07 | word چرخه باید معادلهٔ صحیح closure را پاس کند | `n_0(2^A-3^p)=B(a_0,...,a_{p-1})` | theorem identity | A05 | A06 | fixed word / NONE | پایه C08,C09 | Böhm Sontacchi formula; cycle divisibility |
| C08 | دوران و توان تکراری یک cycle را canonical می‌کند | unique minimum rotation و primitive rootِ word حفظ می‌شود | reduction | A05 | A06 | realized cycle / NONE | وابسته C07 | primitive Collatz cycle; cyclic word normalization |
| C09 | minimum cycle prefix constraints دارد | minimum normalization نتیجه می‌دهد `b_0=1` و prefix inequalities | lemma | A05 | A06 | realized cycle / NONE | وابسته C07,C08 | minimum cycle; partial sums |
| C10 | sourceهای واقعی متمایز محصول را محدود می‌کنند | `x_k/n <= 2^{-k}P_m(s)` | lemma | A07 | A08 | real finite prefix / NONE | predecessor C14 | Collatz product bound; distinct states |
| C11 | برای هر `p` ثابت candidate minimumها متناهی‌اند | `2^alpha_p<=P_m(p)` فقط برای finitely many `m` | corollary | A07 | A08 | fixed p / NONE | از C10؛ predecessor C15 | fixed-period cycle minimum bound |
| C12 | runهای valuation-one کلاس ماندهٔ صریح دارند | `x=2^kq-1` تا عمق مربوط formula affine دارد | lemma | A09 | A10 | finite run / NONE | construction C17,C19 | valuation-one run; congruence class |
| C13 | envelope ساده در طول نامحدود تضعیف می‌شود | `P_m(p)/3^p` دارای harmonic divergent lower comparison است | obstruction | A07 | A08 | method-local / NONE | زمینه C19,C24 | harmonic product; cycle envelope |
| C14 | sorting survivorهای واقعی envelope سخت‌تری می‌دهد | theorem `2^A_s<=Q_{m,L}(s)<=P_m(s)` | theorem | A11 | A12 | endpoint-complete segment / NONE | تقویت C10؛ پایه C15,C16 | survival set; order statistic product |
| C15 | survivor ordering یک `K_p` متناهی می‌دهد | minimum cycle با period `p` عضو `K_p` است | corollary | A11 | A12 | fixed p / NONE | از C14؛ subset C11 | finite survival candidate set |
| C16 | pair 27/5 بین دو envelope جدا می‌شود | `377152/1485<2^8<130727680/509733` | computation | A11 | A13 | one exact pair / NONE | strictness C14 نسبت C10 | Collatz 27 period 5; exact product |
| C17 | Mersenneها prefix صعودی دلخواه دارند | `T_HALF^j(2^N-1)=3^j2^(N-j)-1` | obstruction family | A14 | A15 | fixed horizon / NONE | تعمیم سازوکار C12 | Mersenne Collatz; long increasing prefix |
| C18 | سه residue family به Mersenne landing می‌رسند | فرمول‌های پارامتری `r=7,11,15 mod16` landing ثابت دارند | lemma family | A14 | A15 | three families / NONE | از C17 | Collatz residue 7 11 15; Mersenne landing |
| C19 | عمق ثابت survival قادر به exclusion یکنواخت نیست | برای `m=2^(L+1)-1`، `Q_{m,L}(s)>2^alpha_s` eventually | obstruction theorem | A11 | A16 | independent factors; fixed L / NONE | از C12,C13,C14؛ پایه C24 | bounded lookahead; survival no-go |
| C20 | fixed-p finite bounds uniform نیستند | `sup_p V_p=infinity` در معنای family bounds | obstruction | A07 | A08 | bound family / NONE | محدودیت C11,C15 | unbounded cycle-minimum bound |
| C21 | یک residue representative همهٔ liftها را نمایندگی نمی‌کند | liftهای هم‌residue successor/survival متفاوت دارند | counterexample | A11 | A12 | quotient-local / NONE | محدودیت residue methods | residue lifting; all lifts; quotient soundness |
| C22 | finite scheduler نمی‌تواند rank موردنظر را globally کم کند | تکرار configuration با strict/windowed descent ناسازگار است | no-go theorem | A14 | A17 | finite configuration + `PC_B` / NONE | مستقل از C19؛ همان تم fixed memory | finite-state Collatz ranking; automata termination |
| C23 | یک family منجمد MEXIT کامل کشته می‌شود | 156 code در `O111->O111` به idempotent بدون DOWN می‌رسند | exhaustive computation | A14 | A18 | exact frozen family / NONE | complement C22 | size-change termination; idempotent semigroup |
| C24 | adaptive shallow independent factors هم candidate صریح دارند | شرط `2^(L+1)<=ln(p+1)/(4ln2)` همهٔ `Q_{m,d}`ها را pass می‌کند | obstruction theorem | A19 | A20 | exact method subclass / NONE | تقویت C19؛ پایه C25 | adaptive depth; factorwise relaxation; harmonic lower bound |
| C25 | فرار از همان obstruction عمق log-log می‌خواهد | `2^L>ln(p+1)/(8ln2)` necessary only | corollary | A19 | A20 | exact subclass / NONE | از C24 | log log period; necessary depth |
| C26 | سه joint proposal نتیجهٔ معتبر ندادند | ordered/closure/reconstruction candidates در bridge یا novelty gate fail شدند | failed candidate | A21 | A22 | recent candidates / NONE | پس از C24 برای joint escape | joint cycle predicate; exact closure |
| C27 | DAG اجازهٔ خلط cycle و aperiodic را نمی‌دهد | root AND به E3P-ALL و E3A با edgeهای باز تجزیه می‌شود | proof infrastructure | A23 | A24 | governance / NONE | همهٔ claimها را scope می‌کند | proof obligation DAG; traceability |
| C28 | سه clock/map از هم جدا می‌شوند | `C_RAW`, `T_HALF`, `S_ODD` قراردادهای transition متمایز دارند | semantic infrastructure | A25 | A25 | map registry / NONE | پیش‌نیاز همهٔ proofs | accelerated Collatz map; Syracuse map; clock |
| C29 | bytes و replay از claim جدا ثبت می‌شوند | manifest+SHA+exact replay فقط scope declared را authenticate می‌کند | reproducibility infrastructure | A26 | A27 | operational / NONE | پشتیبان C16 و همهٔ audits | proof certificate; reproducible computation; provenance |
| C30 | همهٔ ایده‌های خام بدون promotion حفظ می‌شوند | 1,456 W1 + 5 W2 source records + 24 audited claims indexed هستند | algorithm/data infrastructure | A14 | A28 | evidence ledger / NONE | source census همهٔ Cها | research idea ledger; claim governance |

### کلید artifactها

- **A01:** `03_discovery/runs/20260806T171951Z__P01__F1-X__positive-integer-image-separator-triage__r01/03_output/research_product.md`
- **A02:** `09_audits/runs/20260806T192619Z__P07__F1-X__piis-r02-terminal-scope-symbolic-claim-audit__r01/03_output/claim_ledger.json`
- **A03:** `03_discovery/runs/20260806T212732Z__P01__F1-X__n8-subcritical-unbounded-image-triage__r01/03_output/research_product.md`
- **A04:** `09_audits/runs/20260806T224218Z__P07__F1-X__n8-r01-periodic-aperiodic-symbolic-claim-audit__r01/03_output/claim_ledger.json`
- **A05:** `03_discovery/runs/20260807T001245Z__P01__F1-X__n8-r01-periodic-divisibility-triage__r01/03_output/research_product.md`
- **A06:** `09_audits/runs/20260807T010426Z__P07__F1-X__n8-r01-periodic-divisibility-symbolic-claim-audit__r01/03_output/claim_ledger.json`
- **A07:** `00_governance/automation/workshops/runs/20260820T212243Z__W02__autonomous-successor-candidate__r40/03_output/NORMALIZED_IDEA_LEDGER.jsonl`
- **A08:** همان run، `03_output/AUDIT_REPORT_t_7f6831cf.json`
- **A09:** `03_discovery/runs/20260807T023055Z__P01__F1-X__n8-pd-r01-canonical-core-empty-triage__r01/03_output/research_product.md`
- **A10:** `09_audits/runs/20260807T031557Z__P07__F1-X__n8-pd-core-r01-envelope-symbolic-claim-audit__r01/03_output/claim_ledger.json`
- **A11:** `00_governance/automation/workshops/runs/20260821T094740Z__W02__autonomous-successor-runtime__r03/03_output/results/t_bed5d6aa.json`
- **A12:** همان run، `03_output/AUDIT_REPORT_t_bed5d6aa.json`
- **A13:** همان run، `03_output/AUDIT_REPLAY_t_bed5d6aa.json` و replay این release.
- **A14:** `01_knowledge_base/workshop_ideation/W1_EVIDENCE_LEDGER.jsonl` با pointerهای دقیق در `inventory/RAW_W1_EVIDENCE_INDEX.jsonl`.
- **A15:** `09_audits/runs/20260815T054805Z__W01__hermes-ideation-workshop__round-04__r01/03_output/FOLLOWUP_AUDIT_REPORT.json`
- **A16:** P4/P7 artifactهای adaptive در A19/A20، شامل صورت fixed-depth.
- **A17:** `09_audits/runs/20260815T123353Z__W01__hermes-ideation-workshop__round-06__r01/03_output/RESCOUT_AUDIT_REPORT.json`
- **A18:** همان run، `02_work/INDEPENDENT_REPLAY_RESULTS.json`.
- **A19:** `03_discovery/runs/20260821T140811Z__P01__E_failure_modes__e3p-all-periods__r01/03_output/DISCOVERY_PACKET.md`
- **A20:** `09_audits/runs/20260821T143302Z__P07__E3P__adaptive-shallow-factorwise-nogo-v3__r01/03_output/AUDIT_REPORT.md`
- **A21:** `03_discovery/runs/20260821T154353Z__P01__E3P__joint-cycle-predicate-theorem-design__r01/03_output/`
- **A22:** `11_iteration_cycles/runs/20260821T161551Z__P09__E3P__joint-cycle-predicate-kill-candidates__r01/03_output/FINAL_DECISION_FA.md`
- **A23:** `00_governance/ROADMAP.md`.
- **A24:** `10_readiness/runs/20260821T094740Z__W02__autonomous-successor-runtime__r03/READINESS_ASSESSMENT_t_304c3735.json`
- **A25:** `09_audits/runs/20260815T123353Z__W01__hermes-ideation-workshop__round-06__r01/00_input/COLLATZ_MAP_REGISTRY_V1.json`.
- **A26:** `00_governance/RUN_PROTOCOL.md`.
- **A27:** `REPRODUCIBILITY_GUIDE.md` و `SOURCE_MANIFEST.json` این release.
- **A28:** سه index exhaustiveness ابتدای کاتالوگ.

## نتیجهٔ انتخاب انتشار

هستهٔ باقی‌ماندهٔ مقاله C14--C16، C19 و C24--C25 است. C10--C13 فقط زمینه و
لم پشتیبان‌اند. همهٔ موارد دیگر کلاسیک، unresolved، صرفاً زیرساختی، یا فاقد
claim surviving کافی‌اند و از ادعای novelty مقاله خارج شده‌اند.

وضعیت‌های قفل‌شده بدون تغییر می‌مانند:

```text
R-RAW-COLLATZ-v1 = OPEN
F1-RAW-FIRST-DESCENT-v1 = OPEN
E3P-ALL-UNBOUNDED-PERIODS-v1 = OPEN
E3A-FIXED-POSITIVE-APERIODIC-ESCAPE-v1 = OPEN
proof_candidate = none
root_claim_changed = false
```
