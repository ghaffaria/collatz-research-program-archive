# G13 — نسب‌شناسی ایده‌ها و routeها

پرسش: چه مسیرهایی refuted، duplicate، retired یا strategy-blocked شده‌اند؟ شواهد: `E02`، `E05`، `E11`.

```mermaid
flowchart LR
  R08["historical R08<br/>REFUTED: hash mismatch"]
  R23["rotation-code R23<br/>REFUTED: author error"]
  R23V2["corrected R23v2<br/>strategy-blocked: zero survivor"]
  SPEC["spectral-cylinder route"]
  R20["earlier ensemble-to-orbit route"]
  BOUNDED["finite-state + bounded correction<br/>strategy-blocked"]
  MERS["Mersenne obstruction"]
  MODEL["model-to-fixed-positive bridge<br/>OPEN"]

  R23V2 -->|"supersedes"| R23
  SPEC -->|"duplicates"| R20
  R08 -->|"cannot_support"| MODEL
  R23V2 -->|"does_not_close"| MODEL
  MERS -->|"blocks"| BOUNDED
  R20 -->|"exposes"| MODEL
  SPEC -->|"exposes same cut"| MODEL

  classDef dead fill:#ffd0d0,stroke:#700;
  classDef blocked fill:#fff5cc,stroke:#9c7a00;
  classDef open fill:#ffe7e7,stroke:#a00;
  class R08,R23 dead;
  class R23V2,SPEC,R20,BOUNDED,MERS blocked;
  class MODEL open;
```

قاعدهٔ احیا: route مرده یا duplicate فقط با mechanism تازه، semantics اصلاح‌شده و theorem advantage سنجش‌پذیر می‌تواند نسخهٔ successor بگیرد.

