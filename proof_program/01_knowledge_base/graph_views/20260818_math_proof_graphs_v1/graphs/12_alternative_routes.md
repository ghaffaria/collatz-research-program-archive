# G12 — مسیرهای جایگزین اثبات و پژوهش

پرسش: routeهای رسمی و candidateهای W2 چه نسبت منطقی دارند؟ شواهد: `E01`، `E05`، `E12`.

```mermaid
flowchart LR
  R["R OPEN"]
  F["F: first descent<br/>formal route OPEN"]
  E["E: failure modes<br/>formal route OPEN"]
  D["D: direct universal route<br/>UNKNOWN / no candidate"]
  X["X: exploratory<br/>not a proof route"]
  A["W2 Route A:<br/>counterexample compiler<br/>HYP"]
  B["W2 Route B:<br/>unbounded-memory renewal rank<br/>HYP"]
  BR["pointwise-lift bridge<br/>OPEN"]

  F -->|"conditionally_implies"| R
  E -->|"conditionally_implies"| R
  D -.->|"alternative_to"| R
  X -.->|"may_generate hypothesis"| F
  X -.->|"may_generate hypothesis"| E
  A -->|"candidate_for"| BR
  B -->|"candidate_for"| BR
  A <-->|"alternative_to / tournament"| B
  BR -->|"could_support"| F
  BR -->|"could_support"| E

  classDef formal fill:#ffe7e7,stroke:#a00;
  classDef hyp fill:#fff5cc,stroke:#9c7a00,stroke-dasharray: 5 5;
  classDef unknown fill:#eee,stroke:#666,stroke-dasharray: 5 5;
  class R,F,E,BR formal;
  class A,B,X hyp;
  class D unknown;
```

هشدار: Route A/B هنوز به proof DAG admission نرسیده‌اند. تنها در صورت statement دقیق، theorem advantage، falsifier و audit مستقل می‌توانند یک obligation محدود را هدف بگیرند.

