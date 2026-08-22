# P8 readiness assessment — fixed P7 N8 r01 narrow split audit pass

Root status: `OPEN`. Root release gate: `FAIL`. Governed outcome: `READINESS_OPEN_CUT_N8_R01_BRANCH_EXCLUSIONS`.

The earliest decisive cut on the active route is the conjunction `OBL-N8-R01-PERIODIC-DIVISIBILITY AND OBL-N8-R01-APERIODIC-IMAGE`. The fixed P7 pass makes A1, forward A2, typed A3, and the conditional AND edge portfolio-usable only at their audited local scopes. Neither branch exclusion, N8, nor any target-reaching theorem closes.

## 1. Frozen snapshot, source cutoff, and authority

- assessment time: `2026-08-06T23:41:59Z`
- task: `t_72991bed`
- run: `20260806T234159Z__P08__F1-X__n8-r01-narrow-split-audit-readiness__r01`
- source/literature cutoff: `2026-08-06T23:13:39Z`; frozen local portfolio only; no network or new literature search
- fixed P7 run: `09_audits/runs/20260806T224218Z__P07__F1-X__n8-r01-periodic-aperiodic-symbolic-claim-audit__r01`
- prior P8 baseline: `10_readiness/runs/20260806T205724Z__P08__F1-X__piis-r02-narrow-audit-readiness__r02`
- verifier status: `not_applicable_symbolic_packet_no_certificate`
- authority: portfolio readiness, AND/OR DAG, decisive-open-cut, and release-gate assessment only
- root-release authority: false

The launch snapshot, historical pre-controller snapshot, all 35 P7 source identities under two-snapshot typing, both fixed packages, manifests, sidecars, exact file sets, modes, and post-freeze replays passed identity checks. These checks establish provenance and containment only, not mathematics.

## 2. Frozen target theorem and map convention

```text
C(n)=n/2 if n is even; C(n)=3n+1 if n is odd.
R: forall n in Z_{>0}, exists k>=0 such that C^k(n)=1.
```

For odd `m>1`, the terminalized odd-only map is `S(m)=(3m+1)/2^{v2(3m+1)}`, stopped at the first state `1`. Exact raw/odd-only step simulation and terminal equivalence remain the separately open F0 obligation; local odd-only results do not silently close it.

## 3. Strongest currently supported result

The prior 39-node portfolio is retained exactly, including N7: no fixed positive odd start has an infinite nonterminal exact itinerary with bounded `E_j`. The new P7 audit adds exactly:

1. A1: exact every-prefix integer budget recoding, with no positive-image or N8 implication;
2. A2: forward compilation of every eventually-periodic N8 tail to an exact returning tuple; no reverse decoder, preperiod recovery, period bound, or finite reduction;
3. A3: exhaustive disjoint periodic/aperiodic tagging while retaining the original fixed start and every source predicate; the aperiodic branch remains infinite;
4. the conditional AND edge from A2 and both branch exclusions to N8.

The strongest result class remains `valid-local-result`. The auditor phrase `proof-candidate-no-gap-found-in-this-audit` is restricted to the four exact predicates and is not a program proof-candidate state.

## 4. Explicit AND/OR proof-obligation DAG

```text
R [OR]
├─ Route F [AND]
│  ├─ F0 exact terminalized-odd/raw-C equivalence                        OPEN
│  ├─ F1 universal first descent                                         OPEN
│  │  ├─ F1-X all lifts 16q+r, r in {7,11,15}                         OPEN
│  │  │  ├─ N1 checkpoint totality [AND]                                 OPEN
│  │  │  │  ├─ N7 bounded-E exclusion                                  PROVED LOCAL
│  │  │  │  ├─ N8 unbounded/subcritical exclusion                       OPEN
│  │  │  │  │  ├─ A1 exact budget recoding                             PROVED LOCAL
│  │  │  │  │  ├─ A3 periodic OR aperiodic split                        PROVED LOCAL
│  │  │  │  │  └─ [AND conditional edge]
│  │  │  │  │     ├─ A2 forward periodic-tail compiler                 PROVED LOCAL
│  │  │  │  │     ├─ OBL periodic divisibility/return exclusion        OPEN CUT
│  │  │  │  │     └─ OBL aperiodic positive-image exclusion            OPEN CUT
│  │  │  │  └─ N4 all-lifts scoped coverage                             OPEN
│  │  │  ├─ N2 checkpoint-to-odd descent                                CLAIMED/UNAUDITED
│  │  │  ├─ N3 odd-only-to-raw simulation                               CLAIMED/UNAUDITED
│  │  │  └─ N4 all-lifts scoped coverage                                OPEN
│  │  └─ F1-X-to-F1 coverage/reduction                                  OPEN
│  └─ F2 strong-induction bridge                                         CONDITIONAL/OPEN EVIDENCE
├─ Route E [AND]
│  ├─ E0 failure-mode exhaustion                                         CLAIMED/UNAUDITED
│  ├─ E1 no nontrivial positive cycle                                    OPEN
│  └─ E2 no unbounded nonperiodic positive orbit                         OPEN
└─ Route D                                                               NO CANDIDATE
```

No finite or machine artifact bypasses domain coverage, transition/encoding soundness, exact replay, terminal/well-foundedness, lifting, or final implication. There is no certificate in this symbolic packet.

## 5. Node ledger and dependency deletion

