# G09 — periodic در برابر aperiodic

پرسش: نقیض `R` چگونه به دو شاخهٔ مستقل تقسیم می‌شود؟ شواهد: `E01`، `E02`، `E04`، `E05`.

```mermaid
flowchart TD
  NR["not R: یک مدار مثبت هرگز به 1 نمی‌رسد"]
  E0["E0: bounded integer orbit repeats<br/>failure-mode dichotomy"]
  PER["eventually periodic<br/>nontrivial cycle"]
  APER["unbounded aperiodic orbit"]
  E1["E1: exclude every nontrivial cycle<br/>OPEN"]
  E2["E2: exclude every unbounded aperiodic orbit<br/>OPEN"]
  ER["Route E = E0 AND E1 AND E2<br/>OPEN"]
  R["R"]

  NR -->|"classified_by"| E0
  E0 -->|"branch"| PER
  E0 -->|"branch"| APER
  E1 -->|"excludes"| PER
  E2 -->|"excludes"| APER
  E0 -->|"depends_on"| ER
  E1 -->|"depends_on"| ER
  E2 -->|"depends_on"| ER
  ER -->|"conditionally_implies"| R
  E1 -.->|"does_not_imply"| E2
  E2 -.->|"does_not_imply"| E1

  classDef open fill:#ffe7e7,stroke:#a00;
  classDef split fill:#e8eefc,stroke:#3457a1;
  class NR,PER,APER,E1,E2,ER,R open;
  class E0 split;
```

نتیجهٔ راهبردی: کار periodic و aperiodic می‌تواند از نظر ریاضی مستقل پیش برود، اما فقط fan-in هر دو همراه با E0 می‌تواند route E را کامل کند.
