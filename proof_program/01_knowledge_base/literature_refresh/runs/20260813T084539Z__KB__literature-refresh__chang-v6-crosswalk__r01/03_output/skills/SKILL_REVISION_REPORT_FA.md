# گزارش بازبینی مهارت‌ها

یک مهارت تازهٔ `collatz-literature-intake` ساخته شد. این مهارت منبع و claim را جدا
می‌کند، ورودی بیرونی را quarantine و hash-pin می‌کند، publication/formalization/
machine scope را تفکیک می‌کند، crosswalk/novelty/freshness gate می‌سازد و worker
ریاضی را network-disabled نگه می‌دارد.

`collatz-autonomous-proof-loop` و controller v2 تغییر کردند تا task تازه فقط با
هش packet manifest، crosswalk، ROADMAP، DAG و resume gate، به‌علاوهٔ target باز،
prior-art comparison، theorem advantage و falsifier پذیرفته شود. recovery خودکار
قدیمی بدون binding تازه اکنون fail-closed است.

مهارت‌های generic پروژه تغییر نکردند؛ محتوای موجود آنها برای obstruction-first،
scope audit، certificate replay و readiness کافی بود و extension تازه policy خاص
ادبیات را اضافه کرد. هیچ skill سیستمی یا plugin cache ویرایش نشد.

source مهارت intake در
`[LOCAL_PROJECT_ROOT]/codex_skills` است.
نسخهٔ نصب‌شدهٔ Codex در `[LOCAL_USER_HOME]/.codex/skills` byte-identical شد. Hermes
نسخه‌ای جدا کپی نمی‌کند: هر هشت profile همان source را از `external_dirs` می‌خوانند.

validator ساختاری در Python 3.13 دارای PyYAML برای source، installed copy و loop skill
پاس شد. یک تلاش اولیه با Python فاقد PyYAML شکست runtime بود و به‌عنوان PASS شمرده
نشد. quick validation فقط ساختار را می‌سنجد؛ ۱۱ test کنترلر و ۱۰ forward test جداگانه
رفتار را سنجیدند.
