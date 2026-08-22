# P8 readiness assessment — periodic-divisibility r01 normalization audit pass

Root status: OPEN. Root release gate: FAIL.

Decisive open cut: `OBL-PD-R01-CANONICAL-CORE-EMPTY` at arbitrary finite unbounded period. The fixed P1-P4 audit supplies a valid local normalization/equivalence theorem, not canonical-core emptiness. The selected periodic exclusion, its aperiodic sibling, N8, F1-X, F1, F0, and R remain open.

Package outcome: `READINESS_OPEN_CUT_PD_R01_CANONICAL_CORE_EMPTY`.

## 1. Frozen target and assessment snapshot

Raw map:

```text
C(n)=n/2 if n is even; C(n)=3n+1 if n is odd.
R: forall n in Z_{>0}, exists k>=0 such that C^k(n)=1.
```

The terminalized odd-only map is `S(m)=(3m+1)/2^v2(3m+1)` for odd `m>1`, stopped at first state `1`. Exact step simulation and terminal equivalence to raw C remain the separate open node `F0-MAP-EQUIVALENCE`.

Assessment time: `2026-08-07T01:49:17Z`. Source and literature cutoff: fixed local controller snapshot `2026-08-07T01:23:50Z`; network and new literature search were forbidden. This is a read-only portfolio assessment except for this new P8 package and its one governed request.

Fixed inputs replayed before scaffold:

- prompt `00_governance/prompts/P8_F1X_N8_R01_PERIODIC_DIVISIBILITY_NORMALIZATION_AUDIT_READINESS_R01_LAUNCH_PROMPT_FA.md`, SHA-256 `aeeaf9e0d485eab3ed4402b695867ace45ed47a044124212c98b6371607c3224`;
- P7 audit `09_audits/runs/20260807T010426Z__P07__F1-X__n8-r01-periodic-divisibility-symbolic-claim-audit__r01`, manifest SHA-256 `58679e1e6b52750ddfd7d5b63021f1b8f6bf4814f584f8458e37b4fce25a318f`;
- prior P8 45-node baseline `10_readiness/runs/20260806T234159Z__P08__F1-X__n8-r01-narrow-split-audit-readiness__r01`, ledger SHA-256 `927f3c377452dfb28eb04250e5bc3008154f2e2a01808a8b2c570a4181566dcf`;
- target card `02_phase_0_baseline/runs/20260805T130911Z__P00__baseline__successor-input-identity-refresh__r03/03_output/P1_SUCCESSOR_TARGET_CARD-v1.md`, SHA-256 `6f2f99679b1fdc3be27f40e80ddba5aa83cde6a05154831908c6beb53c90fdb0`;
- current and historical two-snapshot identities, both raw registries, every P7 manifest entry and all 33 source identities.

Identity and package replay establish provenance only, never mathematical truth.

## 2. Strongest supported result

The fixed independent auditor found no gap in exactly P1-P4 and the conditional edge at their fixed scopes. P1 reconstructs exact nonterminal positive odd cycles from `d>0,d|B,B>d`; P2 derives the nonexclusionary block budget; P3 removes proper-power traversal and rotates to a unique minimum with exact finite lift data; P4 proves bidirectional existence equivalence between the selected periodic family and the primitive minimum-normalized arithmetic core for arbitrary finite unbounded period.

This is a `valid-local-result` / `valid-local-lemma`. The auditor phrase `proof-candidate-no-gap-found-in-this-audit` is restricted to those predicates and does not promote the program to a proof candidate. The prior fixed N7 bounded-excess exclusion remains the strongest target-adjacent local result. Neither local result closes a target-reaching universal edge.

## 3. AND/OR proof-obligation DAG

```text
R-RAW-COLLATZ
OR
├─ ROUTE-F (AND)
│  ├─ F0-MAP-EQUIVALENCE [open]
│  ├─ F1-FIRST-DESCENT [open]
│  │  └─ F1X-SCOPED-DESCENT AND F1X-TO-F1-COVERAGE
│  │     └─ N1 AND N2 AND N3 AND N4
│  │        └─ N7 AND N8 AND N4
│  │           └─ A2 AND periodic-exclusion AND aperiodic-exclusion
│  │              ├─ periodic-exclusion
│  │              │  └─ BL-PD-R01-01 AND BL-PD-R01-02 AND BL-PD-R01-03
│  │              │     AND OBL-PD-R01-CANONICAL-CORE-EMPTY [open]
│  │              └─ OBL-N8-R01-APERIODIC-IMAGE [open]
│  └─ F2-STRONG-INDUCTION [conditional/open audit evidence]
├─ ROUTE-E (AND): E0 AND E1 AND E2 [open]
└─ ROUTE-D [no candidate]
```

The new exact edge is:

```text
BL-PD-R01-01-ARITHMETIC-ROUNDTRIP
AND BL-PD-R01-02-BUDGET-REDUNDANCY
AND BL-PD-R01-03-PRIMITIVE-MINIMUM-NORMALIZATION
AND OBL-PD-R01-CANONICAL-CORE-EMPTY
=> OBL-N8-R01-PERIODIC-DIVISIBILITY.
```

It is one conditional edge, not a sixth node. `BL-PD-R01-04-CANONICAL-EQUIVALENCE` records the bidirectional existence equivalence and does not prove emptiness.

## 4. Node ledger update

All 45 prior rows are preserved exactly. Exactly five rows are appended:

