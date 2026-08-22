# P8 r02 readiness assessment — fixed P7 PIIS r02 narrow audit

Root status: `OPEN`. Root release gate: `FAIL`. Governed outcome: `READINESS_OPEN_CUT_PIIS_R02_N8`.

The decisive open cut on the active PIIS route is `N8-SUBCRITICAL-UNBOUNDED-IMAGE` / `OBL-PIIS-R01-SUBCRITICAL-UNBOUNDED-IMAGE`. The fixed P7 audit establishes six valid local symbolic results only; it does not establish checkpoint totality, F1-X, F1, R, or a proof candidate.

## 1. Frozen snapshot and authority

- assessment time: `2026-08-06T20:57:24Z`
- source/literature cutoff: `2026-08-06T20:30:36Z`; frozen local portfolio only
- task: `t_31af29fd`
- fixed audit run: `20260806T192619Z__P07__F1-X__piis-r02-terminal-scope-symbolic-claim-audit__r01`
- fixed P7 manifest: `037d7a5e8a55b31f99c8bba2d8f92a588383a34f6a90b6391bde0d4d947fc8ac`
- fixed P7 post-freeze replay: `PASS`, SHA-256 `9329bbc616525fecf644478ac02e4a6a4a13ce42f1cff3e08c6f797e747854a4`
- verifier status: `not_applicable_symbolic_packet_no_certificate`
- authority: portfolio readiness, proof-obligation DAG, open cut, and release gating only
- root-release authority: false

The repaired two-snapshot replay passed. It separately checked the historical P7 snapshot and current r02 controller snapshot, and replayed the preserved r01 technical-abort package without promoting its advisory mapping.

## 2. Target lock

```text
C(n)=n/2 if n is even; C(n)=3n+1 if n is odd.
R: forall n in Z_{>0}, exists k>=0 such that C^k(n)=1.
```

The terminalized odd-only map is `S(m)=(3m+1)/2^{v2(3m+1)}` for odd `m>1`, stopped at the first state `1`. The exact raw/odd-only equivalence and step simulation remain a separately exposed F0 evidence obligation in this snapshot; they are not silently assumed from the local P7 packet.

## 3. Strongest supported result

At the frozen positive-word, compatible-chain, fixed-positive-odd scopes, the independent P7 audit gives `AUDIT_PASS` to:

1. R02-C1, totalized exact-cylinder equivalence;
2. R02-C2, terminal-aware finite-cylinder equivalence with mask exactly `0<=k<j` and endpoint `j` allowed to be `1`;
3. R02-C3, compatible/cofinal diagonal stabilization in `Z_2` only;
4. R02-C4, infinite terminalized-image equivalence with all-stage nonterminality independent;
5. minimal fixed-start `N6=>N7`, independent of N5; and
6. N5A/N5B abstract-chain translation with compatibility, cofinality, fixed positive odd `n`, C1, and the all-stage mask explicit.

The strongest target-adjacent consequence is N7: no fixed positive odd start has an infinite nonterminal exact itinerary with bounded `E_j`. Maturity: `valid-local-lemma`. The auditor's calibrated no-gap phrase applies only to these six fixed predicates and is not a program proof-candidate label.

## 4. Explicit AND/OR DAG

```text
R  [OR]
├─ Route F  [AND]
│  ├─ F0 exact terminalized-odd/raw-C equivalence                         OPEN
│  ├─ F1 universal first descent                                          OPEN
│  │  ├─ F1-X descent for every lift 16q+r, r in {7,11,15}              OPEN
│  │  │  ├─ N1 checkpoint totality [AND]                                  OPEN
│  │  │  │  ├─ N7 bounded-E bad-image exclusion                          PROVED LOCAL
│  │  │  │  ├─ N8 unbounded-but-subcritical image exclusion              OPEN DECISIVE CUT
│  │  │  │  └─ N4 all-lifts scoped coverage                              OPEN
│  │  │  ├─ N2 checkpoint-to-odd-descent implication                     CLAIMED/UNAUDITED
│  │  │  ├─ N3 odd-only-to-raw exact simulation                          CLAIMED/UNAUDITED
│  │  │  └─ N4 all-lifts scoped coverage                                 OPEN
│  │  └─ F1-X-to-universal-F1 coverage/reduction                          OPEN
│  └─ F2 strong-induction termination bridge                              CONDITIONAL/OPEN EVIDENCE
├─ Route E  [AND]
│  ├─ E0 bounded-or-eventually-periodic / otherwise unbounded split       CLAIMED/UNAUDITED
│  ├─ E1 no nontrivial positive cycle                                     OPEN
│  └─ E2 no unbounded nonperiodic positive orbit                          OPEN
└─ Route D direct/new                                                      NO CANDIDATE

Independent local translation branch:
C1 + C3 + all-stage mask <=> C4 / N5A-N5B translation
N6 => N7, and deleting N5 leaves this fixed-start edge unchanged.
```

A finite or machine artifact cannot bypass domain coverage, transition/encoding soundness, inequality soundness, exact replay, terminal/well-foundedness, lifting, and final implication. Here no certificate artifact exists, so certificate replay is not applicable; N4, N8, N2/N3, and the target implications remain exposed.

