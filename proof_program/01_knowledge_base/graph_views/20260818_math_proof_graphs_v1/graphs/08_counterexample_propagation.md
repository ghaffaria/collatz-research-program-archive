# G08 — انتشار ضد‌مثال و اثر پایین‌دستی

پرسش: یک counterexample دقیق کدام claimها را واقعاً تضعیف می‌کند؟ شواهد: `E05`، `E06`، `E07`.

```mermaid
flowchart TD
  W0["n0=1: empirical limit is delta_1"]
  WMH["literal orbitwise WMH<br/>REFUTED"]
  WTAIL["WMH-based tail route"]
  WROOT["universal termination via WMH"]

  F0["r=2,s=59,L=12,n0=52985"]
  FIB["Fiber-57 all-L absorption<br/>REFUTED"]
  FCAP["channel-capacity / geometric-decay claims"]

  M0["2^N-1 arbitrary long increasing prefix"]
  EXT["fixed-depth extinction<br/>REFUTED"]
  F1["F1 universal first descent<br/>still OPEN"]

  W0 -->|"falsifies"| WMH
  WMH -->|"blocks stated dependency"| WTAIL
  WTAIL -->|"cannot_support"| WROOT
  F0 -->|"falsifies"| FIB
  FIB -->|"weakens"| FCAP
  M0 -->|"falsifies"| EXT
  M0 -.->|"does_not_refute"| F1

  classDef witness fill:#ffe7e7,stroke:#a00;
  classDef refuted fill:#ffd0d0,stroke:#700;
  classDef open fill:#fff5cc,stroke:#9c7a00;
  class W0,F0,M0 witness;
  class WMH,FIB,EXT refuted;
  class WTAIL,WROOT,FCAP,F1 open;
```

قاعدهٔ انتشار: status فقط روی dependencyهای صریح حرکت می‌کند. ضد‌مثال یک lemma به‌طور خودکار sibling route یا خود `R` را refute نمی‌کند.

