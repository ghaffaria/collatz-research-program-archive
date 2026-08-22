# G18 — TCB و مرز اعتماد

پرسش: verdictهای ماشینی به اعتماد به چه اجزایی وابسته‌اند و کدام bytes غایب‌اند؟ شواهد: `V11`، `V12` و `V13`.

```mermaid
flowchart TB
  subgraph LEAN["Lean narrow arithmetic obstruction"]
    LT["exact formal statement + definitions"]
    LS["pinned Lean sources"]
    LK["Lean elaborator/kernel + Std"]
    LA["axioms: propext, Quot.sound"]
    LV["toolchains replayed: 4.23 / 4.32"]
    LO["OS + filesystem"]
    LRES["machine-checked-stated-theorem<br/>narrow scope"]
    L424["declared 4.24 pin unavailable"]
    LFAIL["exact-pin reproducibility-failure"]

    LT -->|"depends_on"| LRES
    LS -->|"trusts"| LRES
    LK -->|"trusts"| LRES
    LA -->|"trusts"| LRES
    LV -->|"replayed_by"| LRES
    LO -->|"trusts"| LRES
    L424 -->|"blocks"| LFAIL
    LFAIL -.->|"does_not_refute"| LRES
  end

  subgraph BARINA["Barina published n&lt;2^71 computation"]
    BC["CPU/GPU/OpenCL code"]
    BS["sieve generators + map bytes"]
    BH["compiler/runtime/driver/hardware"]
    BO["client/network/server orchestration"]
    BR["assignment/completion/checksum records"]
    BCO["full coverage + duplicate safety"]
    B71["published finite B71 claim"]
    BMISS["most run-specific bytes absent"]
    BREP["full replay unavailable"]
    BSMALL["three small blocks replayed"]

    BC -->|"trusts"| B71
    BS -->|"trusts"| B71
    BH -->|"trusts"| B71
    BO -->|"trusts"| B71
    BR -->|"trusts"| B71
    BCO -->|"depends_on"| B71
    BMISS -->|"blocks"| BREP
    BSMALL -->|"supports_only"| BC
    BREP -.->|"does_not_refute paper claim"| B71
  end

  SMOKE["lean_sandbox collatzStep_zero<br/>toolchain smoke only"]
  ROOT["R OPEN"]
  SMOKE -.->|"does_not_imply"| ROOT
  LRES -.->|"does_not_imply"| ROOT
  B71 -.->|"finite does_not_imply universal"| ROOT

  classDef trusted fill:#e8eefc,stroke:#3457a1;
  classDef result fill:#e8f5e9,stroke:#287b36;
  classDef gap fill:#fff5cc,stroke:#9c7a00;
  classDef root fill:#ffe7e7,stroke:#a00;
  class LT,LS,LK,LA,LV,LO,BC,BS,BH,BO,BR,BCO trusted;
  class LRES,B71,BSMALL result;
  class L424,LFAIL,BMISS,BREP,SMOKE gap;
  class ROOT root;
```

برداشت مجاز: کوچک‌تر بودن TCB معمولاً auditability را بهتر می‌کند، اما خودبه‌خود theorem scope را قوی‌تر نمی‌کند.

