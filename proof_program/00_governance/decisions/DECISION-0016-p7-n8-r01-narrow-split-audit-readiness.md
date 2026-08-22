# DECISION-0016 — P7 N8 r01 narrow periodic/aperiodic split audit pass routing to P8 readiness

Date: `2026-08-06`

Status: `ACCEPTED_FOR_VERSIONED_NARROW_READINESS_ASSESSMENT`

Authority: prospective autonomous transition under `DECISION-0003` and `AUTONOMY_CONTRACT.json`.

## 1. Exact predecessor and classification

The predecessor task is `t_5e456cc6`, run
`20260806T224218Z__P07__F1-X__n8-r01-periodic-aperiodic-symbolic-claim-audit__r01`.
Its exact controller observation is frozen at:

```text
00_governance/automation/history/P7_N8_R01_AUDIT_PASS_t_5e456cc6.json
sha256=951a5ce513776156af0a392df8b473d87a07b098d9c23f50c5365abccddd1183
```

The predecessor summary and exact downstream action are imported there verbatim. The incoming immutable
request has SHA-256
`f26e43d4183b1e7b82ad9cfa0ce3bb6d7a43ce2b6c79d7e1d05e82671c637838` and validates against the
transition-request schema and autonomy contract.

The audit manifest has SHA-256
`f657b923eefc78b48ba6150a3b1cd2601ee9bc3c505d935a24af5e930c43e020`; its sidecar has SHA-256
`e5f6d758d8eeb4b597d159da97bf6c6512e464dba2bf0c71f59877a9d941251f`; and the post-freeze replay is
`PASS` with SHA-256
`4a409e3d86b535aaac1a22703fdffa1337c0a766a43ece2a206116f37d98aee6`.

A fresh controller replay checked all 9 manifest entries, all 35 frozen source identities, the 12-file
66,356-byte frozen package, file and directory modes, absence of links, the exact fixed boundary, both
live JSONL registries from raw bytes, and the incoming request. This replay establishes identity,
containment, and route admissibility only; it is not a second mathematical audit.

The fixed package outcome `AUDIT_PASS_NARROW_N8_R01_SPLIT` is classified `AUDIT_PASS` only at the four
reported local scopes. It is not a certificate, formal proof, branch exclusion, N8 closure,
target-reaching implication, readiness result, or root-release event.

## 2. Exact surviving local results

The fresh independent P7 auditor reported `AUDIT_PASS` for exactly:

1. `A1/BL-N8-R01-01`: for every `j>=1` at the exact positive-valuation prefix domain, the source
   inequality is equivalent to `E_j<=U_j`, where
   `U_j=max{e>=0:3^j*2^(j+e)<=10^j}=floor(j log_2(5/3))`, with one-step increments in `{0,1}`;
2. `A2/BL-N8-R01-02`: every eventually-periodic exact valuation tail of one hypothetical fixed-start
   N8 witness compiles forward to the stated returning tuple `(J,p,w,A,B,d,x)`, with positive
   denominator, odd integer `x>1`, copied exact valuations/nonterminality, and the necessary block
   inequality `3^p*2^A<=10^p`;
3. `A3/BL-N8-R01-03-SPLIT`: every hypothetical N8 witness lies in exactly one eventually-periodic or
   non-eventually-periodic branch while retaining the original fixed start and all source predicates;
4. `EDGE/BL-N8-R01-03-AND-TO-N8`: `BL-N8-R01-02` together with both separately open branch
   exclusions conditionally implies N8 by the audited exhaustive split.

The A2 result is a forward necessary compiler and unbounded finite witness schema only. The tuple
projection loses the original preperiod and supplies neither a reverse decoder nor a period bound. The
A3 result is a typed case split; its aperiodic branch remains an infinite counterexample schema. The
conditional edge proves neither assumption.

