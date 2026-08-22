# DECISION-0028 — تداوم کارگاه ایده‌پردازی و عدم سرایت توقف مسیر اثبات

- تاریخ: `2026-08-13T15:51:25Z`
- وضعیت: `ACCEPTED`
- محدوده: فقط lane مستقل `collatz-ideation`
- مرجع اختیار: `DECISION-0027` و `W1_USER_AUTHORITY.json`

## زمینه

کاربر صریحاً یادآوری کرد که حلقه باید به‌صورت کارگاه ایده‌پردازی بین‌رشته‌ای/چندرشته‌ای ادامه یابد. مرور قراردادها نشان داد `paused` بودن `collatz-proof` تحت `DECISION-0026` فقط به مسیر اصلی اثبات مربوط است. کارگاه W1 طبق `DECISION-0027` board، profileها، artifact root و گیت‌های مستقل دارد و اختیار ادامهٔ دورهای کراندار تا اشباع ممیزی‌شدهٔ taxonomy منجمد را داراست.

## تصمیم

1. توقف، literature hold یا خالی‌بودن board اصلی `collatz-proof` به `collatz-ideation` سرایت نمی‌کند.
2. شکست علمی، صفر survivor، رد ممیز یا نبود candidate فقط نتیجهٔ همان مکانیسم/دور است و کارگاه را متوقف نمی‌کند.
3. پایان هر دور باید دقیقاً به یکی از این خروجی‌ها برسد:
   - دور جانشین کراندار و دارای transition request تغییرناپذیر؛
   - `SATURATED_WITHIN_FROZEN_TAXONOMY` پس از دو دور کامل و ممیزی‌شده با بردار novelty صفر؛
   - hard stop صریح و کددار طبق قرارداد بودجه/توقف، بدون ادعای اشباع.
4. backlog گزارش تلگرام telemetry است و گیت علمی یا مجوز توقف نیست.
5. مسیرهای artifact از `run_id` و ریشهٔ Docker-visible `[REDACTED_HOST_PATH]/workspace` بازسازی می‌شوند؛ host path ورودی پژوهشی معتبر نیست.
6. دورهای پوشش پس از دور اول، کل جهان متناهی `C(14,3)=364` تعامل سه‌دانشی taxonomy منجمد را با شش scout مهروموم‌شده ارزیابی می‌کنند. این پوشش ادعای exhaust کردن همهٔ ایده‌های ریاضی نیست.
7. هیچ نتیجهٔ کارگاه به‌طور خودکار وارد proof loop نمی‌شود. `proof_candidate=none`، `proof_loop_admitted=false` و `root_claim_changed=false` باقی می‌مانند مگر مسیر admission مستقل و بعدی اجرا شود.

## تغییرات کنترل‌گر

- `w1_controller.py` برای roundهای عمومی، پوشش ۳۶۴ سه‌تایی، تداوم خودکار و routing فقط در `[REDACTED_HOST_PATH]/workspace` اصلاح شد.
- `prepare_next_w1_round.py` برای دور جانشین کراندار، بودجهٔ صریح، پوشش کامل، transition request immutable و non-blocking بودن گزارش‌رسانی تثبیت شد.
- skill کنترل‌گر اصلی با قاعدهٔ تفکیک proof lane و ideation lane به‌روزرسانی شد.

## هش‌های نسخهٔ اعمال‌شده

- `w1_controller.py`: `4070f8a587fc14167398a13405849d6408af4068e205cbe306b109fee292d025`
- `prepare_next_w1_round.py`: `6e5e15d46e592d5fdc07410d489cded801ca3e79b69a1b3fdbf5fc2543071428`
- `IDEATION_WORKSHOP_CONTRACT_V1.json`: `28099d7caa85a0cfbba9d5fe57170d01ac1a3c98cc1cbc2293343fa52d62f96a`
- `WORKSHOP_DAG_V1.json`: `3fbe6d79fff4b35a27df04fadb5fb7bd43ce0e523edcd1e312615a315b477e43`

## وضعیت هنگام تصمیم

- run: `20260813T150905Z__W01__hermes-ideation-workshop__round-01__r03`
- stage: `ROUND_01_AUDIT_RUNNING`
- audit task: `t_80cb1f27`
- proof candidate: `none`
- main proof lane: جدا و paused
