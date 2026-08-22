# Target lock and initial obligation DAG

## Target lock

- target: `JOINT-CYCLE-PREDICATE-AND-COVERAGE-v1`;
- map: terminalized odd-only `S_ODD` on positive odd integers;
- source objects: positive nonterminal primitive minimum-normalized cycles of arbitrary finite minimal period `p>=1`;
- requested output: one precise predicate candidate or a `KILL-CANDIDATES` decision;
- acceptance: coverage, strict strengthening beyond the frozen independent-factorwise subclass, non-target-equivalence, a concrete theorem advantage, and a plausible all-`p` mechanism;
- refutation schema: loss of coverage, admission of the frozen Mersenne obstruction without a new mechanism, equivalence of emptiness to E3P, or reduction only after fixing `p`;
- out of scope: E3A, raw-root promotion, compilation, P4 freeze before selection, and further shallow-factorwise variants/scans.

## Morphology

The quantifier burden is

```text
for every finite p>=1,
for every positive nonterminal primitive period-p cycle,
there exists one joint witness,
and a separate all-p theorem must exclude every such witness.
```

Coverage is a forward compilation problem. Emptiness is the difficult reverse/global problem. The bridge deficit is to discard enough exact-cycle information to obtain a genuinely simpler all-period theorem while preserving enough same-orbit correlation to escape the accepted factorwise no-go.

## Initial DAG

```text
E3P-ALL-UNBOUNDED-PERIODS-v1 [OPEN]
└── JOINT-CYCLE-PREDICATE-AND-COVERAGE-v1 [UNSCOPED/OPEN]
    ├── DEF-C: total predicate and admissible witness image
    ├── LEM-C: every real nonterminal cycle maps to a witness
    ├── LEM-C: predicate strictly strengthens frozen Route D/E
    ├── LEM-C: predicate is not target-equivalent
    ├── OBL: uniform all-p witness elimination mechanism
    └── OBL: emptiness lifts to E3P with unchanged quantifiers
```

Any proposal whose all-`p` elimination node is merely `predicate empty` with no new mechanism fails before P4.
