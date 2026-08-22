# G01 — تعهدات اثباتی و open cut

پرسش: برای رسیدن به `R` چه مسیرهایی بازند و cut فعلی کجاست؟ شواهد: `E01`، `E02`، `E03`، `E04`، `E05`.

```mermaid
flowchart TD
  R["R: همگرایی همهٔ شروع‌های مثبت<br/>OPEN"]
  F["Route F: first descent<br/>OPEN"]
  E["Route E: حذف failure modes<br/>OPEN"]
  D["Route D: مسیر مستقیم<br/>UNKNOWN / no candidate"]
  F0["F0: map equivalence<br/>OPEN"]
  F1["F1: نزول زیر شروع<br/>OPEN"]
  F2["F2: strong induction<br/>CONDITIONAL"]
  L["L13/16<br/>LOCAL"]
  FX["F1-X: همهٔ liftهای 7,11,15<br/>OPEN"]
  B["OBL-MODEL-TO-FIXED-POSITIVE-POINTWISE-LIFT<br/>OPEN decisive bridge"]
  P["uniform periodic exclusion<br/>OPEN"]
  A["aperiodic positive-image exclusion<br/>OPEN"]
  E0["E0: dichotomy<br/>CONDITIONAL/LOCAL"]
  E1["E1: no nontrivial cycles<br/>OPEN"]
  E2["E2: no unbounded aperiodic orbit<br/>OPEN"]

  F -->|"conditionally_implies"| R
  E -->|"conditionally_implies"| R
  D -.->|"alternative_to"| R
  F0 -->|"depends_on"| F
  F1 -->|"depends_on"| F
  F2 -->|"depends_on"| F
  L -->|"covers 13/16"| F1
  FX -->|"covers residual lifts"| F1
  B -->|"requires_bridge"| FX
  B -->|"feeds"| P
  B -->|"feeds"| A
  E0 -->|"depends_on"| E
  E1 -->|"depends_on"| E
  E2 -->|"depends_on"| E
  P -->|"refines"| E1
  A -->|"refines"| E2

  classDef open fill:#ffe7e7,stroke:#a00,color:#300;
  classDef local fill:#e8f5e9,stroke:#287b36,color:#17351d;
  classDef conditional fill:#fff5cc,stroke:#9c7a00,color:#3a2d00;
  classDef unknown fill:#eeeeee,stroke:#666,color:#222,stroke-dasharray: 5 5;
  class R,F,E,F0,F1,FX,B,P,A,E1,E2 open;
  class L local;
  class F2,E0 conditional;
  class D unknown;
```

برداشت مجاز: `B` یک failure مشترک زودهنگام است؛ بستن آن به‌تنهایی `R` را نمی‌بندد. هر route هنوز conjunctionهای باز دیگری دارد.

