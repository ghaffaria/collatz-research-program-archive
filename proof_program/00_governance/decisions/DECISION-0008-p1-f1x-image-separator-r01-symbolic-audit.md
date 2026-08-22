# DECISION-0008 — P1 F1-X image-separator r01 survivor routing to independent symbolic audit

Date: `2026-08-06`

Status: `ACCEPTED_FOR_VERSIONED_NARROW_SYMBOLIC_AUDIT`

Authority: prospective autonomous transition under `DECISION-0003` and `AUTONOMY_CONTRACT.json`.

## 1. Exact predecessor and classification

The predecessor task is `t_496964b4`, run
`20260806T171951Z__P01__F1-X__positive-integer-image-separator-triage__r01`.
Its exact controller observation is frozen at
`00_governance/automation/history/P1_F1X_IMAGE_SEPARATOR_R01_SURVIVOR_t_496964b4.json`.
The task summary and requested next action are imported there verbatim.

The package manifest has SHA-256
`9951cb795b9298c2cb033415cd752978dbd45bf303616d3120625decb6307099`;
the manifest sidecar has SHA-256
`c49a07ea0b57738983badf7c6298d521b8a6e3007648bf0675fa99ba2407782c`;
the fresh read-only post-freeze replay is `PASS`; the outcome-neutral validator verdict is
`ACCEPT`; and the package contains one discovery-only survivor,
`R01-EXACT-CYLINDER-CARRY-EXCESS`.

This outcome is classified `GO` only to a separately governed narrow symbolic audit. It is
not a correctness verdict, a machine-ready obligation, a certificate, a verified implication,
or a closure of any target-reaching cut.

## 2. Preservation and canonical indexes

The r01 discovery run remains frozen in place. It is not edited, moved, duplicated, or
reinterpreted. Its obstruction and rejected-route bytes remain canonical in that run and are
indexed only by the following new immutable pointers:

```text
90_obstructions/OBS-P1-F1X-PIIS-R01.pointer.json
91_rejected_routes/REJECT-P1-F1X-PIIS-R01.pointer.json
```

The earlier valuation-checkpoint r02 package and its pointers also remain unchanged. The r01
survivor does not revive any r02 or r01 rejected mechanism.

## 3. Why the next role is the proof auditor

The frozen handoff expressly authorizes the controller to choose an obligation freeze or an
independent symbolic audit for the candidate statements. `RUN_PROTOCOL.md` routes a symbolic
candidate without a machine artifact to the Proof Auditor. No compiler or certificate verifier
is admissible because no finite certificate, solver artifact, Lean source, or machine-ready
acceptance predicate exists.

The prior P2 `p3_input_proposal.json` is bound to an older P1 no-survivor package and explicitly
contains no P1 survivor packet. Discovery of a new survivor does not itself establish genuine
cross-field interaction. This transition therefore does not start P3, does not assert P3
admissibility, and does not perform a no-genuine-integration bypass. Any later P3 transition
requires a fresh hash-pinned input/admission decision and an explicit interaction/deletion test.

## 4. Frozen symbolic audit obligation

A fresh profile `collatzauditor`, using `collatz-proof-auditor`, must independently assess these
four author-side statements on their exact frozen domains:

1. `BL-PIIS-R01-01`: the affine identity and the exact valuation-cylinder modulus/residue
   formula, including the odd quotient bit;
2. `BL-PIIS-R01-02`: the positive-integer image characterization by eventual stabilization of
   least nonnegative exact-cylinder residues;
3. `LEM-PIIS-R01-03`: every fixed positive odd start either reaches terminal state 1 or has
   unbounded `E_j=A_j-j`;
4. `BL-PIIS-R01-04`: the exact checkpoint/excess-rate identity.

The auditor must report the earliest failed predicate for every rejected statement, check
quantifiers, domains, terminal semantics, and every claimed implication edge, and state the
strongest surviving narrow result. It must separately test whether `N5 AND N6 => N7` is justified.
It may not infer `N8`, checkpoint totality, F1-X, F1, or R.

Allowed outcomes are a fixed narrow audit pass, a fixed partial pass with exact failed claims, or
an audit failure with an exact counterexample/failed predicate. Every outcome returns to the
controller through one immutable request. A pass may promote only the exact audited narrow
statements; it does not authorize readiness or root release.

## 5. Decisive open cut and fixed proof boundary

Even if all four candidate statements survive audit, the decisive open cut remains:

```text
OBL-PIIS-R01-SUBCRITICAL-UNBOUNDED-IMAGE:
exclude a scoped positive-integer infinite nonterminal exact itinerary for which
E_j is unbounded while 3^j * 2^(j+E_j) <= 10^j for every j.
```

The following remain fixed:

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

This decision authorizes one independent symbolic-audit transition only. It neither proves the
Collatz conjecture nor authorizes root release.
