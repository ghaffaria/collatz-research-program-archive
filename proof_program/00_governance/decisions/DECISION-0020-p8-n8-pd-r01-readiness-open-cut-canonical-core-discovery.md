# DECISION-0020 — P8 N8 periodic-divisibility r01 readiness open cut routing to fresh canonical-core discovery

Date: `2026-08-07`

Status: `ACCEPTED_READINESS_OPEN_CUT_REROUTE_TO_FRESH_P1_CANONICAL_CORE_DISCOVERY`

Authority: prospective autonomous transition under `DECISION-0003` and `AUTONOMY_CONTRACT.json`.

## 1. Exact predecessor and classification

The predecessor task is `t_5508f41b`, run
`20260807T014917Z__P08__F1-X__n8-r01-periodic-divisibility-normalization-audit-readiness__r01`.
Its exact controller observation is frozen at:

```text
00_governance/automation/history/P8_N8_PD_R01_READINESS_OPEN_CUT_t_5508f41b.json
sha256=d80d1ad49377a3445d178d0d3bb32752efe1bb88a829c04b1e478ab1a862b6fe
```

The predecessor summary and exact next-owner question are imported there verbatim. The incoming immutable
request has SHA-256
`26b0a926be2242f281de20a7dab5ae0107a08babbb594a0a7422f8a2e3439228` and passes the exact transition
schema and autonomy-contract role, prompt, path-containment, and budget checks.

The P8 manifest has SHA-256
`9686397cb384be97ebec2b65a9c17dcdda32ace54b29900403f59e437a90e200`; its sidecar has SHA-256
`2a2723b71e44ba971d96dfc00b8a293eeb79e4e8d9a6cbffd37eabe9d19679c1`; and its fresh post-freeze replay
is `PASS` at SHA-256 `dda8dd1ffae81764afc642331155b6590d895cab7272faaaab051d9e31bb209a`.
The first self-presence/count sequencing failure remains preserved at its declared non-evidence scratch
path and is not treated as the final replay.

A fresh controller replay checked all ten manifest entries, the exact 13-file frozen package, file and
directory modes, absence of links, all 33 fixed P7 source identities, both raw JSONL registries, exact
preservation of the prior 45 nodes and prior edges, the 50-node final ledger, the fixed proof boundary,
and the incoming request. This establishes identity, containment, and route admissibility only; it is
not a second mathematical audit and does not prove the open cut.

The fixed outcome `READINESS_OPEN_CUT_PD_R01_CANONICAL_CORE_EMPTY` is classified
`READINESS_OPEN_CUT`. It is not a technical failure, a refutation, a certificate, a proof candidate, a
root closure, or a hard stop.

## 2. Strongest surviving result and non-promotion

The fixed portfolio preserves exactly these narrow `AUDIT_PASS` results:

1. `P1/BL-PD-R01-01-ARITHMETIC-ROUNDTRIP`: `d>0`, `d|B`, and `B>d` reconstruct the exact selected
   positive odd nonterminal returning cycle at arbitrary finite unbounded period;
2. `P2/BL-PD-R01-02-BUDGET-REDUNDANCY`: the block budget is derived after exact positive return and is
   nonexclusionary;
3. `P3/BL-PD-R01-03-PRIMITIVE-MINIMUM-NORMALIZATION`: proper powers descend and primitive cycles rotate
   to a unique minimum with exact finite lift data, no period bound;
4. `P4/BL-PD-R01-04-CANONICAL-EQUIVALENCE`: selected periodic counterexamples exist if and only if the
   primitive minimum-normalized arithmetic core is nonempty; and
5. `EDGE/PD-R01-CANONICAL-EMPTY-TO-PERIODIC-EXCLUSION`: the three required normalization lemmas and a
   separately established core-emptiness premise conditionally imply the selected periodic exclusion.

P4 is an existence equivalence, not an emptiness theorem. The edge has AND semantics and proves none of
its open premises. The strongest result class is `valid-local-result`. The package contains no machine
certificate, verifier pass, Lean artifact, formalization, second independent mathematical audit, or
external review. This decision does not upgrade any local item to a target-reaching theorem or program
proof candidate.

## 3. Exact decisive open cut

For a positive ordered word `w=(b_0,...,b_(p-1))`, define

```text
p>=2, every b_i>=1,
A_0=0,
A_i=sum_(h<i)b_h,
A=A_p,
B_0=0,
B_(i+1)=3B_i+2^A_i,
B=B_p,
d=2^A-3^p.
```

The exact active open node is:

```text
OBL-PD-R01-CANONICAL-CORE-EMPTY:
There is no primitive positive ordered word of arbitrary finite unbounded period p>=2 satisfying
  d>0;
  d divides B;
  B>d;
  b_0=1; and
  3^j B+B_j d > 2^A_j B for every 1<=j<p.
```

The strict inequalities say that the reconstructed initial state `B/d` is strictly smaller than every
later represented state. Primitivity is a proved normalization predicate, not an assumption about every
source word. The quantifier over `p` is unbounded. A finite scan, a large verified lower bound on period,
or absence of a bounded witness has no universal force.

The selected target path remains:

```text
OBL-PD-R01-CANONICAL-CORE-EMPTY [open]
AND audited BL-PD-R01-01, BL-PD-R01-02, BL-PD-R01-03
=> OBL-N8-R01-PERIODIC-DIVISIBILITY [open]

A2/BL-N8-R01-02 [forward only]
AND OBL-N8-R01-PERIODIC-DIVISIBILITY [open]
AND OBL-N8-R01-APERIODIC-IMAGE [open]
=> N8-SUBCRITICAL-UNBOUNDED-IMAGE [open].
```

