# G03 — پل‌های مفقود

پرسش: چه نوع نتیجه‌ای هنوز به یک شروع مثبت ثابت و سپس به termination منتقل نشده است؟ شواهد: `E02`، `E05`، `E06`.

```mermaid
flowchart LR
  DIST["distribution / density / average"]
  CYL["finite cylinders / uniform lifts"]
  Z2["Haar-a.e. on Z2"]
  SYM["symbolic valuation/parity witness"]
  FIX["یک n مثبت ثابت با semantics مدار<br/>OPEN bridge target"]
  DESC["نزول زیر شروع اصلی<br/>OPEN"]
  TERM["رسیدن به 1<br/>OPEN"]
  B1["exceptional-set elimination<br/>UNKNOWN"]
  B2["compatible inverse data → one N<br/>UNKNOWN"]
  B3["coverage + realizability + transition<br/>UNKNOWN"]
  B4["terminal / well-founded bridge<br/>UNKNOWN"]

  DIST -->|"requires_bridge"| B1
  CYL -->|"requires_bridge"| B2
  Z2 -->|"requires_bridge"| B2
  SYM -->|"requires_bridge"| B3
  B1 -->|"required_for"| FIX
  B2 -->|"required_for"| FIX
  B3 -->|"required_for"| FIX
  FIX -->|"does_not_imply without B4"| DESC
  DESC -->|"requires_bridge"| B4
  B4 -->|"conditionally_implies"| TERM

  classDef model fill:#e8eefc,stroke:#3457a1;
  classDef open fill:#ffe7e7,stroke:#a00;
  classDef unknown fill:#eee,stroke:#666,stroke-dasharray: 5 5;
  class DIST,CYL,Z2,SYM model;
  class FIX,DESC,TERM open;
  class B1,B2,B3,B4 unknown;
```

برداشت مجاز: سه bridge نخست جایگزین یکدیگر نیستند. حتی ساختن یک orbit مثبت ثابت، بدون اثبات نزول/terminal semantics، termination را نتیجه نمی‌دهد.

