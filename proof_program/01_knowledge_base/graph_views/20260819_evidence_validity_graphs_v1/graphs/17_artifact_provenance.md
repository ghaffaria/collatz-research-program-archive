# G17 — Artifact Provenance

پرسش: یک منبع بیرونی چگونه بدون جهش اعتبار وارد projection پژوهشی می‌شود؟ شواهد: `V01`، `V02` و `V04` تا `V10`.

```mermaid
flowchart LR
  SRC["external source / repository / paper"]
  BYTES["local frozen bytes"]
  MAN["SOURCE_MANIFEST<br/>path + size + SHA-256 + cutoff"]
  CLAIM["CLAIM_INVENTORY<br/>normalized statement + scope"]
  REPRO["REPRODUCIBILITY_LEDGER<br/>replay status + limitations"]
  AUD["independent audits<br/>statement / model / code"]
  VER["EXTERNAL_EVIDENCE_VERDICTS"]
  CROSS["LITERATURE_PROJECT_CROSSWALK"]
  DAG["proof-obligation DAG projection"]
  READY["readiness report"]
  STATE["current state snapshot"]
  WARN["integrity does not imply<br/>mathematical truth"]

  SRC -->|"has_bytes"| BYTES
  BYTES -->|"hashed_as"| MAN
  MAN -->|"normalized_into"| CLAIM
  MAN -->|"references"| REPRO
  CLAIM -->|"audited_by"| AUD
  REPRO -->|"data_for"| AUD
  AUD -->|"classified_as"| VER
  VER -->|"crosswalked_to"| CROSS
  CROSS -->|"references"| DAG
  DAG -->|"decided_by"| READY
  READY -->|"references"| STATE
  MAN -.->|"guardrail"| WARN
  WARN -.->|"blocks invalid promotion"| VER

  classDef identity fill:#e8eefc,stroke:#3457a1;
  classDef audit fill:#e8f5e9,stroke:#287b36;
  classDef decision fill:#fff5cc,stroke:#9c7a00;
  classDef warning fill:#ffe7e7,stroke:#a00;
  class SRC,BYTES,MAN,CLAIM,REPRO identity;
  class AUD,VER,CROSS audit;
  class DAG,READY,STATE decision;
  class WARN warning;
```

قاعدهٔ provenance: هر تغییر source/cutoff/hash نیازمند projection نسخه‌دار تازه است. state فقط پس از gate مجاز به تغییر است؛ این گراف خود هیچ transitionی انجام نمی‌دهد.

