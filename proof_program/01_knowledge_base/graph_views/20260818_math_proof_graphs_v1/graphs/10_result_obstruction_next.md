# G10 — نتیجه، مانع، تعهد بعدی

پرسش: قوی‌ترین نتایج محدود فعلی چه obstructionی را آشکار می‌کنند و سؤال بعدی چیست؟ شواهد: `E05`، `E07`.

```mermaid
flowchart LR
  M["Mersenne bypass<br/>LOCAL"]
  MO["bounded-depth mechanisms fail"]
  MN["تعهد بعدی: unbounded-memory یا global compiler"]

  C["carry endpoint permutation<br/>LOCAL"]
  CO["finite-cylinder ≠ fixed-orbit independence"]
  CN["تعهد بعدی: pointwise lift / realizability"]

  G["cycle-gap checked to L≤10000<br/>FINITE"]
  GO["finite replay ≠ all L"]
  GN["تعهد بعدی: complete Laurent specialization"]

  B["Barina n&lt;2^71<br/>FINITE CLAIM"]
  BO["finite frontier ≠ universal cycle exclusion"]
  BN["تعهد بعدی: uniform all-period/all-lift theorem"]

  M -->|"exposes"| MO -->|"suggests_next"| MN
  C -->|"exposes"| CO -->|"suggests_next"| CN
  G -->|"exposes"| GO -->|"suggests_next"| GN
  B -->|"exposes"| BO -->|"suggests_next"| BN

  classDef result fill:#e8f5e9,stroke:#287b36;
  classDef obstacle fill:#ffe7e7,stroke:#a00;
  classDef next fill:#fff5cc,stroke:#9c7a00;
  class M,C,G,B result;
  class MO,CO,GO,BO obstacle;
  class MN,CN,GN,BN next;
```

یال `suggests_next` پیشنهاد پژوهشی این projection است و verdict canonical محسوب نمی‌شود.

