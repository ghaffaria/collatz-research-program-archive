# DECISION-0009 — P7 PIIS r01 partial audit reroute to terminal-scope author revision

Date: `2026-08-06`

Status: `ACCEPTED_FOR_VERSIONED_P1_AUTHOR_REVISION`

Authority: prospective autonomous transition under `DECISION-0003` and `AUTONOMY_CONTRACT.json`.

## 1. Exact predecessor and classification

The predecessor task is `t_5e67381a`, run
`20260806T175919Z__P07__F1-X__piis-r01-symbolic-claim-audit__r01`.
Its task summary, package outcome, claim statuses, exact downstream question, and fixed boundary are
preserved at
`00_governance/automation/history/P7_PIIS_R01_AUDIT_PARTIAL_t_5e67381a.json`
with SHA-256
`37d913ff1e6ed3a88ae04af7a5a66036e1aab286190677cfb30156a9d6510dd1`.

The audit manifest has SHA-256
`613a4c245fda8a6b4dd0d778e5556704e88da81f481d704b193817ab68d73420`;
its sidecar has SHA-256
`f245ab9e718756c3c3ba97c1c5e81850d875ae659d3d8fecba0bec1035720516`;
the post-freeze replay is `PASS`; and the calibrated proof-auditor verdict is `incomplete`.

This result is classified `AUDIT_FAIL` for the frozen C1 and C2 formulations and their inflated
DAG annotation, while preserving the exact narrow `AUDIT_PASS` verdicts for C3 and C4. The
classification does not refute the corrected terminal-aware formulations and does not weaken,
close, or decide N8, checkpoint totality, F1-X, F1, or R.

## 2. Exact failed predicates and preserved survivors

The earliest exact failures are:

1. `CONGRUENCE_CLASS_EQUALS_TERMINALIZED_EXACT_PREFIX_SET`: for word `(4,2)`, the final
   congruence is `n == 5 (mod 128)`. Start `133` realizes valuations `(4,2)`, while congruent start
   `5` reaches terminal state `1` after the first step and has no terminalized length-two prefix.
2. `STABILIZATION_IMPLIES_INFINITE_TERMINALIZED_EXACT_ITINERARY`: the compatible chain
   `(4,2,2,...)` has least residues `r_j=5`, but fixed start `5` terminates at `m_1=1`.
3. `DEPENDENCY_AND_DOMAIN_ANNOTATION_IS_NOT_MINIMAL_OR_EXACT`: deleting N5 leaves the direct
   fixed-start implication `N6 => N7` intact, and the audited domain is positive odd starts.

The canonical counterexample and finding bytes remain in the frozen audit run. They are indexed,
without duplication or movement, by:

```text
90_obstructions/OBS-P7-F1X-PIIS-R01-AUDIT.pointer.json
  sha256=b77f2918a7547a541df32bdc8e084d3cd079d7c686b1fa363ec59f020b50b787
91_rejected_routes/REJECT-P7-F1X-PIIS-R01-AUDIT.pointer.json
  sha256=7b8d2e02a61b0be0c035e837d35a9180612dd35f8f042be0039713d673d15f22
```

The strongest surviving narrow result is exactly the auditor's fixed result: affine identities,
terminal-aware exact cylinders, pure `Z_2` stabilization, C3 terminality-or-unbounded-excess, C4
checkpoint-rate identity, and direct `N6 => N7` on fixed positive odd starts. No target-reaching
edge closes.

## 3. Why the next role is discovery/author revision

The auditor supplied exact mathematical counterexamples and requested a new author revision. No
machine-ready obligation, certificate, solver artifact, Lean source, or fixed full audit pass exists.
Therefore compiler, certificate verifier, readiness assessor, P3 integration, and external review
are inadmissible. The repair is mathematical and semantic, not a technical gate repair.

The next role is the fresh discovery profile `collatzmind`, using
`the-mind-of-a-mathematician` under the autonomous controller skill. It must create a new r02
package. It must not edit P1 r01 or P7 r01 in place and must not self-audit the correction.

## 4. Frozen author-revision obligation

The r02 author must perform only the terminal-scope repair and DAG correction:

1. restate C1 on the terminalized odd-only map as the exact congruence cylinder with every earlier
   terminal shadow `m_k=1` for `0<=k<j` excluded; an explicitly totalized algebraic lemma may be
   recorded separately but may not substitute for terminalized target semantics;
2. restate C2 by separating pure `Z_2` diagonal positive-integer membership from infinite
   terminalized-itinerary membership, with an explicit all-stage nonterminal condition for the
   latter;
3. replay the `(4,2)` / `n=5,133`, `(4,2,2,...)`, all-ones, `2^N-1`, and `(1,1,3)^infinity`
   hostile cases against the revised formulations;
4. record the minimal edge `N6 => N7` on positive odd starts, and use corrected N5 only for an
   abstract-chain-to-fixed-start translation;
5. import C3 and C4 with their exact P7 audit status and hashes, without asking the discovery
   author to certify them or strengthening their domains;
6. freeze exact assumptions, quantifiers, terminal semantics, translation losses, falsifiers,
   proof-obligation DAG, and a downstream question for a fresh independent audit.

The author transition may produce a corrected candidate package or a new exact mathematical
obstruction. It must not attack or claim N8 in this transition. It must not infer checkpoint
totality, F1-X, F1, R, or the Collatz conjecture.

## 5. Decisive open cut and fixed proof boundary

The decisive open cut remains unchanged:

```text
OBL-PIIS-R01-SUBCRITICAL-UNBOUNDED-IMAGE / N8:
exclude a scoped positive-integer infinite nonterminal exact itinerary for which
E_j is unbounded while 3^j * 2^(j+E_j) <= 10^j for every j.
```

The following remain fixed:

```text
p3_admissible=false
p3_started=false
integration_started=false
N8=open
N1-CHECKPOINT-TOTALITY=open
F1-X=open
F1=open
R=open
proof_candidate=none
root_release_gate=FAIL
```

This decision authorizes one fresh r02 discovery/author revision only. It does not authorize
readiness, root release, or any claim that the Collatz conjecture is proved.
