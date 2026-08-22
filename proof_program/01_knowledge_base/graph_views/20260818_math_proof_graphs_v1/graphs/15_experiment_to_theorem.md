# G15 — از آزمایش تا قضیه

پرسش: یک مشاهده یا computation چگونه بدون جهش scope به evidence قابل‌استفاده تبدیل می‌شود؟ شواهد: `E01`، `E07`، `E11`.

```mermaid
flowchart LR
  OBS["OBS: observation / experiment"]
  HYP["HYP: falsifiable hypothesis"]
  DEF["DEF-C: exact definitions + map + domain"]
  LEM["LEM-C: candidate lemma"]
  OBL["OBL: frozen obligation + acceptance predicate"]
  ART["candidate artifact / symbolic packet"]
  VER["independent verifier<br/>if machine artifact"]
  AUD["independent implication/scope audit"]
  READY["readiness update"]
  ROOT["root implication<br/>only if complete"]
  FAIL["counterexample / scope failure"]

  OBS -->|"suggests"| HYP
  HYP -->|"requires"| DEF
  DEF -->|"refines"| LEM
  LEM -->|"freeze_as"| OBL
  OBL -->|"implements"| ART
  ART -->|"verified_by"| VER
  ART -->|"audited_by when symbolic"| AUD
  VER -->|"audited_by"| AUD
  AUD -->|"decided_by"| READY
  READY -->|"conditionally_implies"| ROOT
  HYP -->|"tested_by"| FAIL
  LEM -->|"tested_by"| FAIL
  FAIL -->|"routes_to obstruction/revision"| HYP

  classDef early fill:#e8eefc,stroke:#3457a1;
  classDef gate fill:#fff5cc,stroke:#9c7a00;
  classDef root fill:#ffe7e7,stroke:#a00;
  classDef fail fill:#ffd0d0,stroke:#700;
  class OBS,HYP,DEF,LEM early;
  class OBL,ART,VER,AUD,READY gate;
  class ROOT root;
  class FAIL fail;
```

Stop rule: compile موفق، نبود counterexample، majority agent یا finite verification هیچ‌کدام اجازهٔ پرش مستقیم به `ROOT` نمی‌دهند.

