# G14 — مرز UNKNOWNها

پرسش: نادانسته‌های تعیین‌کنندهٔ فعلی کدام‌اند و چه چیزهایی صرفاً کمبود replay هستند؟ شواهد: `E02`، `E03`، `E05`، `E09`.

```mermaid
flowchart TD
  ROOT["R remains OPEN"]
  U1["UNKNOWN: theorem transferring model witness<br/>to one fixed positive orbit"]
  U2["UNKNOWN: uniform exclusion of all periods/lifts"]
  U3["UNKNOWN: exclusion of every unbounded<br/>aperiodic positive orbit"]
  U4["UNKNOWN: exact audited map equivalence<br/>at current route scope"]
  U5["UNKNOWN: total F1-X descent<br/>for all required lifts"]
  U6["UNKNOWN: a genuinely direct route D"]
  R1["REPLAY GAP: exact Lean 4.24 pin"]
  R2["REPLAY GAP: full Barina computation"]

  U1 -->|"blocks"| U5
  U2 -->|"blocks route E/F subbranch"| ROOT
  U3 -->|"blocks route E/F subbranch"| ROOT
  U4 -->|"blocks route F"| ROOT
  U5 -->|"blocks route F"| ROOT
  U6 -.->|"no candidate"| ROOT
  R1 -.->|"does_not_close root"| ROOT
  R2 -.->|"does_not_close root"| ROOT

  classDef unknown fill:#eee,stroke:#666,stroke-dasharray: 5 5;
  classDef replay fill:#e8eefc,stroke:#3457a1;
  classDef root fill:#ffe7e7,stroke:#a00;
  class U1,U2,U3,U4,U5,U6 unknown;
  class R1,R2 replay;
  class ROOT root;
```

تمایز مهم: `REPLAY GAP` کمبود بازتولید یک claim محدود است؛ رفع آن به‌طور خودکار هیچ `UNKNOWN` ریاضی بالادستی را حل نمی‌کند.