Closing the selected cut would not close the aperiodic sibling, N8, N4, N2, N3, checkpoint totality,
F1-X, F1, F0, or R. Producing an exact canonical-core witness would be a candidate refutation witness for
the selected emptiness premise and must be routed to fresh independent checking; a discovery author may
not certify or promote it.

## 4. Authorized next role and lineage

Route exactly one fresh P1 discovery transition:

```text
semantic_lineage=P01/F1-X/n8-pd-r01-canonical-core-empty-triage/r01
profile=collatzmind
required_skills=the-mind-of-a-mathematician,collatz-autonomous-proof-loop
prompt=00_governance/prompts/P1_F1X_N8_PD_R01_CANONICAL_CORE_EMPTY_DISCOVERY_R01_LAUNCH_PROMPT_FA.md
```

The role is obstruction-first discovery and falsification only. It may compare representations, derive
strictly smaller candidate lemmas, construct exact counterexamples to proposed mechanisms, search for an
exact core witness as falsification, kill routes, and return zero to two survivors. It may not compile,
verify, independently audit, assess readiness, integrate fields, formalize, perform external review,
mutate global state or registries, or release the root theorem.

The exact one-owner question is:

```text
Is the primitive minimum-normalized arithmetic core empty for every arbitrary finite unbounded period
p>=2 under d=2^A-3^p>0, d|B, B>d, b_0=1, and every strict minimum-prefix inequality; or can one exact
core witness be produced, without assuming a finite period bound or treating a bounded scan as universal
evidence?
```

## 5. Obstruction-first acceptance predicate

Admit three to six nonduplicate representations and select at most two survivors. Zero survivors is a
valid mathematical outcome. Every survivor must:

```text
retain arbitrary finite unbounded p rather than a hidden period cap
retain the exact ordered positive word and affine B recurrence
retain primitivity as a checked predicate with exact descent/lift accounting
retain d>0, d|B, and B>d separately
retain b_0=1 and every strict minimum-prefix inequality separately
state exact source and target quantifiers and every translation loss
provide strict theorem advantage over restating canonical-core emptiness
expose any imported cycle, Diophantine, transcendence, primitive-word, or finite-reduction theorem as a new obligation unless fixed evidence supplies it
separate bounded falsification from universal proof
preserve both N8 branch exclusions, N8, and every downstream target node as open
pass its cheapest decisive exact-arithmetic or symbolic falsifier
```

A candidate route may use exact divisibility/carry structure, primitive necklace structure, a proved
infinite descent, a p-adic/Archimedean incompatibility, or an unbounded-memory invariant, but it must
freeze every quantitative theorem it needs. It cannot survive by invoking “no nontrivial cycle,” a known
cycle bound, a floating logarithm heuristic, a fixed modulus, a bounded search, density, probability, or
agent agreement.

If an exact core witness candidate is produced, preserve its complete word, all `A_i`, all `B_i`, `A`,
`B`, `d`, divisibility quotient, primitivity witness, every strict inequality, and exact reconstructed
states. Return it to the controller as an author-side candidate requiring fresh independent replay and
implication audit. Do not call it a verified counterexample.

## 6. Mandatory hostile suite and preserved failures

The new discovery prompt must preserve and actively test at least these eight primary slots:

1. terminal `(2)`: `d|B` but `B=d` and reconstructed `x=1`; terminality is not core emptiness;
2. rational `(1,1,3)` and rotations: positive denominator and favorable block ratio do not imply
   divisibility, and rotation changes `B` to `19,31,49`;
3. all-ones: divisibility occurs with negative denominator/state;
4. proper power `(2,2)` versus primitive `(2)`: descent does not prove emptiness;
5. `p=1`: the source boundary is empty but supplies no bound or induction over `p>=2`;
6. bounded enumeration: every finite horizon remains falsification only;
7. minimum/primitivity: unique minimum and `b_0=1` are justified only after primitive distinctness, with
   transformed-state accounting;
8. target boundary: the periodic exclusion, aperiodic sibling, N8, N4, N2, N3, checkpoint totality,
   F1-X, F1, F0, R, formalization, external review, and release remain separate and open.

Also preserve `2^N-1` as an arbitrarily long hostile lifting/prefix family, starts `7` and `23` as reminders
that every finite lift remains explicit, the nonexclusionary direction of the block budget, and the
forward-only loss of A2. The rejected bare-divisibility, fixed cyclotomic/modulus, unquantified
reciprocal-linear-form, unproved primitive reduction, unchanged-`B` rotation, bounded-period, finite-state
plus bounded-correction plus globally bounded-block, and probabilistic routes remain rejected unless a
new exact hypothesis defeats their recorded witness.

## 7. Evidence typing and handoff

The discovery TCB is limited to frozen input bytes and hashes, exact integer/rational arithmetic in
shown derivations, explicit definitions, and checker source included in the qualified run. Finite search,
large cycle bounds, floating approximations, package validation, hash agreement, solver status, Lean
acceptance, agent agreement, and verifier non-applicability do not establish the universal open node.

A symbolic survivor returns to the controller for a separate audit-routing decision. A genuinely
machine-ready obligation returns for a compiler-routing decision. An exact witness candidate returns for
fresh independent replay and audit routing. A no-survivor outcome preserves all obstructions and returns
the exact node for a sibling discovery route. A technical abort returns the first failed predicate.
Every non-hard-stop outcome emits exactly one immutable controller request.

## 8. Fixed proof boundary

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

This decision authorizes exactly one fresh discovery transition. It neither proves nor refutes the
Collatz conjecture and does not reach the external root-release gate.
