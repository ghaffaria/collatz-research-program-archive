## Morphology and initial DAG

`F1-X` has the mixed quantifier shape `forall n, exists k(n)`. The witness time may be unbounded; requiring one global horizon is a strictly stronger statement. The problem is infinite, deterministic on integers, nonuniform in stopping time, and sensitive to information lost by division. Finite parity cylinders are exact for fixed horizons, but a residue quotient after division generally has multiple successors. The decisive burden is therefore not local algebra but a sound nonuniform finite-time mechanism.

```text
R [open]
└── F route
    ├── raw-map alignment [inherited]
    ├── F1 [open]
    │   └── mod-16 refinement
    │       ├── imported local result on 13 residues
    │       └── F1-X [open; this cycle]
    │           ├── X-COVER: every lift of 7,11,15 is represented
    │           ├── X-SOUND: each abstract edge expands to raw steps
    │           ├── X-FINITE: each represented start reaches a finite checkpoint
    │           ├── X-DESC: a checkpoint is below the original start
    │           └── X-NONUNIFORM: checkpoint time may grow without bound
    └── strong-induction implication [inherited conditional edge]
```

The initial bridge deficit is `X-FINITE + X-NONUNIFORM`: a candidate must force a finite checkpoint for every individual lift while tolerating arbitrarily long increasing prefixes. A finite-depth cover, representative transition, density statement, or synthetic terminal does not meet that burden.
