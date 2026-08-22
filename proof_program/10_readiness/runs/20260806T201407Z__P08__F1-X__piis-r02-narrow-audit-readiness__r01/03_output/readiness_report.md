# P8 readiness assessment — fixed P7 PIIS r02 narrow audit pass

## Root status and governing result

`R` is open and the root release gate is `FAIL`. The fixed PIIS architecture remains
mathematically blocked at `N8 / OBL-PIIS-R01-SUBCRITICAL-UNBOUNDED-IMAGE`, while N4 and later
lifting/audit obligations also remain open. No proof-candidate state is created.

Package outcome: `READINESS_ABORTED_TECHNICAL`.

The outcome is technical because the launch contract requires all 32 P7-listed source path
identities to match live before scaffold creation, and the first failed conjunction member is:

```text
LIVE_P7_SOURCE_IDENTITY_MATCH[00_governance/state/program_state.json] failed: expected size_bytes=6985 sha256=8685db0c8b8b144e3b3f2be68ab5a9125fe1cb6b3f0c9aa7034e55c6b2656b6d; observed size_bytes=8676 sha256=a25dd82414eeaac529f65de93718adb5f5df41b2aceb6b010bc11c64ca362d3f
```

The four mismatches are exactly `program_state.json`, `CURRENT_STATE.md`, and the two append-only
registries. Their live bytes match the separately frozen current P8 launch identities, so the
observed change is consistent with the authorized controller transition. Nevertheless the prompt
contains no assessor-authorized exception to its 32-path live replay predicate. This report records
the exact conflict and returns it for versioned governance repair; it does not silently weaken the
predicate.

## 1. Frozen target and map convention

Raw map:

```text
C(n)=n/2 if n is even;
C(n)=3n+1 if n is odd.
```

Target:

```text
R: for every n in Z_{>0}, there exists k>=0 such that C^k(n)=1.
```

The local odd-only map sends odd `m>1` to `(3m+1)/2^v2(3m+1)` and stops at `1`.
Step simulation and reaching-1 equivalence with raw `C` are exposed as node F0; no fixed F0 audit
is imported here.

## 2. Strongest supported result

The fixed P7 report retains `AUDIT_PASS` for exactly R02-C1 through R02-C4, the minimal fixed-start
`N6=>N7` edge, and the separately typed N5A/N5B abstract-chain translation. Their strongest result
class is `valid-local-result`. The permitted target-facing consequence is only:

```text
For every fixed positive odd start, no infinite nonterminal exact itinerary has bounded E_j.
```

This is N7. It does not exclude unbounded but subcritical E, prove checkpoint activation, cover all
downstream lifts, or imply F1-X, F1, or R. The P7 phrase
`proof-candidate-no-gap-found-in-this-audit` is an auditor calibration confined to the six local
predicates, not a program proof-candidate label.

## 3. AND/OR proof-obligation DAG

```text
R-COLLATZ-RAW                                      [OR, open]
├── ROUTE-F-FIRST-DESCENT                          [AND, live-open]
│   ├── F0 map/simulation equivalence              [open evidence obligation]
│   ├── F1 universal first descent                 [open]
│   │   ├── F1-X scoped first descent              [AND, open]
│   │   │   ├── N1 checkpoint totality             [AND, open]
│   │   │   │   ├── N7 bounded-excess exclusion    [proved at fixed odd-start scope]
│   │   │   │   │   └── N6 + audited N6=>N7 edge  [proved local]
│   │   │   │   ├── N8 unbounded/subcritical cut   [open, decisive]
│   │   │   │   └── N4 all scoped lifts            [open]
│   │   │   ├── N2 checkpoint→odd descent          [claimed, unaudited here]
│   │   │   ├── N3 odd→raw simulation              [claimed, unaudited here]
│   │   │   └── N4 all scoped lifts                [open]
│   │   └── F1-X→F1 complementary coverage         [open]
│   └── F2 strong-induction bridge                 [open evidence obligation]
├── ROUTE-E-FAILURE-MODES                          [AND, live-unassessed]
│   ├── E0 counterexample dichotomy                [open evidence obligation]
│   ├── E1 no nontrivial cycles                    [open]
│   └── E2 no unbounded nonperiodic orbit          [open]
└── ROUTE-D-DIRECT                                 [no candidate]

Local semantic layer, not a bypass to N8:
C1 AND finite terminal mask <=> C2
C1 + compatible/cofinal chain <=> C3
C1 AND C3 AND all-stage nonterminality <=> C4 / N5A↔N5B
```

Every model/certificate category remains separately typed: domain coverage=N4; transition and
encoding soundness=C1/C2; finite-to-infinite model semantics=C3/C4; exact certificate replay=not
applicable because no certificate exists; terminal/well-founded bridge remains open on the root
route; lifting=N4/F1-X/F1; final implication=R.

