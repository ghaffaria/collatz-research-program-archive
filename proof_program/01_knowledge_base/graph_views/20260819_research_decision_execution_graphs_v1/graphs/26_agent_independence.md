# G26 — گراف استقلال عامل‌ها

استقلال چهار مؤلفه دارد: ورودی علمی، write set، نقش/ممیزی و امکان runtime. فقط وقتی همهٔ مؤلفه‌های لازم برقرار باشند fan-out امن است.

```mermaid
flowchart LR
    RAW["frozen raw inventory"] --> A["S01A structural"]
    RAW --> B["S01B arithmetic"]
    RAW --> C["S01C computational"]
    RAW --> D["S01D logic"]
    A --> J["S02 audit join"]
    B --> J
    C --> J
    D --> J

    J --> T["S03 tournament"]
    T --> RA["S04 Route A"]
    T --> RB["S05 Route B"]
    RA -. current hidden data edge .-> RB
    RA --> K["S06 join"]
    RB --> K
    K --> F["S07 independent audit"]

    POLICY["max_parallel_tasks=1"] -. serializes .-> A
    POLICY -. serializes .-> B
    POLICY -. serializes .-> C
    POLICY -. serializes .-> D
```

## ماتریس استقلال

| شاخه‌ها | علمی | ورودی | write set | role | runtime فعلی | حکم |
|---|---|---|---|---|---|---|
| S01A/B/C/D | بله؛ lens جدا و منع استفاده از salvage همتا | ۱۹ raw report جدا + سه منبع مشترک read-only | جدا | یک assignee profile مشترک، ولی sessionهای جدا | خیر، cap=1 | `LOGICALLY_INDEPENDENT`, `WRITE_DISJOINT`, `RUNTIME_SERIALIZED` |
| S04 Route A / S05 Route B | در سؤال پژوهشی رقیب | خیر؛ S05 به‌علت `stage_inputs` خروجی S04 را هم می‌گیرد | جدا | همان profile | خیر | استقلال اجرایی واقعی ندارد |
| worker / S02 auditor | خیر؛ audit به خروجی worker وابسته است | join اجباری | جدا | مستقل | ترتیبی لازم | separation of duty، نه parallelism |
| S06 / S07 | خیر؛ audit به bridge/bypass وابسته است | chain کامل | جدا | profileهای جدا | ترتیبی لازم | join سپس review |

[D02, D04, D09, D10, D12]

## سه شاخهٔ واقعاً مستقل؟

از نظر تحلیل علمی و write set، **YES: چهار شاخهٔ S01**. از نظر runtime contract فعلی، **NO: `max_parallel_tasks=1`**. بنابراین استفاده از parallel batch در run جاری نقض قرارداد است؛ نسخهٔ آینده می‌تواند فقط همین چهار branch را با scheduler تازه و join صریح موازی کند.

برای Route A/B پاسخ `PARTIAL` است: باید `stage_inputs` به ورودی‌های حداقلی تبدیل شود، packetهای S03 به دو artifact جدا hash-pin شوند و هیچ route خروجی route رقیب را پیش از S06 نخواند.

