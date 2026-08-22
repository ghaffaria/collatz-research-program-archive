# گزارش نهایی اختتام پروژه و بستهٔ انتشار

## پاسخ نهایی

```text
ARTICLE_REDUCED_TO_SURVIVING_NOVEL_RESULTS
HERMES_STOPPED_AND_PRESERVED
```

برنامهٔ خودکار پژوهش کولاتز خاتمه یافت. مقاله به یک هستهٔ کوچک‌تر و قابل‌دفاع
تقلیل داده شد، بستهٔ release آن compile/replay/render و read-only شد، و هیچ
ارسالی به arXiv انجام نشد. وضعیت مقاله حداکثر `READY_FOR_HUMAN_REVIEW` است.

وضعیت ریاضی بدون تغییر:

```text
R-RAW-COLLATZ-v1 = OPEN
F1-RAW-FIRST-DESCENT-v1 = OPEN
E3P-ALL-UNBOUNDED-PERIODS-v1 = OPEN
E3A-FIXED-POSITIVE-APERIODIC-ESCAPE-v1 = OPEN
proof_candidate = none
root_claim_changed = false
```

## ۱. حکم novelty و انتشار

جست‌وجوی تازه تا 2026-08-21، به‌همراه مقایسهٔ claim-by-claim، شش claim
انتشاری را در سه خانوادهٔ منسجم نگه داشت. برچسب همهٔ آن‌ها
`APPARENTLY_NOVEL` است، نه `NOVEL` قطعی. نبود equivalent در جست‌وجوی محدود
گواه تقدم نیست و بازبینی متخصص انسانی الزامی است.

حکم B انتخاب شد، زیرا بخش عمدهٔ میراث پروژه کلاسیک، corollary، زیرساختی، یا
فاقد novelty/بلوغ کافی است؛ فقط survival-sorted envelope و نتایج method-class
مرتبط ستون فقرات یک مقالهٔ محدود را می‌سازند.

## ۲. یافته‌های ظاهراً نو و باقی‌مانده

1. **Survival-sorted segment envelope:** order statistics از survivorهای واقعی
   finite-depth یک necessary envelope میان exact orbit product و envelope
   نامقید می‌دهد (`confidence=medium`).
2. **Finite `K_p`:** برای هر `p` که جداگانه ثابت شده، minimum هر cycle فرضی در
   مجموعهٔ متناهی survival-sorted قرار می‌گیرد؛ نوآوری فقط در refinement است،
   نه اصل fixed-period finiteness (`medium`).
3. **Strict witness `(5,27)`:** محاسبهٔ exact دو محصول را در دو سوی `2^8`
   قرار می‌دهد (`medium-high`).
4. **Fixed-depth non-exclusion:** هر عمق ثابت، برای طول‌های کافی بزرگ candidate
   صریحی دارد که relaxation مستقل‌فاکتوری حذفش نمی‌کند (`medium`).
5. **Adaptive shallow independent-factorwise non-exclusion:** تحت ثابت دقیق
   `2^(L+1)<=ln(p+1)/(4ln2)`، minimum صریح همهٔ تست‌های subclass را عبور می‌دهد
   (`medium-high`).
6. **Necessary log-log scale:** برای فرار از همان construction در همان subclass،
   `L>=log_2 log p-O(1)` لازم، نه کافی، است (`medium-high`).

هیچ‌یک cycle واقعی، negative instance مستقل، حذف all-period یا convergence
نادوره‌ای نمی‌سازد.

## ۳. نتایج بازکشف‌شده یا شناخته‌شده

این موارد در کاتالوگ حفظ ولی از novelty مقاله خارج شدند: exact valuation
cylinders، terminal mask، coding/diagonal 2-adic، valuation budget، periodic
compiler، معادلهٔ Böhm--Sontacchi و divisibility، primitive/minimum
normalization، unique-minimum corollaries، valuation-one congruences، اصل
fixed-period finiteness، Mersenne increasing-prefix identity، all-lift residue
obstruction، و harmonic failure سادهٔ boundهای fixed-period.

## ۴. موارد حذف‌شده از مقاله

- سه landing family مربوط به `7,11,15 mod16`: معتبر در scope محدود، ولی novelty
  حل‌نشده و خارج از spine.
