# DECISION-0001 — ساختار ادامهٔ پروژه

تاریخ: `2026-08-04`

## تصمیم

تمام خروجی‌های تازه زیر `proof_program/` تولید می‌شوند. artifactهای تاریخی والد جابه‌جا یا بازنویسی نمی‌شوند و از طریق registry وارد snapshot می‌شوند.

## دلایل

- حفظ path/hash گزارش‌ها و evaluationهای قبلی؛
- جداسازی discovery، generator، verifier، auditor و readiness؛
- امکان versioning و بازگشت به earliest failed phase؛
- جلوگیری از آمیختن scratch، solver output و evidence؛
- نگه‌داری branchهای منطقی `F/E/D` جدا از جهت‌های exploratory.

## پیامد

هر chat آینده باید پیش از نوشتن فایل، `ARTIFACT_ROUTING.md` را بخواند و محل canonical خروجی را اعلام کند. تغییر ساختار به تصمیم نسخه‌دار بعدی نیاز دارد؛ rename یا move گستردهٔ artifactهای frozen بدون manifest ممنوع است.
