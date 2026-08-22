# G16 — Claim–Evidence–Audit

پرسش: هر claim اصلی با چه bytes، replay و auditی به چه verdict محدودی رسیده است؟ شواهد: `V03` تا `V07`، `V09` و `V11`.

```mermaid
flowchart LR
  R["R: universal Collatz<br/>OPEN"]

  M["Claim: Mersenne defeats<br/>fixed-depth extinction"]
  ME["2^N-1 exact family + pinned audit"]
  MV["valid-local-result<br/>guardrail"]

  W["Claim: WMH for every odd start"]
  WE["literal quantifiers + n0=1"]
  WV["refuted"]

  L["Claim: Lean artifact proves Collatz"]
  LE["pinned repo + cross-version builds<br/>axioms scan"]
  LV["machine-checked-stated-theorem<br/>narrow obstruction"]
  LG["exact Lean 4.24 replay<br/>reproducibility-failure"]

  B["Claim: Barina covers all positives"]
  BE["peer-reviewed n&lt;2^71 paper<br/>small-block exact replay"]
  BV["finite published scope<br/>full local replay unavailable"]

  M -->|"supported_by"| ME -->|"classified_as"| MV
  W -->|"tested_by"| WE -->|"refutes"| WV
  L -->|"audited_by"| LE -->|"preserves_scope"| LV
  LE -->|"records"| LG
  B -->|"supported_by"| BE -->|"classified_as"| BV

  MV -.->|"does_not_imply"| R
  WV -.->|"does_not_imply"| R
  LV -.->|"does_not_imply"| R
  LG -.->|"does_not_refute narrow theorem"| LV
  BV -.->|"does_not_imply"| R

  classDef claim fill:#e8eefc,stroke:#3457a1;
  classDef evidence fill:#e8f5e9,stroke:#287b36;
  classDef limited fill:#fff5cc,stroke:#9c7a00;
  classDef refuted fill:#ffd0d0,stroke:#700;
  classDef root fill:#ffe7e7,stroke:#a00;
  class M,W,L,B claim;
  class ME,WE,LE,BE evidence;
  class MV,LV,LG,BV limited;
  class WV refuted;
  class R root;
```

نتیجهٔ خوانش: verdict به claim نرمال‌شده و scope خودش متصل است. `integrity`، `replay` و `mathematical implication` سه یال جدا هستند.