## 4. Dependency deletion and route status

- Delete N5A/N5B from the fixed-start edge: `N6=>N7` is unchanged. N5 is not a dependency.
- Delete all-stage nonterminality from the abstract translation: `(4,2,2,...)` refutes it.
- Delete N8 from `N7 AND N8 AND N4 => N1`: the unbounded-but-subcritical branch survives.
- Delete N4: universal coverage of all `16q+r`, `r in {7,11,15}`, is lost.

Live route F therefore retains N8 as the earliest exact PIIS cut. Route E is live but unassessed and
requires both cycle and unbounded-nonperiodic-orbit exclusions; cycle work alone is insufficient.
Route D has no candidate. The exploratory route is not a proof route.

Refuted or blocked subroutes remain retired: pure congruence as terminalized prefix; stabilization
alone as an infinite terminalized itinerary; abstract unbounded E alone as checkpoint activation;
minimum-representative/finite-horizon lifting; and promotion from finite regressions.

## 5. Decisive open cut

```text
N8 / OBL-PIIS-R01-SUBCRITICAL-UNBOUNDED-IMAGE:
No scoped fixed positive odd integer has an infinite nonterminal exact itinerary
with E_j unbounded and 3^j*2^(j+E_j)<=10^j for every j.
```

N7 closes only the bounded-E branch. C4's imported identity only rewrites the checkpoint inequality;
it supplies no unboundedness-to-rate implication. Thus N8 is a new universal bridge, not a small
implementation detail.

## 6. Maturity mapping

| Claim | Fixed maturity |
|---|---|
| Raw R, F1, F1-X, N1, N4, N8, E1, E2 | 2 — `precise-conjecture` |
| P7/P8 package identity replays and bounded regressions | 4 — `reproducible-finite-computation` at identity/finite scope only |
| R02-C1, C2, C3, C4 | 5 — `valid-local-lemma` |
| N6, audited N6=>N7, N7, N5A/N5B translation, imported checkpoint identity | 5 — `valid-local-lemma` |
| Canonical route implications whose antecedents remain open | 6 — `conditional-theorem` architecture only |

The eleven-label scale is preserved in the node ledger: observation/analogy; precise conjecture;
empirical result; reproducible finite computation; valid local lemma; conditional theorem;
proof candidate with open obligations; proof candidate with no known gap in an initial audit;
machine-checked statement with audited TCB; independently reproduced review-ready claim; and
peer-reviewed/community-accepted claim. No target claim qualifies for labels 7–11, and no social
label is self-issued.

## 7. Separate readiness axes

- Theorem strength: valid local symbolic results; universal root open.
- Logical audit: one independent P7 symbolic audit for six narrow predicates; N8 and every
  target-reaching implication are unassessed or open.
- Machine assurance: no certificate, verifier, solver proof, or kernel check. Verifier status is
  `not_applicable_symbolic_packet_no_certificate`.
- Reproducibility: P7 manifest, sidecar, exact file set, modes, and package size replay. The separate
  32-path live-source conjunction fails as recorded above.
- Publication maturity: frozen local packets, not a root manuscript or proof-candidate bundle.
- Peer review: none imported.
- Community acceptance: unassessed.

These axes are not averaged.

## 8. Proof-candidate and release gate

The root gate fails because the complete logical route is open, target lifting is unaudited,
reproducibility has the recorded preflight defect, there is no root manuscript/package, and no
external peer review exists. Certificate replay is `NOT_APPLICABLE` for this symbolic packet, not a
pass and not additional mathematical strength. The external root-release gate has not been reached.

The detailed pass/fail/unknown ledger is in `readiness_snapshot.json`.

## 9. Minimal next actions

1. Controller governance repair: freeze immutable historical snapshots for the four P7 state/registry
   identities, or issue a revised two-snapshot predicate that explicitly distinguishes P7 historical
   input identity from current controller state. Preserve this failed predicate and relaunch a fresh
   P8 revision; do not edit this run.
2. After a repaired readiness transition classifies the mathematical open cut, return N8 to discovery
   with the bounded question recorded in `decisive_open_cut.json`.

## 10. Fixed boundary and limits

```text
p3_admissible=false
p3_started=false
integration_started=false
N8=open
N1-CHECKPOINT-TOTALITY=open
N4-SCOPED-DOMAIN-COVERAGE=open
F1-X=open
F1=open
R=open
proof_candidate=none
root_release_gate=FAIL
```

Assessment date: `2026-08-06`. Source cutoff: `2026-08-06T19:51:51Z`. Network and external literature were
not used. The fixed auditor reports were imported at exact scope; no theorem was reaudited, repaired,
formalized, or released.
