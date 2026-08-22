# DECISION-0021 — P1 N8 PD canonical-core r01 per-period envelope survivor to independent symbolic audit

Date: `2026-08-07`

Status: `ACCEPTED_FOR_VERSIONED_NARROW_SYMBOLIC_AUDIT`

Authority: prospective autonomous transition under `DECISION-0003` and `AUTONOMY_CONTRACT.json`.

## 1. Exact predecessor and calibrated classification

The predecessor is task `t_b923d2fd`, run
`20260807T023055Z__P01__F1-X__n8-pd-r01-canonical-core-empty-triage__r01`. Its exact controller
observation, including the task summary and recommended controller question verbatim, is frozen at:

```text
00_governance/automation/history/P1_N8_PD_CANONICAL_CORE_R01_ENVELOPE_SURVIVOR_t_b923d2fd.json
sha256=1eb52aa9dfe1566dc194b208da33d99576883b3477b926fd7615ad135f8ebcfe
```

The discovery package is bound by:

```text
manifest_sha256=6de400902d533b42885fec3d6183d41555957f34fc87121cf9026f1a4bf4dcea
manifest_sidecar_sha256=88dfeabfd4d43067eb723cbbf210e096005811492762019bea3600948430aab0
postfreeze_replay=PASS
postfreeze_replay_file_sha256=8243779d6abd7092b41b5847369bff88afeb42f51a5f00b6da8cb35c33878b9f
qualified_validator=ACCEPT
survivor_count=1
survivor_id=R01-PER-PERIOD-DISTINCT-STATE-ENVELOPE
```

The outcome `P1_DISCOVERY_SEPARATOR_SURVIVOR` is classified `GO` only to a fresh, independent,
narrow symbolic implication audit. `GO` accepts package identity and that the author-side candidate is
explicit enough to audit. It does not accept any of the three new lemmas as correct, does not certify the
bounded scans, and does not establish the uniform-family rejection premise, canonical-core emptiness,
either N8 branch exclusion, N8, or any target-reaching theorem.

## 2. Preservation and canonical indexes

The P1 r01 run remains frozen in place. It is not edited, moved, duplicated, or reinterpreted. Its
canonical obstruction and rejected-route bytes are indexed only by new pointers:

```text
90_obstructions/OBS-P1-F1X-N8-PD-CORE-R01.pointer.json
sha256=fb8ed89fb51d0fccc5209eca133b12420a225b55960f2a31563e368db58e03f2

91_rejected_routes/REJECT-P1-F1X-N8-PD-CORE-R01.pointer.json
sha256=32a9fd78ea7c7d25eb5aa239eb4cde7f467833eae08dd128d6af7d3974fd9965
```

The envelope-tail obstruction is decisive against using the envelope as a stand-alone universal period
sieve: the author records `E_70(3)<2<=E_71(3)`, while `1<rho_p<2`. The p<=14 word scan and p<=200
start scan remain bounded author-side exploration and have no universal force. All four rejected
representations and all inherited failed mechanisms remain preserved; none may be revived without a new
exact hypothesis defeating its recorded witness.

## 3. Why the next role is the proof auditor

The survivor is a symbolic augmented representation with three candidate lemmas. Its exact theorem
advantage is a finite candidate-start reduction for each separately fixed period, not a finite global
reduction over arbitrary unbounded period. It contains no machine-ready universal obligation, no
certificate package, no independent checker/replay for `CERT-C-PD-CORE-R01-P200-START-SCAN`, no Lean
source, and no formal proof object.

Under `RUN_PROTOCOL.md`, the next role is therefore a fresh Proof Auditor, not the compiler, certificate
verifier, or readiness assessor. The next profile is `collatzauditor` using `collatz-proof-auditor`. The
discovery author and controller may not certify their own candidate. P3 remains inadmissible: this is an
internal arithmetic augmentation, not a frozen cross-field bridge with a deletion test.

## 4. Frozen narrow audit obligation

The auditor must independently assess the exact frozen statements without repairing them and without a
desired verdict.

1. `LEM-PD-CORE-R01-01-DISTINCT-STATE-ENVELOPE`. On the exact primitive minimum-normalized canonical-core
domain, with reconstructed distinct positive odd states `m_i`, minimum `m`,
`a_p=min{a in Z: 2^a>3^p}`, `rho_p=2^a_p/3^p`, and
`E_p(m)=product_(0<=r<p)(1+1/(3(m+2r)))`, audit the claimed sandwich

```text
rho_p <= 2^A/3^p
      = product_(i<p)(1+1/(3m_i))
      <= E_p(m).
```

Audit every quantifier, imported dependency, sorting inequality, equality, and inequality direction. The
optional sorted projection is necessary-only and has no existence decoder.

2. `LEM-PD-CORE-R01-02-PER-PERIOD-FINITE-MINIMUM-BOUND`. For each separately fixed arbitrary finite
`p>=2`, audit strict decrease and limit `E_p(m)->1` over odd `m`, `rho_p>1`, existence/computability of

```text
M_p=max{odd m>=3: E_p(m)>=rho_p}
```

when the set is nonempty, correct exclusion when it is empty, and the independent exact deduction
`m=3 mod 4` from `b_0=1` and minimum-state order. A pass may yield only a finite candidate set for each
fixed p; it must not quantify this into a finite set across all p.

3. `LEM-PD-CORE-R01-03-INITIAL-ONE-RUN-CONGRUENCE`. Audit that an initial run of exactly the first `ell`
valuation-one steps implies `m=-1 mod 2^(ell+1)` under the fixed odd-only recurrence, including base case,
induction/indexing, and scope. This is auxiliary pruning only.

4. Exact conditional edge. Audit only the AND implication

```text
LEM-R01-01
AND LEM-R01-02
AND OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION [open]
=> OBL-PD-R01-CANONICAL-CORE-EMPTY [open].
```

The auditor must check that the proposed uniform premise actually ranges over every arbitrary unbounded
period and every deterministic candidate minimum left by the lemmas. It must not prove, assume, or mark
that open premise complete.

The auditor must replay the frozen hostile cases and report the first exact failed predicate for every
nonpassing claim, all surviving subclaims, the strongest surviving formulation, and every translation
loss. It must not certify or promote the p<=14 or p<=200 computations in this symbolic audit.

## 5. Decisive open cut and fixed proof boundary

Even if all three statements and the conditional edge survive independent audit, the open route cut is:

```text
OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION [open]
AND audited per-period envelope lemmas
=> OBL-PD-R01-CANONICAL-CORE-EMPTY [open]

OBL-PD-R01-CANONICAL-CORE-EMPTY [open]
AND fixed audited BL-PD-R01-01..03
=> OBL-N8-R01-PERIODIC-DIVISIBILITY [open]

A2 forward compiler
AND OBL-N8-R01-PERIODIC-DIVISIBILITY [open]
AND OBL-N8-R01-APERIODIC-IMAGE [open]
=> N8-SUBCRITICAL-UNBOUNDED-IMAGE [open].
```

The fixed boundary is:

```text
p3_admissible=false
p3_started=false
integration_started=false
OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION=open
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

This decision authorizes exactly one independent symbolic-audit transition. It does not prove or refute
canonical-core emptiness, the periodic exclusion, N8, F1-X, F1, R, or the Collatz conjecture and does not
authorize root release.
