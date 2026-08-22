# DECISION-0014 — P1 N8 r01 periodic/aperiodic survivor routing to independent symbolic audit

Date: `2026-08-06`

Status: `ACCEPTED_FOR_VERSIONED_NARROW_SYMBOLIC_AUDIT`

Authority: prospective autonomous transition under `DECISION-0003` and `AUTONOMY_CONTRACT.json`.

## 1. Exact predecessor and classification

The predecessor task is `t_6833cf92`, run
`20260806T212732Z__P01__F1-X__n8-subcritical-unbounded-image-triage__r01`.
Its exact controller observation, including the predecessor summary and downstream question verbatim, is
frozen at:

```text
00_governance/automation/history/P1_N8_R01_PERIODIC_APERIODIC_SURVIVOR_t_6833cf92.json
sha256=9423fce0c489b606fde63acf3eb401eae45ae599226464094d6f6fe726efcf21
```

The discovery package is bound by:

```text
manifest_sha256=1d5e316a4ad96338e811f696bf02a04ae35ef105411c11bc5251338ff8dee95e
manifest_sidecar_sha256=70c59b6a05106ec0b3e003cb5320e725ecef42d23926dba2777078432eb8e2be
postfreeze_replay=PASS
postfreeze_replay_sha256=28d0bd5b5c2f361624cd04e81b915355201665682df38682e6d7846012f7098e
qualified_validator=ACCEPT
survivor_count=1
survivor_id=R01-PERIODIC-APERIODIC-TAIL-SPLIT
```

This outcome is classified `GO` only to a fresh independent narrow symbolic audit. The classification
accepts package identity and the existence of a properly scoped author-side candidate; it does not
accept any candidate lemma as correct, close either branch exclusion, close N8, or promote any
root-reaching implication.

## 2. Preservation and canonical indexes

The r01 discovery run remains frozen in place. It is not edited, moved, duplicated, or reinterpreted.
Its canonical obstruction and rejected-route bytes are indexed only by new immutable pointers:

```text
90_obstructions/OBS-P1-F1X-N8-R01.pointer.json
sha256=d6d67e55b4162e7aadf5907dafa0088d240f92e2ed8dd464c5460ce70477df56

91_rejected_routes/REJECT-P1-F1X-N8-R01.pointer.json
sha256=5bffe435be9b2c1847a5197d2c70b252656d22875b1b847021bc4a6a8fee62f9
```

The eight hostile falsifiers and six rejected-route records remain live constraints. The survivor does
not revive varying-start compactness, ambient positive-image assumptions, pure-congruence terminal
semantics, unbounded-excess rate promotion, block-average promotion, representative-lift collapse,
or a carry-nonquiescence statement equivalent to N8.

## 3. Why the next role is the proof auditor

The frozen survivor is symbolic. It contains no finite reduction over the unbounded period, no
certificate-producing computation, no machine-ready universal obligation, no solver artifact, and no
Lean source. `RUN_PROTOCOL.md` therefore routes it to a fresh Proof Auditor, not to the compiler or
certificate verifier.

The next role is profile `collatzauditor` using `collatz-proof-auditor`. The discovery author and
controller may not certify their own candidate. Readiness is also inadmissible because no fixed
independent audit report exists. P3 is not started: the survivor is an internal case split, not a frozen
cross-field interaction object with an admission and deletion test.

## 4. Frozen narrow symbolic-audit obligation

The auditor must independently assess the exact author-side statements without repairing them and
without receiving a desired verdict:

1. `BL-N8-R01-01`: for every `j>=1`, the all-prefix inequality is exactly equivalent to
   `E_j<=U_j` for the integer budget
   `U_j=max{e>=0: 3^j*2^(j+e)<=10^j}`, with the claimed floor formula and one-step increments;
2. `BL-N8-R01-02`: an eventually periodic exact valuation tail of one fixed positive N8 witness
   compiles forward to an exact finite tuple `(J,p,w,A,B,d,x)` with
   `d=2^A-3^p>0`, `x=B/d` an odd integer greater than `1`, exact period valuations and
   nonterminal states, and necessary block inequality `3^p*2^A<=10^p`;
3. `BL-N8-R01-03`: the exhaustive eventual-periodic/non-eventually-periodic split, together with
   `BL-N8-R01-02`, `OBL-N8-R01-PERIODIC-DIVISIBILITY`, and
   `OBL-N8-R01-APERIODIC-IMAGE`, implies N8 by contradiction while retaining the original fixed
   start, all-stage nonterminality, the every-`j` inequality, and every scoped lift.

The audit must check the affine block formula, all domains and quantifiers, the rational/`Q_2`
identity step, positivity of the denominator, whether repeated valuations truly force the asserted
tail-state identity, the block-rate consequence only in the necessary direction, and the exact AND/OR
DAG semantics. It must replay the all-ones, `(4,2)`, `(4,2,2,...)`, `(1,1,3)^infinity`,
`(3,1,1)^infinity`, `2^N-1`, and `7` versus `23` hostile cases.

The auditor must not attempt to prove either branch obligation. Both remain explicitly open. It must
report the first exact failed predicate for each nonpassing claim and the strongest surviving narrow
formulation.

Allowed package outcomes are a fixed narrow audit pass, a fixed partial pass with exact failures, a
fixed audit failure with an exact failed predicate/counterexample, or a technical abort. Every
non-hard-stop outcome returns to the controller through one immutable transition request.

## 5. Decisive open cut and fixed proof boundary

Even if all three candidate statements survive independent audit, the decisive target-reaching cut
remains open and is merely refined internally to:

```text
OBL-N8-R01-PERIODIC-DIVISIBILITY
AND
OBL-N8-R01-APERIODIC-IMAGE
=> N8-SUBCRITICAL-UNBOUNDED-IMAGE
```

No branch exclusion is established by this decision. The following remain fixed:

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

This decision authorizes exactly one independent symbolic-audit transition. It does not prove N8,
F1-X, F1, R, or the Collatz conjecture and does not authorize root release.
