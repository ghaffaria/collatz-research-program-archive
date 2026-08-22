# DECISION-0007 — P1 F1-X r02 no-survivor preservation and sibling-route selection

Date: `2026-08-06`

Status: `ACCEPTED_FOR_VERSIONED_SIBLING_DISCOVERY_REROUTE`

Authority: prospective autonomous mathematical reroute under `DECISION-0003` and `AUTONOMY_CONTRACT.json`.

## 1. Predecessor import and classification

The predecessor task is `t_384cb317`, run
`20260806T163218Z__P01__F1-X__valuation-checkpoint-totality-triage__r02`.
Its exact controller observation is frozen at
`00_governance/automation/history/P1_F1X_R02_NO_SURVIVOR_t_384cb317.json`
(SHA-256 `e9aa61e7e72940b2253a538c5bf241dbdec7367c9bc8eaf37c0df033ff746097`).
The predecessor task summary is imported there verbatim. Its requested next action is:

```text
Return P1_DISCOVERY_NO_SURVIVOR to collatzproof. A sibling discovery revision should target an unbounded positive-integer image separator or a genuinely new unbounded-state invariant; it must not use finite-state plus bounded correction plus globally bounded block length.
```

The frozen package has manifest SHA-256
`10f833fac7ce653f7d1082a81f0cc76d3696d59c65fc1e3ba72997890c856e52`,
post-freeze replay `PASS`, outcome-neutral validator verdict `ACCEPT`, four admitted
representations, and zero survivors. This is classified as `NO_GO_MATHEMATICAL` for
the tested representation family. It is not a technical failure, not a refutation of
checkpoint totality or F1-X, and not an autonomy-contract hard stop.

## 2. Preservation

The r02 run remains frozen in place and is not edited, moved, duplicated, or reinterpreted.
Canonical index pointers are frozen at:

```text
90_obstructions/OBS-P1-F1X-VCT-R02.pointer.json
  sha256=da6490bdf37132782c8255199d21c72d3d794149bc10f55a906271a345bf307a
91_rejected_routes/REJECT-P1-F1X-VCT-R02.pointer.json
  sha256=8ed594400f2d472d857fc30855ef102710b7d9f81399d73fa7d53a49d2f3fd87
```

Those files are pointers only. Canonical obstruction and rejected-route bytes remain in
the r02 run. The exact obstruction family rules out bounded checkpoint timing and the
listed mechanism classes; it does not rule out an unbounded witness for every fixed
positive integer.

## 3. Decisive cut and sibling route

The decisive open cut remains:

```text
OBL-VCT-R02-TOTALITY / N1-CHECKPOINT-TOTALITY:
For every n>1 with n mod 16 in {7,11,15}, some j>=1 has
m_j=1 or 3^j * 2^A_j > 10^j.
```

The next transition is one fresh P1 discovery lineage:

```text
P01/F1-X/positive-integer-image-separator-triage/r01
```

Its bounded goal is not to assume or restate totality. It must conduct an obstruction-first
representation tournament around either:

1. a non-circular separator distinguishing infinite compatible bad valuation-cylinder
   chains from trajectories of one fixed positive integer; or
2. a genuinely new unbounded-state invariant whose correctness and implication to the
   checkpoint exit event are separate, explicit obligations.

The fresh route must retain every lift `n=16q+r`, `q>=0`, `r in {7,11,15}`, and must expose
all translation losses, quantifiers, terminal semantics, and target-connection bridges.

## 4. Acceptance predicate

A representation may survive only if all of the following are explicit and pass its
cheapest decisive falsifier:

```text
exact source and target objects
bidirectional or loss-accounted translation contract
universal quantifier retained for all scoped positive integers
non-circular correctness statement
strict measurable advantage over restating checkpoint totality
positive-integer image/lifting obligation stated separately
connection to N1 and then to F1-X recorded in a DAG
compatibility with every frozen r02 obstruction
no uniform checkpoint index or globally bounded-block assumption
no average/density/probability-to-universal promotion
```

The tournament must contain 3–6 nonduplicate representations and may select 0–2
survivors. Zero survivors is valid and returns another exact mathematical reroute. A
survivor is discovery evidence only; it does not authorize compilation, verification,
audit, readiness, integration, or release inside the discovery task.

The route must not revive, without a genuinely new hypothesis that defeats the recorded
witness, any of:

- uniform checkpoint index;
- first-renewal forcing;
- globally bounded renewal blocks;
- minimum-representative residue reasoning;
- compactness of finite cylinders without a positive-integer image theorem;
- distributional-to-universal promotion;
- finite-state plus bounded correction plus globally bounded block length.

## 5. Frozen bridge scope

`BL-R02-01` and `BL-R02-02` remain author-side candidate-complete bridge lemmas. A sibling
route may cite their exact frozen statements but may not upgrade them to audited or
verified. They show only how checkpoint totality would imply F1-X; they do not close the
decisive totality cut.

## 6. State and handoff boundary

The controller may record the accepted r02 no-survivor package in current state and the
append-only registries, while keeping:

```text
p3_admissible=false
p3_started=false
integration_started=false
F1-X=open
F1=open
R=open
proof_candidate=none
root_release_gate=FAIL
```

After freezing a new versioned launch prompt, emit exactly one immutable transition
request assigning it to profile `collatzmind` with skills
`the-mind-of-a-mathematician` and `collatz-autonomous-proof-loop`, runtime at most 14400
seconds, and at most 12 goal turns.

This decision authorizes one discovery transition only. It neither proves the Collatz
conjecture nor authorizes root release.
