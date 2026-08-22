# G04 — دامنه و کمیت‌گذارها

پرسش: کدام انتقال‌های رایج از نظر دامنه یا quantifier نامعتبرند؟ شواهد: `E04`، `E06`، `E07`.

```mermaid
flowchart TB
  FIN["finite range<br/>برای n&lt;B"]
  REP["یک representative از residue"]
  LIFTS["همهٔ liftهای residue"]
  CYL["uniform finite cylinder"]
  AE["Haar-a.e. در Z2"]
  DEN["density-one / average"]
  FIX["یک مدار مثبت ثابت"]
  ALL["برای هر n مثبت"]

  FIN -.->|"does_not_imply"| ALL
  REP -.->|"does_not_imply"| LIFTS
  CYL -.->|"does_not_imply"| FIX
  AE -.->|"does_not_imply; N is Haar-null"| FIX
  DEN -.->|"does_not_imply"| ALL
  FIX -.->|"does_not_imply one→all"| ALL
  LIFTS -->|"required scope for F1-X"| ALL

  classDef weak fill:#e8eefc,stroke:#3457a1;
  classDef target fill:#ffe7e7,stroke:#a00;
  class FIN,REP,CYL,AE,DEN,FIX weak;
  class LIFTS,ALL target;
```

قاعدهٔ استفاده: هر claim باید domain، ترتیب quantifierها و map خود را روی گره حمل کند. هیچ یال نقطه‌چین بالا implication نیست.