| Node | State | Maturity | Strongest permitted implication |
|---|---|---|---|
| `BL-PD-R01-01-ARITHMETIC-ROUNDTRIP` | proved / AUDIT_PASS | valid-local-lemma | exact arbitrary-period arithmetic roundtrip only |
| `BL-PD-R01-02-BUDGET-REDUNDANCY` | proved / AUDIT_PASS | valid-local-lemma | derived nonexclusionary budget only |
| `BL-PD-R01-03-PRIMITIVE-MINIMUM-NORMALIZATION` | proved / AUDIT_PASS | valid-local-lemma | primitive/minimum normalization with finite q/i lifts, no period bound |
| `BL-PD-R01-04-CANONICAL-EQUIVALENCE` | proved / AUDIT_PASS | valid-local-lemma | selected-periodic existence equivalence only |
| `OBL-PD-R01-CANONICAL-CORE-EMPTY` | open | precise-conjecture | no universal exclusion established |

The complete 50-row exact ledger, domains, quantifiers, dependencies, evidence identities, translation losses, states, maturity labels, and target-path status are in `03_output/node_ledger.json`.

## 5. Routes and decisive open cuts

Live Route F, selected periodic normalization subpath: earliest strict open sub-obligation is `OBL-PD-R01-CANONICAL-CORE-EMPTY`. It is necessary before this fixed conditional edge can close `OBL-N8-R01-PERIODIC-DIVISIBILITY`. The sibling `OBL-N8-R01-APERIODIC-IMAGE` remains independently open, so closing the selected cut would not close N8.

Live Route E: the route-level decisive cut remains `E1-NO-NONTRIVIAL-CYCLE` AND `E2-NO-UNBOUNDED-NONPERIODIC`; cycle exclusion alone is insufficient.

Conditional routes: Route F still requires F0, F1, and F2; N8 still requires A2 and both branch exclusions under the typed A3 split; F1-X still requires N1, N2, N3, and N4.

Refuted routes remain retired: pure congruence without an earlier-terminal mask, and stabilization without all-stage nonterminality. The bounded finite-state plus bounded-correction plus globally bounded-block architecture remains strategy-blocked. Route D has no candidate.

Bottleneck frontier on the active F subroute: canonical-core emptiness; periodic and aperiodic branch exclusions; N4; N2; N3; F1X-to-F1 coverage; F0. Dependency-deletion consequences are recorded for P1-P4, the core, forward A2, both branch obligations, N7, N8, N4, N1, N2, N3, F1-X, F1, F0, F2, and R.

## 6. Maturity mapping

The eleven claim-scoped labels remain, in order: observation-or-analogy; precise-conjecture; empirical-result; reproducible-finite-computation; valid-local-lemma; conditional-theorem; proof-candidate-open-obligations; proof-candidate-no-known-gap-in-initial-audit; machine-checked-statement-and-tcb-audited; independently-reproduced-review-ready; peer-reviewed-and-community-accepted.

P1-P4 are `valid-local-lemma`; canonical-core emptiness and R are `precise-conjecture`; the new edge is a `conditional-theorem` at its exact scope. No root claim reaches a proof-candidate, machine-checked, independently reproduced review-ready, peer-reviewed, or community-accepted state. A local maturity label does not strengthen the root.

## 7. Separate assurance axes

- Theorem strength: valid local symbolic normalization/equivalence; no universal target-reaching theorem.
- Logical audit: one independent audit for P1-P4 and the exact conditional edge; the decisive premise and root chain remain open.
- Machine assurance: no certificate, solver proof, Lean artifact, kernel check, or TCB audit. Verifier status is `not_applicable_symbolic_packet_no_certificate` and supplies no mathematical strength.
- Reproducibility: fixed P7 and prior P8 packages replayed exactly; no complete proof-candidate or diverse implementation replay.
- Publication maturity: frozen readiness package only; no root manuscript or proof candidate.
- Peer review: absent/unassessed.
- Community acceptance: unassessed; no specialist evidence imported.

## 8. Proof-candidate and release gates

PASS: exact root statement/map; explicit DAG architecture; limitations disclosure.

FAIL: no unresolved core issue; statement/formalization/TCB audit; root manuscript/package; root release.

LOCAL-ONLY: independent mathematical audit and package replay. They cover fixed local claims or identity, not the root chain.

NOT APPLICABLE: machine-certificate replay for this symbolic packet; no verifier pass is inferred.

UNKNOWN due to no evidence: external peer review and specialist-community acceptance.

Therefore `proof_candidate=none`, `root_release_gate=FAIL`, and the external root-release gate has not been reached.

## 9. Minimal next action

Return this open cut to `collatzproof` for governed discovery rerouting. The one next-owner question is:

```text
Is the primitive minimum-normalized arithmetic core empty for every arbitrary finite unbounded period p>=2 under d=2^A-3^p>0, d|B, B>d, b_0=1, and every strict minimum-prefix inequality; or can one exact core witness be produced, without assuming a finite period bound or treating a bounded scan as universal evidence?
```

The discovery role must preserve arbitrary unbounded period and the hostile cases `(2)`, `(1,1,3)` and its transformed rotations, all-ones, `(2,2)`, `p=1`, `2^N-1`, minimum uniqueness only after primitivity, nonexclusionary budget direction, forward-only A2 loss, and explicit lifts such as starts 7 and 23.

## 10. Assessment limits and fixed boundary

No proof/search of the open cut, reaudit, repair, branch exclusion, N8 proof, discovery, integration, compilation, certificate verification, formalization, external review, or release was performed. No global state or registry was updated.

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

This package has no authority to declare the Collatz conjecture proved or to release the root theorem.
