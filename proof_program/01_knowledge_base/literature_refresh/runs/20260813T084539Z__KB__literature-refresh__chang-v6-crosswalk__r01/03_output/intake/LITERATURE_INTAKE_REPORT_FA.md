# گزارش فارسی Literature Intake

زمان cutoff: `2026-08-13T08:45:39Z`

این بسته ۱۲ منبع اصلی را با نسخه/commit، زمان دریافت، اندازه و SHA-256 جداگانه منجمد کرده است. گزارش اولیهٔ کاربر فقط راهنمای یافتن منبع بود و به‌عنوان شاهد مستقل وارد هیچ حکم ریاضی نشد.

## آنچه واقعاً وارد شد

- مقالهٔ Chang، نسخهٔ arXiv v6، PDF و source bundle دقیق؛ مقاله preprint است، journal peer review برای آن ثبت نشده و خود مقاله نیز صریحاً می‌گوید کولاتز را اثبات نمی‌کند.
- snapshot رسمی Collatz Challenge: در لحظهٔ دریافت `1/367` formalized، چهار مورد در حال formalization، شش مورد آمادهٔ audit، صفر مورد در حال audit و ۳۷۵ مدخل ادبیات گزارش شده بود. این اعداد زنده و تاریخ‌دارند.
- مخزن Collatz Lab در commit `0fbb610e524101d1ad9ab413b61b223e57636e5c`؛ repository و Lean artifact دقیق pin شدند.
- مقالهٔ peer-reviewed بارینا و مخزن آن؛ paper-cited commit برابر `53c2a0608075d6fe3f10cc6eeeaf50e400c86338` و HEAD مشاهده‌شده برابر `326638d25c11f5849e9a7dc029f68fcf65afef79` بود. تحلیل کد این drift را جدا نگه داشت.
- منابع اولیهٔ Tao، Terras، Laurent و Lagarias فقط برای تعیین دامنه و راستی‌آزمایی ادعاهای مرتبط.

## طبقه‌بندی شواهد

- Chang: `not-peer-reviewed-preprint`; عبارت «formal results» proof-assistant formalization نیست. bundle رسمی حدود ۱۰۱۴ script ادعاشده را ندارد.
- Collatz Lab: Python و Lean artifact واقعی دارد؛ theorem اصلیِ default build یک مانع حسابی محدود است، نه اثبات کولاتز.
- Barina: نتیجهٔ منتشرشده یک بررسی متناهی تا `n < 2^71` است؛ نه همگانی. اجرای کامل محلی تکرار نشد.
- Tao و Terras: نتیجه‌های almost-all/density هستند و exception set را خالی نمی‌کنند.
- Laurent: theorem اولیه معتبر است، ولی specialization ادعاشده در Chang با همهٔ فرض‌ها و ثابت‌ها بازتولید نشد.

## کنترل PDF و repository

PDF دارای ۲۳۳ صفحه، بدون رمزنگاری و بدون JavaScript است. متن کامل استخراج شد و صفحه‌های ۱، ۱۰، ۱۲۴، ۱۲۸، ۱۲۹، ۱۳۰، ۱۳۶، ۲۰۳، ۲۱۰ و ۲۲۹ به‌صورت بصری بررسی شدند. abstract، dependency/open-status، روش همکاری، error log، Paradigm Exhaustion و open problem خوانده شد.

دو repository فقط در scratch clone و روی commit دقیق pin شدند؛ full repository وارد بستهٔ canonical نشد. فقط inventory، فایل‌های ضروری و خروجی ممیزی/بازپخش حفظ شدند.

## حد استفاده

قابل استفاده‌ترین نتایج، قانون متناهیِ cylinder، مانع مرسن، یک no-go محدود Lean و دامنهٔ متناهی Barina هستند. هیچ‌کدام `R`، `F0`، `F1` یا `F1-X` را نمی‌بندند. اعتبار این بسته فقط identity، provenance و reproducibility گزارش‌شده را می‌سنجد؛ صحت همهٔ ادعاهای ریاضی را تضمین نمی‌کند.

