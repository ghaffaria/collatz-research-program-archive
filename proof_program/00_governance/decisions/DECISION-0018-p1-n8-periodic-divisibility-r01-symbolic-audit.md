# DECISION-0018 — P1 N8 periodic-divisibility r01 arithmetic normal-form survivor to independent symbolic audit

Date: `2026-08-07`

Status: `ACCEPTED_FOR_VERSIONED_NARROW_SYMBOLIC_AUDIT`

Authority: prospective autonomous transition under `DECISION-0003` and `AUTONOMY_CONTRACT.json`.

## 1. Exact predecessor and calibrated classification

The predecessor is task `t_e61ce265`, run
`20260807T001245Z__P01__F1-X__n8-r01-periodic-divisibility-triage__r01`. Its exact
controller observation, including the predecessor task summary and downstream question verbatim, is frozen at:

```text
00_governance/automation/history/P1_N8_PERIODIC_DIVISIBILITY_R01_SURVIVOR_t_e61ce265.json
sha256=1d10f44ec621aae2dfd7a686464d389525ac9e15f928ca7eb71928fc00b5cfa2
```

The discovery package is bound by:

```text
manifest_sha256=c9d322ef24afc9c5f2ca27ae9e2df0d1aa793b50d404aaf7cd9cffe65cb00563
manifest_sidecar_sha256=73d8cf13665a53e8188627d570ce6bbc6b65485d8c113f54f87197a0194de8c0
postfreeze_replay=PASS
postfreeze_replay_sha256=35d694607a443016ad3184a5817b94ed223443be0b8229aafa9c986d7458c605
qualified_validator=ACCEPT
survivor_count=1
survivor_id=R01-ARITHMETIC-CYCLE-NORMAL-FORM
```

The outcome `P1_DISCOVERY_SEPARATOR_SURVIVOR` is classified `GO` only to a fresh, independent,
narrow symbolic implication audit. `GO` accepts package identity and the existence of a sufficiently
explicit author-side candidate. It does not accept the four candidate lemmas as correct and does not
establish canonical-core emptiness, the selected periodic exclusion, the aperiodic sibling, N8, or any
target-reaching theorem.

## 2. Preservation and canonical indexes

The r01 discovery run remains frozen in place. It is not edited, moved, duplicated, or reinterpreted.
Its canonical obstruction and rejected-route bytes are indexed only by new pointers:

```text
90_obstructions/OBS-P1-F1X-N8-PD-R01.pointer.json
sha256=f3957bcc10a66f1e7e21b809ab0fd018421ff3cfe1541119b99d26d2891b5faa

91_rejected_routes/REJECT-P1-F1X-N8-PD-R01.pointer.json
sha256=980c45464593fd27cdbf38c422a7679234030a43d319fce13c662f338be91f68
```

The terminal, noninteger, rotation, negative-denominator, divisibility, unbounded-period, target-boundary,
budget-redundancy, cyclotomic-nonuniformity, and linear-form deficits remain active. No rejected route
may be revived without a new hypothesis that defeats its exact witness.

## 3. Why the next role is the proof auditor

The frozen survivor is symbolic. It contains no finite reduction of the arbitrary-period canonical core,
no machine-ready bounded obligation, no certificate-producing computation, no solver artifact, and no
Lean source. Under `RUN_PROTOCOL.md`, the next role is therefore a fresh Proof Auditor, not the compiler,
certificate verifier, or readiness assessor.

The next profile is `collatzauditor` using `collatz-proof-auditor`. The discovery author and controller
may not certify their own candidate. P3 remains inadmissible: this is an internal arithmetic
normalization, not a frozen cross-field interaction object with a deletion test.

## 4. Frozen narrow audit obligation

The auditor must independently assess the exact frozen author-side statements without repairing them
and without receiving a desired verdict:

1. `BL-PD-R01-01-ARITHMETIC-ROUNDTRIP`: from a positive ordered word with
   `d=2^A-3^p>0`, `d|B`, and `B>d`, does `x=B/d` reconstruct positive odd states,
   exact copied valuations, all-stage nonterminality, and exact return? In particular, audit the suffix
   affine-offset identity, divisibility by `d*2^A_i`, parity argument, and exclusion of state `1`.
2. `BL-PD-R01-02-BUDGET-REDUNDANCY`: on the reconstructed nontrivial positive cycle, does the exact
   reciprocal product identity imply `3^p*2^A<=10^p`? This may show only that the budget is derived;
   it is not a cycle-exclusion theorem.
3. `BL-PD-R01-03-PRIMITIVE-MINIMUM-NORMALIZATION`: does proper-power return descend to the primitive
   root with all predicates retained? Does a primitive exact cycle have distinct states and a unique
   minimum rotation, with transformed offset
   `B^(i)=(3^i B+B_i d)/2^A_i`, `b_0=1`, and every strict prefix-minimum inequality?
4. `BL-PD-R01-04-CANONICAL-EQUIVALENCE`: do the first three statements give both directions between
   selected periodic-tuple counterexamples and the primitive minimum-normalized arithmetic core,
   including finite lifts for deleted power multiplicity and rotation data, without changing any
   quantifier or downstream scope?

The auditor must check every domain and quantifier, the ordered recurrence for `B`, positivity,
integrality, oddness, exact valuations, nonterminality, exact return, product cancellation, affine
fixed-point descent, rotation indexing, uniqueness of the minimum, and the exact implication direction.
It must replay the frozen hostile cases and report the first exact failed predicate for each nonpassing
claim and the strongest surviving formulation.

The auditor must not attempt to prove `OBL-PD-R01-CANONICAL-CORE-EMPTY`. It must not treat normalization
as universal exclusion, impose a period bound, use a no-cycle theorem, infer a reverse A2 decoder, attack
the aperiodic sibling, or enlarge any downstream edge.

Allowed package outcomes are a fixed narrow audit pass, a fixed partial pass with exact failures, a
fixed audit failure with an exact failed predicate or counterexample, or a technical abort. Every
non-hard-stop outcome returns to the controller through one immutable transition request.

## 5. Decisive open cut and fixed proof boundary

Even if all four author-side statements survive independent audit, the open mathematical cut remains:

```text
OBL-PD-R01-CANONICAL-CORE-EMPTY
AND audited normalization/equivalence lemmas
=> OBL-N8-R01-PERIODIC-DIVISIBILITY
```

The canonical-core emptiness premise is not established by this transition. Separately:

```text
OBL-N8-R01-PERIODIC-DIVISIBILITY
AND OBL-N8-R01-APERIODIC-IMAGE
AND imported forward A2
=> N8-SUBCRITICAL-UNBOUNDED-IMAGE
```

Both branch exclusions and N8 remain open. The fixed boundary is:

```text
p3_admissible=false
p3_started=false
integration_started=false
OBL-PD-R01-CANONICAL-CORE-EMPTY=open
OBL-N8-R01-PERIODIC-DIVISIBILITY=open
OBL-N8-R01-APERIODIC-IMAGE=open
N8=open
N1-CHECKPOINT-TOTALITY=open
N4-SCOPED-DOMAIN-COVERAGE=open
F1-X=open
F1=open
F0=open
R=open
proof_candidate=none
root_release_gate=FAIL
```

This decision authorizes exactly one independent symbolic-audit transition. It does not prove the
periodic exclusion, N8, F1-X, F1, R, or the Collatz conjecture and does not authorize root release.
