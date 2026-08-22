# G21 — گراف تصمیم مقایسه‌ای Route A/B

## سؤال

پس از salvage ممیزی‌شده، چه predicateهایی ادامهٔ Route A یا Route B را توجیه می‌کنند؟ این گراف انتخاب برنده نیست؛ packetهای S03 هنوز canonical/audited نشده‌اند و `winner=UNKNOWN` است. [D01, D03, D05, D20–D22]

```mermaid
flowchart TD
    S02["S02: audited salvage"] --> S03["S03: two-route tournament"]
    S03 --> A["Route A: fixed-start counterexample compiler"]
    S03 --> B["Route B: full-history renewal rank"]

    A --> AG{"statement + negation<br/>falsifier + bound<br/>strict theorem delta<br/>fixed-start/all-lift<br/>periodic + aperiodic<br/>future-free + nonduplicate?"}
    B --> BG{"explicit Q/R<br/>total + past-computable<br/>infinite renewal coverage<br/>strict well-founded decrease<br/>below original start<br/>future-free + nonduplicate?"}

    AG -->|all pass| ADEV["eligible for S04 deepening"]
    AG -->|repairable deficit| AR["REWORK, versioned"]
    AG -->|restates F1/E2 or falsified| ASTOP["NO_SURVIVOR for this version"]

    BG -->|all pass| BDEV["eligible for S05 deepening"]
    BG -->|repairable deficit| BR["REWORK, versioned"]
    BG -->|coverage hides F1 or falsified| BSTOP["NO_SURVIVOR for this version"]

    ADEV --> S06["S06 bridge-or-bypass"]
    BDEV --> S06
    S06 --> S07["S07 independent semantic audit"]
    S07 -->|at most one passes every gate| FUT["future versioned deepening only"]
    S07 -->|otherwise| NONE["NO_SURVIVOR / PASS_WITH_LIMITATIONS"]

    HOLD["Observed: S03 schema hold<br/>exact_statement != statement"] -. does_not_imply .-> ASTOP
    HOLD -. does_not_imply .-> BSTOP
```

## nodeها و decision ruleها

| Node | ورودی | خروجی | `decided_by` | وضعیت snapshot |
|---|---|---|---|---|
| S03 | S02 + چهار salvage | دقیقاً دو packet | validator cardinality و فیلدهای substantive | دو attempt author-side؛ canonical نشده |
| Gate A | packet A | deepen / rework / stop | ۱۰ gate roadmap + حملات اجباری | `UNKNOWN`؛ audit مستقل نشده |
| Gate B | packet B | deepen / rework / stop | Q/R، coverage، decrease، original-start bridge | `UNKNOWN`؛ audit مستقل نشده |
| S06 | routeهای باقی‌مانده | integration یا bypass | translation contract و deletion test | اجرا نشده |
| S07 | زنجیرهٔ canonical | حداکثر یک route برای deepening آینده | ممیزی مستقل کامل | اجرا نشده |

## یال‌های دقیق

- `S02 -> S03: depends_on/data`؛ tournament فقط از salvage ممیزی‌شده استفاده می‌کند.
- `S03 -> A,B: routes_on(route_id)`؛ هیچ برنده از پیش انتخاب نمی‌شود.
- `A,B -> gates: decided_by`؛ agreement یا finite replay gate نیست.
- `A,B -> S06: join` فقط اگر artifact canonical موجود باشد.
- `schema_hold -> mathematical_rejection: does_not_imply`؛ قرارداد صریحاً schema failure را refutation نمی‌داند.

## حکم فعلی

هر دو route از نظر **موضوع پژوهشی** زنده ولی از نظر **اجرای canonical** متوقف‌اند. ادامهٔ S04/S05 تا رفع versioned contract mismatch مجاز نیست؛ اینکه packetها از نظر ریاضی gateها را می‌گذرانند `UNKNOWN` است.

