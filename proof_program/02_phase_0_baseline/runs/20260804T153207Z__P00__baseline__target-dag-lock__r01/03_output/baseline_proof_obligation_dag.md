# Baseline proof-obligation DAG

This is a reconstruction of the current proof architecture, not a proof. Node statuses come from frozen reports or are explicitly exploratory. Logical closure, machine acceptance, reproducibility, and external acceptance are separate fields in the node ledger.

```text
R [OR; open]
├── F [AND; open]
│   ├── F0 [imported-proved baseline]
│   │   map/iteration/terminal conventions used by the route are aligned
│   ├── F1 [open; decisive]
│   │   every n>1 reaches a raw iterate below its original start
│   │   └── F1-M16 [AND refinement; open]
│   │       ├── M16-PART [imported-proved finite partition]
│   │       ├── L13/16 [imported certificate-verified; local only]
│   │       └── F1-X [open; decisive residual]
│   │           every lift of {7,11,15} mod 16 has first descent
│   └── F2 [imported-proved conditional implication]
│       F1 plus raw-map alignment implies R by strong induction
├── E [AND; open]
│   ├── E0 [imported-proved exhaustive failure-mode split]
│   ├── E1 [open]
│   │   no nontrivial periodic orbit
│   └── E2 [open]
│       no unbounded nonperiodic orbit
└── D [no-candidate]
    genuinely direct universal route

X [exploratory registry; outside root DAG]
P6-counting-to-forward-coverage [unscoped research bridge; outside live DAG]
```

## Edge semantics

- `R` is an OR node: one fully closed, audited end-to-end route would suffice.
- `F` is an AND route: the conventions/bridges, universal first descent, and strong-induction implication must align. `L13/16` alone does not close `F1`; the exact residual `F1-X` remains open.
- `F1-M16` is an AND refinement only if `M16-PART` establishes exhaustive, non-overlapping coverage of all positive starts under the same raw-map/descent definition.
- `E` is an AND route: excluding cycles alone does not exclude unbounded nonperiodic orbits, and vice versa.
- `D` has no theorem chain, so it is not merely an “open last lemma”; it lacks a candidate route.
- `X` contains observations and tools with no root implication until a versioned chain explicitly enters the DAG.

## Decisive open cuts

1. Route `F`: `{F1}`, refined to `{F1-X}` after accepting the exact finite partition and imported local `L13/16` result.
2. Route `E`: `{E1,E2}`.
3. Route `D`: candidate-route discovery itself.
4. Root: every represented OR child remains blocked.

## Admission rule for a new live edge

A candidate enters a live route only when its statement, domain, quantifiers, map semantics, dependencies, implication target, coverage, transition soundness, terminal/well-founded bridge, finite-to-infinite lift, falsifier, and acceptance predicate are explicit. A finite or statistical artifact without those bridges stays in `X`.
