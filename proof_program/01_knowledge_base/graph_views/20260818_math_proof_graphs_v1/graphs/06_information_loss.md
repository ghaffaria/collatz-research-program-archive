# G06 — اطلاعات ازدست‌رفته در abstractionها

پرسش: هر projection چه اطلاعاتی را حفظ یا حذف می‌کند؟ شواهد: `E04`، `E06`، `E07`.

```mermaid
flowchart LR
  ORB["مدار raw یک n ثابت"]
  RES["residue class"]
  WORD["finite parity/valuation prefix"]
  CYL["finite cylinder distribution"]
  STAT["stationary/average model"]
  Z2["Z2/Haar model"]

  ORB -->|"abstracts_to; loses long future"| RES
  ORB -->|"abstracts_to; loses tail"| WORD
  WORD -->|"aggregates; loses identity of n"| CYL
  CYL -->|"averages; loses exceptional points"| STAT
  CYL -->|"inverse_limit; may lose positivity"| Z2

  P1["preserves: finite congruence"]
  P2["preserves: prefix realizability if proved"]
  L1["loses: all-lifts coverage"]
  L2["loses: terminal time / first descent"]
  L3["loses: fixed positive representative"]

  RES -->|"preserves"| P1
  WORD -->|"preserves"| P2
  RES -->|"loses"| L1
  WORD -->|"loses"| L2
  STAT -->|"loses"| L3
  Z2 -->|"loses"| L3

  classDef source fill:#e8f5e9,stroke:#287b36;
  classDef abstraction fill:#e8eefc,stroke:#3457a1;
  classDef loss fill:#ffe7e7,stroke:#a00;
  class ORB source;
  class RES,WORD,CYL,STAT,Z2,P1,P2 abstraction;
  class L1,L2,L3 loss;
```

قاعدهٔ استفاده: یک route فقط وقتی از abstraction عبور می‌کند که برای تمام اطلاعات قرمز یک recovery lemma صریح ارائه کند.

