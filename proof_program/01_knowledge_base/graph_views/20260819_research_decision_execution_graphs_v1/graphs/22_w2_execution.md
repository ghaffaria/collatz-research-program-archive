# G22 — گراف اجرای W2

## دو توپولوژی متفاوت

roadmap چهار salvage را علمی مستقل توصیف می‌کند، اما کنترلگر با `focused_stage_index`، خواندن همهٔ نتایج قبلی و `max_parallel_tasks=1` آن‌ها را ترتیبی اجرا می‌کند. [D02–D04, D10, D12, D14]

### توپولوژی منطقی پژوهش

```mermaid
flowchart LR
    RAW["76 raw W1 reports"] --> A["S01A structural: 19"]
    RAW --> B["S01B arithmetic: 19"]
    RAW --> C["S01C computational: 19"]
    RAW --> D["S01D logic: 19"]
    A -->|join| AUD["S02 independent audit"]
    B -->|join| AUD
    C -->|join| AUD
    D -->|join| AUD
    AUD --> TOUR["S03 tournament"]
    TOUR --> RA["S04 Route A"]
    TOUR --> RB["S05 Route B"]
    RA -->|join| BR["S06 bridge-or-bypass"]
    RB -->|join| BR
    BR --> FA["S07 final audit"]
    FA --> OUT["deterministic W2 record"]
```

### توپولوژی واقعی کنترلگر

```mermaid
flowchart LR
    A["S01A ✓"] --> B["S01B ✓"] --> C["S01C ✓"] --> D["S01D ✓"] --> E["S02 ✓"] --> F["S03 A01 ✗"]
    F -->|bounded retry| G["S03 A02 ✗"]
    G --> H["FOCUSED_OPERATIONAL_HOLD"]
    H -. blocks .-> I["S04"]
    I --> J["S05"] --> K["S06"] --> L["S07"] --> M["record"]
```

`✓` یعنی canonical stage result در ledger؛ `✗` یعنی task در runtime done شد ولی validator آن را canonical نکرد. [D07, D08, D17, D18]

## جدول nodeها

| Node | مالک | خواندن | نوشتن | validation / gate | وضعیت |
|---|---|---|---|---|---|
| S01A–D | `collatzmindw1` | contract، roadmap، inventory، هرکدام ۱۹ raw report مستقل | workspace نسخه‌دار + نتیجهٔ canonical جدا | schema، hash/size، candidate_packets خالی | canonical |
| S02 | `collatzauditw1` | هر چهار salvage + ۷۶ raw report | audit workspace + S02 result | replay مستقل؛ عدم promotion packet | canonical |
| S03 | `collatzmindw1` | همهٔ نتایج S01/S02 | attempt workspace؛ canonical target مشترک | دقیقاً دو packet و فیلد `statement` | hold پس از A02 |
| S04 | `collatzmindw1` | همهٔ قبل از خود، شامل S03 | Route A result | حداکثر یک packet | اجرا نشده |
| S05 | `collatzmindw1` | همهٔ قبل از خود، شامل S04 | Route B result | حداکثر یک packet | اجرا نشده |
| S06 | `collatzbridgew1` | همهٔ قبل از خود | bridge result | genuine integration یا bypass | اجرا نشده |
| S07 | `collatzauditw1` | کل chain | final audit result | proof constants تغییر نکند | اجرا نشده |

## coupling پنهان

تابع `stage_inputs` به هر stage غیر-S01 **تمام** نتایج قبلی را می‌دهد؛ بنابراین حتی اگر S04 و S05 در مدل مفهومی رقیب باشند، S05 در کد به S04 data-dependency دارد. این coupling باید پیش از هر ادعای fan-out حذف یا صریحاً پذیرفته شود. [D10]