The machine-readable ledger contains 45 fixed-statement rows: all 39 prior rows are preserved exactly and six rows expose A1, A2, A3, both open branch obligations, and the conditional edge. Each new row records its exact domain, evidence identities, dependencies, exclusions, imported verdict, state, maturity, and target-path status.

Deletion results:

- delete A2: the periodic branch loses its source-to-tuple bridge;
- delete A3: exhaustive typed branch coverage is unavailable;
- delete the periodic obligation: a periodic witness remains possible;
- delete the aperiodic obligation: an aperiodic witness remains possible;
- delete N8: the unbounded/subcritical branch survives and N1 does not follow;
- delete N7: the bounded-excess branch survives and N1 does not follow;
- delete N4: all lifts are not covered;
- delete N2 or N3: no checkpoint-to-raw target implication remains;
- delete F1-X, F1, F0, or R: the active route cannot reach or release the root.

A1 is a useful exact recoding but is not by itself an input that closes the fixed conditional N8 edge.

## 6. Route classification and bottleneck frontiers

- Live route F: open. Earliest selected cut: the two branch obligations in conjunction. Wider frontier: N4, N2, N3, F1-X-to-F1 coverage, and F0.
- Live route E: open. E1 and E2 are both required; cycle exclusion alone is insufficient.
- Route D: no candidate.
- Refuted routes: pure congruence as terminal-prefix equality; stabilization alone as infinite-terminalized membership.
- Strategy-blocked route: finite state plus bounded correction plus globally bounded block length under the frozen architecture.

No credible effort or duration estimates are fixed, so no critical path is declared.

## 7. Decisive open cut

```text
OBL-N8-R01-PERIODIC-DIVISIBILITY [open]
AND
OBL-N8-R01-APERIODIC-IMAGE [open]
=> N8-SUBCRITICAL-UNBOUNDED-IMAGE [open]
```

The periodic obligation must exclude every A2-emitted exact returning tuple over arbitrary unbounded `p`; the scan through `p<=12` has no universal force. The aperiodic obligation must exclude the original fixed positive odd infinite witness; A3 supplies only a tag. The fixed portfolio supplies neither exclusion and no stricter closed sub-obligation replaces their conjunction.

## 8. Claim-scoped eleven-level maturity mapping

The ledger uses all eleven labels: observation-or-analogy; precise-conjecture; empirical-result; reproducible-finite-computation; valid-local-lemma; conditional-theorem; proof-candidate-open-obligations; proof-candidate-no-known-gap-in-initial-audit; machine-checked-statement-and-tcb-audited; independently-reproduced-review-ready; peer-reviewed-and-community-accepted.

R and both branch obligations are `precise-conjecture`; A1, A2, and A3 are `valid-local-lemma`; the audited edge is `conditional-theorem`; package and bounded regression nodes remain finite/reproducibility evidence only. Higher local labels do not transfer to R, and peer/community labels are not self-issued.

## 9. Separate assurance axes

- Theorem strength: valid local symbolic results; no universal target-reaching theorem.
- Logical audit: one fixed independent audit at the four exact N8 r01 predicates, in addition to the retained prior local baseline; both exclusions and the root chain remain open.
- Machine assurance: no certificate, solver proof, formalization, or kernel check; bounded arithmetic is falsification only.
- Reproducibility: fixed P7 and prior P8 packages replay exactly; no complete proof-candidate or diverse implementation replay exists.
- Publication maturity: frozen readiness package only; no root manuscript or proof candidate.
- Peer review: absent/unassessed.
- Community acceptance: unassessed; no evidence imported.

These axes are not averaged.

## 10. Proof-candidate and release gates

- Exact root and conventions: PASS.
- Explicit complete route/DAG: PASS as architecture only.
- No unresolved core issue: FAIL.
- Machine certificate replay: NOT APPLICABLE to this symbolic packet; no verifier pass inferred.
- Formalization and TCB audit: FAIL, absent.
- Independent mathematical audit: PASS LOCAL ONLY; FAIL for root chain.
- Independent clean replay: PASS PACKAGE IDENTITY ONLY; FAIL for a complete candidate.
- Frozen root manuscript/artifact bundle: FAIL, absent.
- Limitations disclosure: PASS.
- External peer review: UNKNOWN, no evidence.
- Specialist-community acceptance: UNKNOWN, no evidence.
- Root release: FAIL; `proof_candidate=none`, R open.

The external root-release gate has not been reached, so no hard-stop pause code applies.

## 11. Minimal next action and exact next-owner question

Return `READINESS_OPEN_CUT_N8_R01_BRANCH_EXCLUSIONS` to `collatzproof`. The controller should route one bounded obstruction-first discovery question to the discovery owner while preserving the sibling aperiodic obligation as open:

```text
Can every exact positive returning tuple emitted by A2 be excluded for arbitrary unbounded period p, while retaining positivity, odd integrality x>1, copied exact valuations/nonterminality, and 3^p*2^A<=10^p, without assuming a period bound or a reverse decoder?
```

This readiness role does not dispatch discovery directly.

## 12. Hostile scope checks, fixed boundary, and limits

`(4,2)`, `(4,2,2,...)`, all ones, `2^N-1`, `(1,1,3)^infinity`, `(3,1,1)`, terminal period `(2)`, and starts `7` versus `23` constrain terminality, fixed-start, complete-block, integrality, and lift scope only. None proves either branch obligation or N8.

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
F0=open
R=open
proof_candidate=none
root_release_gate=FAIL
```

No source artifact, global state, or registry was modified. No discovery, re-audit, compilation, verification, formalization, external review, or root release was performed.
