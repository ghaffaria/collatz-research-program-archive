# واژگان تصمیم و اجرا

## nodeها

| نوع | معنا |
|---|---|
| `source` | قرارداد، roadmap، inventory یا snapshot ظرفیت |
| `worker` | مرحلهٔ author-side که artifact پیشنهادی تولید می‌کند |
| `reviewer` | ممیزی مستقلِ bytes، statement، scope یا packet |
| `gate` | تصمیم deterministic بر پایهٔ predicateهای ثبت‌شده |
| `controller` | materialization، dispatch، validation، retry و canonicalization |
| `state` | وضعیت mutable مانند `ACTIVE_W1_CYCLE.json` یا ledger |
| `artifact` | خروجی immutable/versioned یا canonical stage result |
| `terminal` | `COMPLETE`، `HOLD` یا حالت توقف بدون verdict علمی |

## edgeها

| یال | معنا |
|---|---|
| `depends_on` | target بدون تکمیل معتبر source قابل اجرا نیست |
| `data` | bytes یا value از source به target می‌رود |
| `implements` | کد یا controller قرارداد/تصمیم را پیاده می‌کند |
| `routes_on` | predicate یا status مقصد بعدی را تعیین می‌کند |
| `decided_by` | status یا انتخاب به gate مشخص وابسته است |
| `references` | ارجاع provenance بدون dependency اجرایی کافی |
| `join` | چند ورودی لازم پیش از target گرد می‌آیند |
| `feedback` | بازگشت محدود و نسخه‌دار؛ باید cap داشته باشد |
| `writes` | actor یا stage این resource را می‌نویسد |
| `reads` | actor یا stage این resource را می‌خواند |
| `supersedes` | نسخهٔ تازه جانشین operational نسخهٔ پیشین است، بدون بازنویسی تاریخ |
| `does_not_imply` | رابطه‌ای که صریحاً از inference نامعتبر جلوگیری می‌کند |

## وضعیت‌ها

- `LOGICALLY_INDEPENDENT`: ورودی علمی شاخه‌ها به خروجی هم وابسته نیست.
- `WRITE_DISJOINT`: write setهای شاخه‌ها جداست.
- `RUNTIME_SERIALIZED`: policy یا controller فقط یک task را فعال می‌کند.
- `VALIDATED_CANONICAL`: خروجی validator را گذرانده و در results canonical کپی شده است.
- `AUTHOR_SIDE_ONLY`: خروجی worker وجود دارد ولی canonical/audited نیست.
- `OPERATIONAL_HOLD`: ادامهٔ خودکار متوقف است؛ هیچ دلالت ریاضی ندارد.
- `UNKNOWN`: شواهد کافی و pin‌شده برای حکم موجود نیست.

## مرزهای اجباری

- `task status = done` فقط وضعیت runtime است.
- `validator PASS` فقط قرارداد خروجی را می‌سنجد، نه صدق ریاضی.
- `independent reviewer` لازم است اما کافی برای اثبات ریشه نیست.
- `max_parallel_tasks=1` استقلال منطقی را حذف نمی‌کند؛ فقط fan-out هم‌زمان را ممنوع می‌کند.

