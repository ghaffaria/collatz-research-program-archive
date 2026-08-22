# G20 — Literature-to-Obligation Crosswalk

پرسش: منابع بیرونی کدام obligation داخلی را تقویت، محدود یا falsify می‌کنند؟ شواهد: `V04` و `V07` تا `V10`.

```mermaid
flowchart LR
  TAO["Tao: logarithmic-density almost-all"]
  TERRAS["Terras: density-one stopping time"]
  WMH["Chang WMH<br/>REFUTED literal"]
  SPEC["Chang spectral/cylinder<br/>INCOMPLETE lift"]
  Z2["Chang Cantor/Z2 route<br/>INCOMPLETE"]
  MERS["Mersenne bypass<br/>LOCAL"]
  DLOG["Chang discrete-log + Laurent<br/>finite support; global bridge incomplete"]
  LEAN["Collatz Lab Lean obstruction<br/>MACHINE-CHECKED narrow"]
  BAR["Barina n&lt;2^71<br/>peer-reviewed finite"]

  OD["OBL-DISTRIBUTIONAL-TO-POINTWISE"]
  OZ["OBL-FIXED-POSITIVE-VS-Z2"]
  B["OBL-MODEL-TO-FIXED-POSITIVE-POINTWISE-LIFT<br/>OPEN"]
  P["OBL-PERIODIC-UNIFORM-CYCLE-EXCLUSION<br/>OPEN"]
  A["OBL-APERIODIC-POSITIVE-IMAGE-EXCLUSION<br/>OPEN"]
  GUARD["mandatory 2^N-1 falsifier<br/>blocks bounded mechanisms"]
  FORMAL["formal local no-go node"]
  FINITE["finite verification node"]
  R["R OPEN"]

  TAO -->|"crosswalked_to"| OD
  TERRAS -->|"crosswalked_to"| OD
  WMH -->|"refutes proposed bridge; leaves"| OD
  SPEC -->|"blocked_by"| OD
  Z2 -->|"blocked_by"| OZ
  OD -->|"depends_on"| B
  OZ -->|"depends_on"| B

  MERS -->|"supported_by"| GUARD
  LEAN -->|"crosswalked_to"| FORMAL
  BAR -->|"crosswalked_to"| FINITE
  DLOG -->|"conditionally_relevant_to"| P
  B -->|"feeds"| P
  B -->|"feeds"| A

  GUARD -.->|"guardrail only"| R
  FORMAL -.->|"does_not_imply"| R
  FINITE -.->|"does_not_imply"| R
  P -.->|"open"| R
  A -.->|"open"| R

  classDef source fill:#e8eefc,stroke:#3457a1;
  classDef local fill:#e8f5e9,stroke:#287b36;
  classDef open fill:#ffe7e7,stroke:#a00;
  classDef guard fill:#fff5cc,stroke:#9c7a00;
  class TAO,TERRAS,WMH,SPEC,Z2,DLOG source;
  class MERS,LEAN,BAR local;
  class OD,OZ,B,P,A,R open;
  class GUARD,FORMAL,FINITE guard;
```

نتیجهٔ راهبردی: ارزش اصلی ادبیات فعلی بیشتر در guardrail، scope correction، finite boundary و تعریف دقیق open obligationهاست؛ هیچ source در snapshot حاضر target-reaching evidence برای `R` نیست.