- FSM cut no-go: نتیجهٔ محلی دارای premise، نیازمند مقاله و ممیزی automata جدا.
- MEXIT 156-code kill: family-kill معتبر، ولی candidate کلی ناقص بود.
- سه joint-cycle candidate اخیر: incomplete، فاقد bridge یا target-equivalent.
- هر W1 raw record بدون audit/admissibility و هر author-side count بدون replay.
- هر تعبیر fixed-`p` به all-`p` و هر ترفیع finite PASS به proof.

## ۵. عنوان و abstract نهایی

**Title**

> Survival-Sorted Necessary Conditions and Shallow Factorwise Non-Exclusion
> for Hypothetical Collatz Cycles

**Abstract**

> We study a narrow limitation of a natural class of necessary-condition tests
> for nontrivial cycles of the accelerated Collatz map on positive odd integers.
> For a proposed cycle minimum and a look-ahead depth, sorting the positive odd
> integers whose iterates survive above that minimum gives an order-statistic
> product that upper-bounds any corresponding distinct orbit segment. This
> survival-sorted inequality is computable and is strictly sharper than the
> unrestricted comparison at the exact pair `(p,m)=(5,27)`. We prove that every
> fixed survival depth has arbitrarily long independently sorted products passing
> the necessary inequality. More generally, for independently factorized tests
> of maximum depth `L` satisfying `2^(L+1)<=log(p+1)/(4 log 2)`, an explicit
> minimum passes every such test and the unrestricted comparison. Avoiding this
> obstruction within that exact subclass requires `L>=log_2 log p-O(1)`,
> necessarily but not sufficiently. The construction is not asserted to be a
> cycle or a negative instance. No cycle is excluded for all periods, no
> aperiodic orbit is resolved, and the Collatz conjecture remains open.

## ۶. خروجی‌های اصلی

- PDF: `13_release_candidates/artifact_bundle/20260821T164127Z__PUB__collatz-scientific-legacy__r01/paper.pdf`
- source package: همان release، `source_package.tar.gz`
- کاتالوگ کامل: همان release، `COMPLETE_PROJECT_INNOVATION_CATALOG.md`
- claim ledger: همان release، `PUBLICATION_CLAIM_LEDGER.json`
- بستهٔ بازبینی متخصص: همان release، `EXPERT_REVIEW_REQUEST.md`،
  `REFEREE_GUIDE.md` و فایل‌های companion.

## ۷. compile، replay و visual inspection

- source tarball در یک directory تمیز compile شد.
- Tectonic/XeTeX استاندارد، 9 صفحه Letter، همهٔ فونت‌ها embedded.
- هیچ overfull box، undefined reference، missing file یا LaTeX error باقی نماند؛
  دو underfull line بی‌خطر در bibliography ثبت شد.
- هر 9 صفحه render و بازرسی بصری شد؛ clipping/overlap/missing glyph دیده نشد.
- verifier exact برای `(5,27)` و 4,444 identity regression گذشت.
- microcheck upstream با 6,757 check گذشت؛ هر دو regression-only هستند.

## ۸. metadata پیشنهادی arXiv

- primary category پیشنهادی: `math.DS`
- cross-list پیشنهادی: `math.NT`
- keywords، abstract، comments و MSCهای پیشنهادی در
  `arxiv_submission/ARXIV_SUBMISSION_CHECKLIST.md` آمده‌اند.
- endorsement ممکن است لازم باشد و باید در زمان واقعی بررسی شود.
- بسته `NOT_SUBMITTED` است.

## ۹. تصمیم‌های لازمِ نویسندهٔ انسانی

- نام، ترتیب، affiliation، email، ORCID، رضایت و مسئولیت ریاضی نویسندگان.
- تأیید همهٔ proofها، محاسبات، citations و novelty statements.
- funding، conflict، license، institutional approval و data/code statement.
- category/cross-list/endorsement و preview نهایی arXiv.
- متن نهایی افشای نقش Codex/Hermes مطابق سیاست روز arXiv و مقصد بعدی.

## ۱۰. وظایف ریاضی‌دان بیرونی

novelty هر theorem؛ quantifier و جهت implication؛ terminalized/totalized و
all-lift semantics؛ fixed-`p`/all-`p`؛ proof envelope؛ شاهد `(5,27)`؛ ثابت
`4ln2`؛ corollary log-log؛ و scope دقیق independently factorized subclass باید
خط‌به‌خط بازبینی شوند. هیچ internal agent audit به‌عنوان peer review انسانی
معرفی نشده است.

## ۱۱. حکم و وضعیت توقف Hermes

`HERMES_STOPPED_AND_PRESERVED`

