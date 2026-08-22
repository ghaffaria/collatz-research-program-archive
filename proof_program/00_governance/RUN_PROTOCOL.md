# پروتکل اجرای فاز و run

## 1. پیش از اجرا

1. phase، branch، node و هدف محدود را تعیین کن.
2. inputهای upstream را با path و SHA-256 freeze کن.
3. prompt، role، context visibility، بودجه، timeout و acceptance predicate را ثبت کن.
4. محیط را probe کن؛ versionهای گزارش‌های قدیمی را حقیقت ثابت فرض نکن.
5. run ID یکتا بساز و template را در پوشهٔ `runs/` همان فاز نمونه‌برداری کن.

## 2. طی اجرا

- commands، failureها، retryها، rejected candidates و resource accounting را کامل ثبت کن.
- computation اکتشافی را از certificate-producing computation جدا نگه دار.
- هر ادعای تازه یکی از statusهای upstream مانند `OBS`، `ANA`، `HYP`، `DEF-C`، `LEM-C`، `CERT-C`، `OBL` یا `REF` بگیرد.
- author، generator، verifier، auditor و readiness assessor نقش‌های جدا هستند.
- توافق عامل‌ها، compile، solver status و نبود counterexample هیچ‌کدام proof نیستند.

## 3. نهایی‌سازی

1. همهٔ source/output/test/log/environment fileها را کامل کن.
2. `09_handoff/handoff.json` و `open_obligations.md` را کامل کن. اگر phase contract گیت detached می‌خواهد، `GATE_CANDIDATE.md` نیز با وضعیت `PENDING_FINAL_IDENTITY` پیش از manifest ساخته شود.
3. manifest را پس از همهٔ فایل‌های محتوایی و handoff بساز؛ manifest خودش و sidecar را از ledger محتوایی مستثنا و این exclusion را صریح ثبت کند.
4. sidecar شامل SHA-256 خود manifest را آخر بنویس و package را freeze کن.
5. اگر phase contract گیت detached می‌خواهد، validator جدا از run frozen digest نهایی و همهٔ identityها را replay کند و gate attestation hash‌شده را در محل تعیین‌شدهٔ همان contract بسازد؛ فقط این attestation حق صدور `GO` یا `NO_GO` نهایی دارد. برای P0 محل دقیق در master prompt تعریف شده است.
6. فقط پس از validation و هر attestation اجباری، state/registry را با run ID، manifest hash و attestation identity به‌روزرسانی کن.
7. package frozen را درجا اصلاح نکن.

## 4. حداقل handoff

```text
run_id
parent_run_ids
phase و branch
node_id و node_version
obligation path/hash
narrow claim
status و evidence type
output paths/sizes/hashes
assumptions و open bridges
rejected/blocked routes
TCB و non-TCB
next phase
next owner
exact downstream question
```

## 5. گیت انتقال

| نتیجه | انتقال مجاز |
|---|---|
| obstruction یا counterexample دقیق | audit محدود؛ سپس archive/route decision |
| candidate نمادین بدون artifact ماشینی | Proof Auditor |
| obligation تعریف‌نشده | بازگشت `obligation-not-ready` به discovery/integration |
| obligation ماشینی منجمد | `compile-proof-obligation` |
| candidate artifact author-side | Certificate Verifier مستقل |
| verifier report fixed | Proof Auditor |
| verifier+auditor reports fixed | Readiness Assessor |
| root gate fail | cycle تازه از earliest open cut |
| root gate pass | external specialist review؛ هنوز «حل‌شده» نیست |

## 6. استقلال

scoutهای multidisciplinary فقط `COMMON_BRIEF` و raw input مشترک را می‌بینند. آن‌ها output discovery، memo همتا یا verdict مطلوب را نمی‌بینند. استقلال عامل‌ها «operational separation» و دارای خطاهای هم‌بسته است؛ human peer review نیست.

## 7. state و registry

- `phase_registry.jsonl` و `branch_registry.jsonl` append-only هستند؛ خط قبلی حذف یا بازنویسی نمی‌شود.
- `program_state.json` و `CURRENT_STATE.md` snapshotهای current هستند و فقط پس از gate، با جایگزینی atomic به‌روزرسانی می‌شوند.
- هر event تازه باید previous-state hash، run ID، manifest hash، actor/role، timestamp و transition reason را ثبت کند. اگر gate attestation لازم بوده، `gate_attestation_path`، `gate_attestation_sha256` و hash sidecar آن نیز اجباری‌اند.
- اگر state update شکست خورد، run frozen معتبر می‌ماند اما transition انجام‌شده تلقی نمی‌شود و failure در registry ثبت می‌شود.
