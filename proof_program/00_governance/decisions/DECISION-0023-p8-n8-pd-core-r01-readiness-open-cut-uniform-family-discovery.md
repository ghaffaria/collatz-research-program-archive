# DECISION-0023 — P8 N8 PD-core r01 readiness open cut routing to uniform-family discovery

Date: `2026-08-07`

Status: `ACCEPTED_READINESS_OPEN_CUT_REROUTE_TO_FRESH_P1_UNIFORM_FAMILY_DISCOVERY`

Authority: prospective autonomous transition under `DECISION-0003` and `AUTONOMY_CONTRACT.json`.

## 1. Exact predecessor and classification

The predecessor task is `t_02c13756`, run `20260807T041620Z__P08__F1-X__n8-pd-core-r01-envelope-audit-readiness__r01`. Its exact controller observation, including the predecessor summary and next-owner question verbatim, is frozen at:

```text
00_governance/automation/history/P8_N8_PD_CORE_R01_READINESS_OPEN_CUT_t_02c13756.json
sha256=8174eb4356f4d8184d08015f19795a8d3378a8c90a7657b693a75f02a2174e04
```

The incoming immutable request is `00_governance/automation/runtime/requests/p8-f1x-n8-pd-core-r01-uniform-family-open-cut-t_02c13756.json`, SHA-256 `966d3cf0140b01f23b3f47dd4c3805973db0504a414dcd6bd8d9a168eeaa8ce2`, and passes the exact transition schema plus autonomy role, prompt, path-containment, and budget checks. The P8 manifest has SHA-256 `788afdb7fa9b95c05cbacdfc8edc5f5ce971f3393a4d45db3714526edefc72a0`; its sidecar has SHA-256 `e94e58f0ee92eb55388948032cdeca6cf6a107a2e76d52e02cf6c8c6e07a4ecc`; and its fresh post-freeze replay is `PASS` at SHA-256 `1a5026e4b870ff3160dd23c234dc02fa8f63e55becd418f0fa9473ab3e2a6e2f`.

A fresh controller replay checked all ten manifest entries, the exact 13-file frozen package, file and directory modes, absence of links, the 21 fixed readiness validations, the immutable 54-node/12-edge portfolio, both raw JSONL registries, the fixed proof boundary, and the incoming request. This establishes identity, containment, and route admissibility only. It is not a second mathematical audit and does not prove an open node.

The fixed outcome `READINESS_OPEN_CUT_PD_CORE_R01_UNIFORM_FAMILY_REJECTION` is classified `READINESS_OPEN_CUT`. It is not a technical failure, mathematical refutation, certificate, proof candidate, root closure, or hard stop.

## 2. Strongest surviving result and non-promotion

The fixed independent audit and readiness portfolio preserve exactly these new local objects:

1. `C1/LEM-PD-CORE-R01-01-DISTINCT-STATE-ENVELOPE` is a necessary rational envelope for every already-assumed full primitive minimum-normalized core at arbitrary finite unbounded `p>=2`.
2. `C2/LEM-PD-CORE-R01-02-PER-PERIOD-FINITE-MINIMUM-BOUND` gives, for each separately fixed `p`, either direct exclusion when the exact threshold set is empty or a finite exact candidate-minimum set ending at `M_p`; it gives no period bound and no finite global union.
3. `C3/LEM-PD-CORE-R01-03-INITIAL-ONE-RUN-CONGRUENCE` is auxiliary pruning only and supplies no run bound, descent, or well-founded order.
4. `EDGE/PD-CORE-R01-UNIFORM-REJECTION-TO-CANONICAL-EMPTY` says that C1, C2, and a separately established uniform-family rejection premise imply canonical-core emptiness, with C2's empty/nonempty branch explicit.

The fourth object proves none of its open premises or conclusion. The strongest result class is `valid-local-result`. There is no machine certificate, verifier pass, Lean artifact, formalization, second independent audit, root manuscript, external review, or community acceptance. The `p<=200` start scan and all bounded word scans remain falsification evidence without universal force.

## 3. Exact decisive open cut

For each `p>=2`, let

```text
a_p = min{a in Z : 2^a > 3^p},
rho_p = 2^a_p / 3^p,
E_p(m) = product_(0<=r<p) (1 + 1/(3(m+2r))),
S_p = {odd m>=3 : m=3 mod 4 and E_p(m)>=rho_p}.
```

C2 preserves two branches: if `S_p` is empty, that one period is excluded directly and `M_p` must not be formed; otherwise `M_p=max S_p` and every full core at period `p` has candidate minimum `m in S_p` with `3<=m<=M_p`.

The exact open node is:

```text
OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION:
For every arbitrary finite unbounded p>=2, either S_p is empty, or every candidate odd
m=3 mod 4 with 3<=m<=M_p fails at least one exact full canonical-core predicate under
its deterministic odd-only valuation word: return at p, d>0, d|B, B>d, primitivity,
b_0=1, or every strict minimum-prefix inequality.
```

The selected target path remains:

```text
C1 AND C2 AND OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION [open]
=> OBL-PD-R01-CANONICAL-CORE-EMPTY [open]

OBL-PD-R01-CANONICAL-CORE-EMPTY [open]
AND audited BL-PD-R01-01..03
=> OBL-N8-R01-PERIODIC-DIVISIBILITY [open]

A2/BL-N8-R01-02
AND OBL-N8-R01-PERIODIC-DIVISIBILITY [open]
AND OBL-N8-R01-APERIODIC-IMAGE [open]
=> N8-SUBCRITICAL-UNBOUNDED-IMAGE [open].
```

Closing the selected cut would not by itself close the canonical node without the fixed edge, the aperiodic sibling, N8, N4, N2, N3, checkpoint totality, F1-X, F1, F0, or R.

## 4. Authorized next role and lineage

Route exactly one fresh P1 discovery transition:

```text
semantic_lineage=P01/F1-X/n8-pd-core-r01-uniform-family-rejection-triage/r01
profile=collatzmind
required_skills=the-mind-of-a-mathematician,collatz-autonomous-proof-loop
prompt=00_governance/prompts/P1_F1X_N8_PD_CORE_R01_UNIFORM_FAMILY_REJECTION_DISCOVERY_R01_LAUNCH_PROMPT_FA.md
```

The role is obstruction-first discovery and falsification only. It may compare three to six nonduplicate representations, derive strictly smaller candidate lemmas, construct exact counterexamples to proposed uniform mechanisms, kill routes, and return zero to two survivors. It may not compile, independently verify, audit, assess readiness, integrate fields, formalize, mutate global state or registries, perform external review, or release the root theorem.

The exact one-owner question is:

```text
Can the arbitrary-unbounded-period candidate families left by C1 and C2 be rejected uniformly—that is, for every p>=2, with an empty S_p excluding that period directly and every candidate odd m congruent to 3 modulo 4 with 3<=m<=M_p in the nonempty branch failing at least one full canonical-core predicate—without assuming a period cap or promoting any bounded scan to universal evidence?
```

## 5. Obstruction-first acceptance predicate

Every survivor must:

```text
retain the universal quantifier over arbitrary finite unbounded p>=2
retain C2's empty/nonempty S_p semantics and forbid max(empty)
retain the full deterministic odd-only orbit and all canonical-core predicates separately
supply a strict uniform theorem advantage over infinitely many per-fixed-p finite checks
state exact source/target quantifiers, encoding, decoding, and all information loss
separate an envelope necessary condition from a full-core existence or rejection claim
expose every compactness, induction, recurrence, automaton, period-bound, Diophantine,
p-adic, transcendence, or finite-reduction theorem as an explicit obligation unless fixed evidence supplies it
preserve C1-C3 and both typed conditional edges at exact audited scope
preserve canonical-core emptiness, both N8 branches, N8, and all target nodes as open
pass its cheapest decisive exact-arithmetic or symbolic falsifier
```

A survivor may provide a cross-period recurrence with a proved monotone/well-founded measure, an ordered divisibility/carry obstruction uniform in `p`, an exact deterministic-start descent, an unbounded-memory invariant with a separately proved exclusion consequence, or a smaller machine-ready obligation. It cannot survive by invoking bounded scans, a period cap, probability, compactness without hypotheses, induction without a quantified step, a fixed modulus, or agent agreement.

## 6. Mandatory hostile suite and preserved failures

The discovery prompt must preserve and actively test:

1. `E_70(3)<2<=E_71(3)` and `1<rho_p<2`, which refute the envelope alone as an all-period sieve for every `p>=71`;
2. the `(p,m)=(71,3)` projection nondecoder witness, which shows an envelope candidate is not a decoded core;
3. the `p<=14` word scan and `p<=200` start scan as bounded falsification only;
4. empty `S_p`, which excludes that one period directly and forbids `max(empty)`;
5. terminal `(2)`, rational `(1,1,3)` and rotations, negative all-ones words, and proper powers such as `(2,2)`;
6. `2^N-1`, which gives arbitrarily long valuation-one prefixes, so C3 is not a run bound;
7. starts `7` and `23`, which share an initial run but differ after the next drop;
8. variable modulus, order/sign loss, primitive lift accounting, and unchanged-`B` rotation failures;
9. both N8 branches and every downstream implication as distinct open obligations; and
10. the strategy block against bounded finite state plus bounded correction plus globally bounded block length.

All predecessor obstructions and rejected routes remain preserved. A route may be revived only with a genuinely new exact hypothesis that defeats its recorded witness.

## 7. Evidence typing and handoff

The discovery TCB is limited to frozen input bytes/hashes, explicit definitions, exact integer/rational derivations, and any checker source included in a qualified run. Finite search, large lower bounds, floating approximations, hash agreement, package validation, solver status, Lean acceptance, agent agreement, and verifier non-applicability do not establish the universal node.

A symbolic survivor returns to the controller for separate audit routing. A genuinely machine-ready obligation returns for compiler routing. A concrete exact witness returns for fresh independent verification and implication audit. A no-survivor outcome preserves the failed branches and returns the same cut for a sibling discovery tournament. A technical abort returns its first exact failed predicate. Every non-hard-stop outcome emits exactly one immutable controller request.

## 8. Fixed proof boundary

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

This decision authorizes exactly one fresh discovery transition. It neither proves nor refutes the Collatz conjecture and does not reach the external root-release gate.
