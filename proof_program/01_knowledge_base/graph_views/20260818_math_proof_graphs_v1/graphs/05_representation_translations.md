# G05 — تبدیل نمایش‌ها

پرسش: نمایش‌های اصلی پروژه چگونه به هم متصل می‌شوند و کجا bridge جدا لازم است؟ شواهد: `E04`، `E06`.

```mermaid
flowchart LR
  RAW["raw Collatz map C"]
  SHORT["shortcut map"]
  ODD["odd-only Syracuse"]
  VAL["valuation word a_i"]
  AFF["affine cocycle"]
  RES["residue/lift cylinders"]
  SYM["symbolic path space"]
  Z2["Z2 inverse-limit model"]
  ENS["ensemble / stationary model"]
  FIX["fixed positive orbit semantics"]

  RAW <-->|"translates_to only with exact simulation"| SHORT
  RAW <-->|"translates_to only with terminal bridge"| ODD
  ODD -->|"encodes_as"| VAL
  VAL -->|"implements"| AFF
  VAL -->|"induces finite constraints"| RES
  RES -->|"abstracts_to"| SYM
  RES -->|"inverse_limit"| Z2
  SYM -->|"may_define"| ENS
  AFF -.->|"requires realizability + coverage"| FIX
  Z2 -.->|"requires fixed-positive lift"| FIX
  ENS -.->|"requires pointwise transfer"| FIX
  FIX -->|"must_preserve"| RAW

  classDef concrete fill:#e8f5e9,stroke:#287b36;
  classDef abstract fill:#e8eefc,stroke:#3457a1;
  classDef target fill:#ffe7e7,stroke:#a00;
  class RAW,SHORT,ODD,FIX concrete;
  class VAL,AFF,RES,SYM,Z2,ENS abstract;
  class FIX target;
```

برداشت مجاز: translation صرفاً تغییر نماد نیست. هر رفت‌وبرگشت باید domain، تعداد گام‌های raw، terminal convention، realizability و descent زیر شروع اصلی را حفظ کند.

