# G19 — Statement Alignment

پرسش: ادعای انسانی، statement دقیق و قوی‌ترین implication audited چه تفاوتی دارند؟ شواهد: `V06` و `V10` تا `V13`.

```mermaid
flowchart LR
  subgraph LANE1["Lean alignment"]
    LI["informal: Lean artifact proves Collatz"]
    LF["formal: narrow modular/residue<br/>arithmetic obstruction"]
    LB["build: cross-version machine check"]
    LAU["audit: machine-checked-stated-theorem<br/>no root implication"]
    LI -->|"normalized_into"| LF -->|"implemented_by"| LB -->|"audited_by"| LAU
  end

  subgraph LANE2["Barina alignment"]
    BI["inflated: verifies all positives"]
    BF["exact B71: forall 1≤n&lt;2^71,<br/>some raw iterate reaches 1"]
    BE["paper + code inspection + small replay"]
    BAU["peer-reviewed finite scope;<br/>full local replay unavailable"]
    BI -->|"scope_reduction"| BF -->|"supported_by"| BE -->|"audited_by"| BAU
  end

  subgraph LANE3["Smoke theorem alignment"]
    SI["inflated: Lean compile = proof progress"]
    SF["exact: collatzStep 0 = 0"]
    SAU["toolchain smoke only"]
    SI -->|"normalized_into"| SF -->|"classified_as"| SAU
  end

  ROOT["R: forall positive n, reaches 1<br/>OPEN"]
  LI -->|"refuted as stated"| LAU
  BI -->|"refuted as stated"| BAU
  LAU -.->|"does_not_imply"| ROOT
  BAU -.->|"does_not_imply"| ROOT
  SAU -.->|"does_not_imply"| ROOT

  classDef informal fill:#ffd0d0,stroke:#700;
  classDef exact fill:#e8eefc,stroke:#3457a1;
  classDef evidence fill:#e8f5e9,stroke:#287b36;
  classDef limited fill:#fff5cc,stroke:#9c7a00;
  classDef root fill:#ffe7e7,stroke:#a00;
  class LI,BI,SI informal;
  class LF,BF,SF exact;
  class LB,BE evidence;
  class LAU,BAU,SAU limited;
  class ROOT root;
```

Gate پیشنهادی: قبل از پذیرش هر artifact، statement رسمی، map، domain، quantifierها، axioms و claimed implication باید در یک ردیف alignment ثابت شوند.

