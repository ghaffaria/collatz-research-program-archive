### صلاحیت P3

از نظر فرایند داخلی P2، provenance، مهر memoها و synthesis غیرادغامی مانع blocking ندارند؛ بنابراین gate خود P2 می‌تواند با محدودیت‌های فوق pass شود. این حکم اجازهٔ شروع P3 نیست. روی byteهای ارائه‌شده، P1 دیده یا audit نشده و audit حاضر نیز باید ابتدا مستقل مهر و hash شود. P3 فقط پس از دستور صریح کاربر، وجود packetهای hash-pinned بازماندهٔ P1، همین شش memo خام، synthesis، گزارش audit و اجرای deletion test مجاز است. اگر interaction واقعی دو رشته شکل نگیرد، مسیر مقرر همان `no-genuine-integration-bypass` است.
