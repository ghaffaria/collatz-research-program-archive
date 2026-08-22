# G07 — گراف حمله به ادعا

پرسش: ارزان‌ترین آزمون ابطال برای خانواده‌های اصلی claim چیست؟ شواهد: `E07`، `E11`، `E12`.

```mermaid
flowchart LR
  C1["fixed-depth extinction / bounded block"]
  C2["residue representative covers class"]
  C3["ensemble/Z2 implies fixed orbit"]
  C4["one-step contraction implies first descent"]
  C5["cycle exclusion implies termination"]
  C6["history rank is past-computable"]

  T1["2^N-1 long-growth family"]
  T2["same-residue incompatible lifts<br/>e.g. 7 vs 23"]
  T3["N is Haar-null / exceptional-point test"]
  T4["orbit 27: contraction still above start"]
  T5["unbounded aperiodic branch"]
  T6["future-oracle / unknown terminal-time audit"]

  T1 -->|"falsifies mechanism"| C1
  T2 -->|"falsifies coverage shortcut"| C2
  T3 -->|"blocks transfer"| C3
  T4 -->|"falsifies implication"| C4
  T5 -->|"falsifies sufficiency"| C5
  T6 -->|"falsifies admissibility"| C6

  classDef claim fill:#fff5cc,stroke:#9c7a00;
  classDef attack fill:#ffe7e7,stroke:#a00;
  class C1,C2,C3,C4,C5,C6 claim;
  class T1,T2,T3,T4,T5,T6 attack;
```

دامنهٔ verdict: این تست‌ها یک **mechanism یا implication مشخص** را رد یا مسدود می‌کنند؛ هیچ‌کدام خود حدس کولاتز را refute نمی‌کنند.