The calibrated auditor phrase `proof-candidate-no-gap-found-in-this-audit` is retained only as an
auditor calibration for these four predicates. The strongest result class is `valid-local-result`; it
must not be relabeled as a program proof candidate.

The exact symbolic derivations are the mathematical evidence at this narrow level. The bounded scans,
package identities, and manifest replay remain non-TCB regression and identity evidence. No
certificate, solver proof, Lean artifact, exhaustive finite reduction, second independent audit, or
formalization is present.

## 3. Why the next role is readiness

The autonomous loop routes an `AUDIT_PASS` to a fresh Proof Readiness Assessor. The next profile is
`collatzreadiness` with skills `collatz-proof-readiness-assessor` and
`collatz-autonomous-proof-loop`.

This path began as a symbolic candidate and went directly to P7, so no P5 machine artifact or P6
certificate-verifier report exists or is required for these symbolic predicates. Readiness must record
that fact as `not_applicable_symbolic_packet_no_certificate`; it must not fabricate a verifier pass or
interpret verifier non-applicability as additional mathematical evidence.

The readiness role receives only fixed input identities and performs one portfolio/DAG/readiness
assessment. It does not prove either branch exclusion, discover an N8 proof, revise the audited
statements, compile an obligation, verify a certificate, repeat P7, integrate fields, or release the
root theorem.

## 4. Frozen P8 readiness obligation

The readiness assessor must:

1. replay every P7 identity, manifest entry, sidecar, and post-freeze boundary before use;
2. preserve the four `AUDIT_PASS` statuses only at their exact domains, quantifiers, direction, map,
   terminal convention, and translation losses;
3. update a local readiness copy of the obligation/DAG ledger so that only these four narrow local
   results are marked available;
4. preserve both `OBL-N8-R01-PERIODIC-DIVISIBILITY` and `OBL-N8-R01-APERIODIC-IMAGE` as open;
5. perform dependency deletion and target-path tracing from the conditional edge through N8,
   `N1-CHECKPOINT-TOTALITY`, N4, F1-X, F1, F0, and R;
6. identify the earliest decisive open cut without using a completion percentage;
7. distinguish local audited evidence from certificate verification, formalization, external review,
   and root release;
8. state an evidence-based root gate verdict and an exact next-owner question;
9. freeze one canonical P8 package under `10_readiness/runs/`; and
10. return exactly one immutable governed request to the controller for every non-hard-stop outcome.

No readiness worker may change the frozen P1 or P7 bytes or global state/registries. The controller will
classify the fixed readiness output in a later transition.

## 5. Decisive open cut and fixed proof boundary

The P7 pass refines but does not close the decisive N8 cut:

```text
OBL-N8-R01-PERIODIC-DIVISIBILITY
AND
OBL-N8-R01-APERIODIC-IMAGE
=> N8-SUBCRITICAL-UNBOUNDED-IMAGE
```

The periodic obligation must exclude every exact tuple emitted by A2 over unbounded `p`; the aperiodic
obligation must exclude the original fixed scoped infinite nonterminal witness. Neither exclusion has
been proved. No finite reduction or period bound is available.

Readiness must preserve:

```text
p3_admissible=false
p3_started=false
integration_started=false
OBL-N8-R01-PERIODIC-DIVISIBILITY=open
OBL-N8-R01-APERIODIC-IMAGE=open
N8=open
N1-CHECKPOINT-TOTALITY=open
N4-SCOPED-DOMAIN-COVERAGE=open
F1-X=open
F1=open
R=open
proof_candidate=none
root_release_gate=FAIL
```

Mandatory hostile-boundary witnesses remain all-ones, `(4,2)`, `(4,2,2,...)`,
`(1,1,3)^infinity`, `(3,1,1)`, `2^N-1`, terminal period `(2)`, and the `7` versus `23` lift check.
They constrain scope but do not settle either branch obligation or N8.

This decision authorizes exactly one P8 readiness transition. It neither proves the Collatz conjecture
nor authorizes external root release.