The machine-readable node ledger contains 39 fixed-statement rows with statements, domains, dependencies, edge semantics, identities, imported verdicts, states, maturity labels, blockers, exclusions, and target-path status.

## 5. Dependency deletion and hostile scope tests

- Delete N5A/N5B from N6=>N7: the fixed-start implication remains valid and minimal.
- Delete N8 from N7 AND N8 AND N4 => N1: the unbounded-but-subcritical branch survives, so N1 does not follow.
- Delete N4: all lifts are not covered, so N1/F1-X do not follow.
- Delete N2 or N3: no audited checkpoint-to-raw-target implication remains.

Hostile cases are scope tests only: `(4,2)`, `(4,2,2,...)`, all ones, `2^N-1`, `(1,1,3)^infinity`, terminal endpoint `1`, and every residue lift. In particular `(1,1,3)^infinity` prevents promoting abstract unbounded `E` to a checkpoint rate, but it does not itself settle N8 because fixed-positive realizability is not supplied.

## 6. Route classification and bottleneck frontiers

- Live route F: open. The selected decisive cut is N8. The wider bottleneck frontier also contains N4, N2, N3, the F1-X-to-F1 reduction, and F0.
- Live route E: open. Its decisive obligations are E1 and E2; cycle exclusion alone cannot close the route.
- Route D: no candidate.
- Refuted routes: pure congruence as terminal-prefix equality; stabilization alone as infinite-terminalized membership.
- Strategy-blocked route: finite-state plus bounded correction plus globally bounded block length under the frozen architecture limits.

No effort or duration estimates are fixed, so this report does not label a critical path.

## 7. Decisive open cut

```text
N8 / OBL-PIIS-R01-SUBCRITICAL-UNBOUNDED-IMAGE:
No scoped fixed positive odd integer has an infinite nonterminal exact itinerary
with E_j unbounded and 3^j*2^(j+E_j)<=10^j for every j.
```

N8 is the earliest unresolved mathematical exclusion after the audited N7 branch split on the active PIIS route. It is not a small evidence cleanup: it requires a new universal bridge at fixed-positive realizability and all scoped lifts. N4 and the target bridges remain separate downstream obligations. This readiness role neither proves, assumes, refutes, nor searches for N8.

## 8. Eleven maturity labels, claim-scoped

The ledger uses the full readiness vocabulary: observation-or-analogy; precise-conjecture; empirical-result; reproducible-finite-computation; valid-local-lemma; conditional-theorem; proof-candidate-open-obligations; proof-candidate-no-known-gap-in-initial-audit; machine-checked-statement-and-tcb-audited; independently-reproduced-review-ready; peer-reviewed-and-community-accepted.

The root is a `precise-conjecture`. The six audited narrow claims are `valid-local-lemma`. Finite replay is `reproducible-finite-computation`. Higher labels are not transferred from a local claim to R, and peer/community labels are not self-issued.

## 9. Separate assurance axes

- Theorem strength: valid local symbolic results; no universal target theorem.
- Logical audit: one independent audit at six local scopes; N8 and the root chain remain open/unaudited.
- Machine assurance: no certificate, solver proof, formalization, or kernel check; bounded exact regressions only.
- Reproducibility: fixed P7 identity and bounded computations replayed; no complete proof package exists.
- Publication maturity: frozen readiness package only; no root manuscript or proof candidate.
- Peer review: absent/unassessed.
- Community acceptance: unassessed; no imported evidence.

These axes are not averaged.

## 10. Proof-candidate and release gates

- Exact root and conventions: PASS.
- Explicit route/DAG: PASS as architecture, not logical closure.
- No unresolved core issue: FAIL.
- Machine certificate replay: NOT APPLICABLE to this symbolic packet; no verifier pass inferred.
- Formalization and TCB audit: FAIL, absent.
- Independent mathematical audit: PASS LOCAL ONLY; FAIL for root chain.
- Independent clean replay: PASS LOCAL IDENTITY ONLY; FAIL for a complete candidate.
- Frozen proof manuscript/artifact bundle: FAIL, absent.
- Limitations disclosure: PASS.
- External peer review: UNKNOWN, no evidence.
- Specialist-community acceptance: UNKNOWN, no evidence.
- Root release: FAIL; `proof_candidate=none`, R open.

The external root-release gate has not been reached, so no hard-stop pause contract applies.

## 11. Minimal next actions

1. Controller classifies `READINESS_OPEN_CUT_PIIS_R02_N8` and routes the exact N8 statement to fresh obstruction-first discovery.
2. Any N8 candidate must retain one fixed positive odd start, all-stage nonterminality, exact rate inequality, and every lift `16q+r`; then it must return through compilation/verifier if machine-bearing, or independent audit if symbolic.
3. N4 coverage and N2/N3 implication audits remain separate later obligations and cannot be absorbed into N8.

## 12. Fixed boundary and limits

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

No discovery, re-audit, compilation, certificate verification, formalization, external review, state update, registry update, or root release was performed. Package validation establishes identity and containment only.
