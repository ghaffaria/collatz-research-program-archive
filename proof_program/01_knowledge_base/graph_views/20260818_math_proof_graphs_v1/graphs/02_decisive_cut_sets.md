# G02 — برش‌های تعیین‌کننده

پرسش: کدام بستهٔ تعهدات، در صورت اثبات، می‌تواند یک route کامل را ببندد؟ این‌ها **working cut** هستند، نه ادعای formal minimum cut. شواهد: `E01`، `E02`، `E05`.

```mermaid
flowchart LR
  R["R OPEN"]
  CF["Working cut F<br/>{F0, F1, F2}"]
  CE["Working cut E<br/>{E0, E1, E2}"]
  CD["Working cut D<br/>{direct universal theorem}<br/>UNKNOWN"]
  F1C["Selected F1 frontier<br/>{L13/16, F1-X, coverage}"]
  BC["Current bridge frontier<br/>{pointwise lift, periodic exclusion,<br/>aperiodic exclusion}"]

  CF -->|"conditionally_implies"| R
  CE -->|"conditionally_implies"| R
  CD -.->|"could_imply if specified"| R
  BC -->|"working_cut for selected subroutes"| F1C
  F1C -->|"working_cut for F1"| CF

  classDef open fill:#ffe7e7,stroke:#a00;
  classDef unknown fill:#eee,stroke:#666,stroke-dasharray: 5 5;
  class R,CF,CE,F1C,BC open;
  class CD unknown;
```

برداشت مجاز: سه گرهٔ bridge frontier مصرف‌کننده‌ها و scopes متفاوت دارند؛ نباید آن‌ها را یک lemma واحد فرض کرد. حداقل‌بودن این مجموعه `UNKNOWN` است.