- همهٔ gateway profileها stopped؛ backend/Desktop نیز graceful متوقف.
- هر شش job شناسایی‌شده در `collatzproof` و `collatzworkshop` paused و 0 active.
- هر دو board دارای ready=0 و running=0.
- 18 worker-container فعال graceful stopped و همراه دو container قدیمی حفظ شدند.
- image، volume، database، log، token و config حذف نشد.
- چهار label مرتبط launchd disabled و unloaded هستند.
- global ESTOP همهٔ profileهای Collatz حفظ شده است.
- هیچ `kill -9`، uninstall، purge، reset یا delete اجرا نشد.

## ۱۲. resume procedure دقیق — فقط برای اجرای انسانی بعدی

این دستورات **اجرا نشده‌اند**. ابتدا release manifest و صف‌ها را دوباره verify
کنید. سپس برای بازگرداندن کنترل‌شدهٔ سرویس‌ها، در همین ترتیب:

```zsh
# 1. Workerهای موجود را دستی و قابل‌مشاهده بازگردانید؛ هنوز auto-start خاموش است.
docker start hermes-f5855e2e hermes-a0e69f01 hermes-feac3359 hermes-b3868e1d \
  hermes-2e6f803f hermes-d2fc4baf hermes-1b592e6f hermes-197299fc \
  hermes-73c65ece hermes-5bee3154 hermes-280d966d hermes-1f1dd7ec \
  hermes-947bb697 hermes-80cde29f hermes-961edb45 hermes-3238fc42 \
  hermes-16798c62 hermes-9ad9d901

# 2. فقط gatewayهای لازم را قابل‌راه‌اندازی کنید و با فرمان رسمی بالا بیاورید.
launchctl enable gui/502/ai.hermes.gateway-collatzproof
launchctl enable gui/502/ai.hermes.gateway-collatzworkshop
hermes --profile collatzproof gateway start
hermes --profile collatzworkshop gateway start

# 3. سلامت را بررسی کنید، اما هنوز job یا dispatch را فعال نکنید.
hermes gateway list
hermes --profile collatzproof cron status
hermes --profile collatzworkshop cron status
hermes kanban --board collatz-proof stats
hermes kanban --board collatz-ideation stats

# 4. فقط با اختیار تازهٔ صریح، ESTOP profileهای لازم و سپس jobهای منتخب را بردارید.
hermes --profile collatzproof resume
hermes --profile collatzworkshop resume
hermes --profile collatzproof cron resume 9db2de8a04f0
hermes --profile collatzproof cron resume f3675a15ee78
hermes --profile collatzproof cron resume de08cca0de2c
hermes --profile collatzworkshop cron resume 3d07829a8a09
hermes --profile collatzworkshop cron resume ba8649ad0a86
hermes --profile collatzworkshop cron resume bc381a66ed58
```

برای بازگرداندن auto-start Docker تنها پس از smoke test دستی:

```zsh
launchctl enable gui/502/ai.hermes.collatz-docker-start
launchctl bootstrap gui/502 [LOCAL_USER_HOME]/Library/LaunchAgents/ai.hermes.collatz-docker-start.plist
```

برای reporter profile قدیمی، فقط اگر واقعاً لازم است:

```zsh
launchctl enable gui/502/ai.hermes.gateway-collatzreporterw1
hermes --profile collatzreporterw1 gateway start
```

بالاآوردن Desktop اختیاری است و dispatch authority نیست:

```zsh
hermes desktop --skip-build
```

profileهای دیگری که همچنان ESTOP دارند نباید با loop جمعی resume شوند؛ هر کدام
باید جداگانه و با مأموریت تازهٔ صریح بررسی شوند.

## ۱۳. manifest و انجماد

- release manifest:
  `13_release_candidates/artifact_bundle/20260821T164127Z__PUB__collatz-scientific-legacy__r01/SOURCE_MANIFEST.json`
- SHA-256:
  `3232cb9ec003b4d1ad79743ca4fe10ee9e0fba2bbe54db35073da5deb7f7c0be`
- 38 فایل، 13,919,194 بایت؛ content verification PASS؛ tree read-only.
- literature manifest SHA-256:
  `0b1b7d33661d5c3a3e17c1eb284ab6300ba0b7f519962caa75bcbcf7987ba346`؛
  33 فایل، 10,214,974 بایت؛ read-only.

این اختتام authority انتشار یا ازسرگیری پژوهش ایجاد نمی‌کند.
