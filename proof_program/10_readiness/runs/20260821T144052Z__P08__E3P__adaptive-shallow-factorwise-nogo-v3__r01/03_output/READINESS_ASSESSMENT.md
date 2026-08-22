# P8 proof-readiness assessment — adaptive shallow factorwise no-go v3

## Root status and disposition

**Raw Collatz root:** `OPEN`.

**Mission/Route-E decisive open cut:** `E3P-ALL-UNBOUNDED-PERIODS-v1 AND E3A-FIXED-POSITIVE-APERIODIC-ESCAPE-v1`. The present evidence changes neither conjunct. In particular, `E3A` is separate and remains `OPEN`. On the independent Route-F path, the earliest open node remains `F1-RAW-FIRST-DESCENT-v1`.

**Mission disposition:** `KILL-SUBCLASS`.

This disposition is exact and narrow. The audited theorem kills the subclass of exclusion procedures that, at qualifying `(p,L)`, are exhausted by the displayed Route-D envelope together with finitely many independently sorted actual-integer survival products of depths in a finite `D subset {0,...,L}` containing `L`. For an adaptive schedule `L=L(p)`, the kill applies on every infinite subsequence satisfying

```text
2^(L+1) <= ln(p+1)/(4 ln 2),
```

equivalently

```text
2^L <= ln(p+1)/(8 ln 2).
```

Avoidance therefore requires, within this subclass only,

```text
2^L > ln(p+1)/(8 ln 2),
```

and hence `L >= log_2 log p-O(1)` as a necessary condition, not a sufficient exclusion theorem. The evidence does **not** kill synchronized `L=p`, procedures retaining exact joint cycle predicates, deeper or unbounded state, the whole of E3P, Route E, or the Collatz conjecture.

**Strongest supported maturity:** `valid-local-lemma` (level 5 of the eleven-label model) for the exact method-class no-go. The bounded `6,757`-check rerun is only `reproducible-finite-computation` (level 4) and is regression support, not the source of the universal symbolic result. The root remains `precise-conjecture` (level 2). There is no proof candidate.

**Release gates:** local obstruction sealing `PASS`; E3P promotion `FAIL`; raw-root proof-candidate release `FAIL`.

## Frozen snapshot and input identities

- Assessment timestamp/run identity: `20260821T144052Z__P08__E3P__adaptive-shallow-factorwise-nogo-v3__r01`.
- Assessment mode: fixed-evidence, source-read-only readiness assessment; no proof, repair, or certificate replay was performed.
- Literature cutoff inherited from the prior frozen readiness snapshot: `2026-08-13T08:45:39Z`. No fresh literature search was performed.
- Canonical proof-program root: `[LOCAL_PROJECT_ROOT]/proof_program`.

| Input ID | Fixed artifact | SHA-256 verified for this assessment |
|---|---|---|
| `I-P4-MANIFEST` | `06_obligations/runs/20260821T143302Z__P04__E3P__adaptive-shallow-factorwise-nogo-v3__r01/08_manifest/manifest.json` | `78f795244acc5d70d755ae8e409e9386a1270dce8ab8374f28c31b8ee8247144` |
| `I-P4-PACKET` | `06_obligations/runs/20260821T143302Z__P04__E3P__adaptive-shallow-factorwise-nogo-v3__r01/03_output/OBLIGATION_PACKET.md` | `c44ecd3d37a0f4439c40a79450dcfca4db53a9c9b8457b7ca404900c42154ce1` |
| `I-P4-LOCK` | `06_obligations/runs/20260821T143302Z__P04__E3P__adaptive-shallow-factorwise-nogo-v3__r01/00_input/DEPENDENCY_LOCK.md` | `3c3fd6edb187bf299be7f9854a4c9f184caee9c30e6a88d0e28962ebe7367f51` |
| `I-P7-MANIFEST` | `09_audits/runs/20260821T143302Z__P07__E3P__adaptive-shallow-factorwise-nogo-v3__r01/08_manifest/manifest.json` | `8189ce81aaa1e38770156523088d9a687d3189adb47a45b819c1bcb8f714c828` |
| `I-P7-AUDIT` | `09_audits/runs/20260821T143302Z__P07__E3P__adaptive-shallow-factorwise-nogo-v3__r01/03_output/AUDIT_REPORT.md` | `f0358759c64b7d48a433e07515b1ce4eb1fc480d51614393d6e7441b5e4c8de5` |
| `I-REFERENCE` | `11_iteration_cycles/runs/20260821T132120Z__W02__defensible-mathematical-findings-report__r01/DEFENSIBLE_MATHEMATICAL_FINDINGS_REPORT_FA.md` | `bae4b3670f16f355a8d29f58f79da8a8d5da7d3286f4ba53d7f7ebc68c6b48ca` |
| `I-PRIOR-READINESS` | `10_readiness/runs/20260821T094740Z__W02__autonomous-successor-runtime__r03/READINESS_ASSESSMENT_t_304c3735.json` | `5500e78716e51880e1300d1480c8df25c061cfe3fa146d43cef1cbe967140dc7` |

The P4 and P7 manifest digests and the three separately supplied report/readiness digests match the fixed bytes. P7 also reports successful replay of every P4 local entry, direct external dependency, nested P1/P2 manifest entry, and common-input pin. Hash agreement identifies the inspected bytes; it does not itself establish mathematical truth.

## Frozen target and map conventions

On positive integers, the raw map is

```text
C_RAW(n) = n/2   if n is even,
C_RAW(n) = 3n+1  if n is odd.
```

The root theorem is

```text
R-RAW-COLLATZ-v1:
forall n in Z_{>0}, exists k>=0 such that C_RAW^k(n)=1.
```

For positive odd `u`, the terminalized odd-only map used by the local theorem is

```text
S_ODD(u) = (3u+1)/2^v2(3u+1),
```

with `1` terminal and excluded from every nonterminal cycle. The previously audited finite-clock bridges between `S_ODD`, the shortcut map, and `C_RAW` remain local bridge results; they do not provide universal descent.

## Strongest currently supported statement

For odd `m>=1` and integer `d>=0`, let

```text
C_{m,0} = {odd y>=m},
C_{m,d} = {odd y>=m : S_ODD^i(y)>=m for 1<=i<=d}  for d>=1,
```

enumerate `C_{m,d}` increasingly as `c_{m,d}(r)`, and set

```text
Q_{m,d}(p) = product_{0<=r<p}(3+1/c_{m,d}(r)),
alpha_p = min{a in Z : 2^a>3^p},
rho_p = 2^alpha_p/3^p,
E_p(m) = product_{0<=r<p}(1+1/(3(m+2r))).
```

For every integer `L>=1`, every integer `p>=1` satisfying

```text
H=2^(L+1) <= ln(p+1)/(4 ln 2),
```

and every nonempty finite `D subset {0,...,L}` with `L in D`, set `m=H-1`. Then, for every `d in D`,

```text
m in C_{m,d},
2^alpha_p < Q_{m,d}(p),
rho_p < E_p(m).
```

Consequently, under the explicit class-exhaustion condition, `m` is a non-exclusion witness candidate minimum for any decision procedure using only the displayed Route-D envelope and those finitely many independently sorted survival products; it is not proved to be a non-cycle. P7-v3 found no actionable `P0`, `P1`, `P2`, or `P3` issue and assigned `valid-local-result`.

This statement is symbolic. Its explicit witnesses are positive odd integers, and its transition identities use the exact `S_ODD` map. The independently sorted factors need not be states of one orbit, and the witness is not a cycle.

## Exact proof-obligation DAG

Edge direction below is `prerequisite -> consumer`. The root is an `OR` of complete routes; every listed conjunct inside a route is `AND`-required.

```text
R-RAW-COLLATZ-v1                                                     [OPEN]
OR
├─ Route F = F0-MAP-EQUIVALENCE-v1                                  [PROVED]
│           AND F1-RAW-FIRST-DESCENT-v1                              [OPEN]
│           AND F2-STRONG-INDUCTION-v1                               [CONDITIONAL]
│
└─ Route E = E0-FAILURE-MODE-DICHOTOMY-v1                            [PROVED]
            AND E1-GLOBAL-NONTRIVIAL-CYCLE-EXCLUSION-v1              [OPEN]
            │   └─ E3P-ALL-UNBOUNDED-PERIODS-v1                     [OPEN]
            │       ├─ E3P-FIXED-P-KP-REDUCTION-v1                  [PROVED; support only]
            │       ├─ JOINT-CYCLE-PREDICATE-AND-COVERAGE-v1        [UNSCOPED/OPEN]
            │       └─ ADAPTIVE-SHALLOW-FACTORWISE-PROMOTION-v3     [STRATEGY-BLOCKED]
            │           └─ LEM-C-ADAPTIVE-SHALLOW-FACTORWISE-NOGO-v3 [PROVED]
            │               ├─ V3-FROZEN-INSTANCE                    [IDENTITY REPLAYED]
            │               ├─ V3-WITNESS-AND-DOMAIN-COVERAGE        [PROVED]
            │               ├─ V3-TRANSITION-AND-INEQUALITY-SOUNDNESS [PROVED]
            │               ├─ V3-CLASS-EXHAUSTION-BOUNDARY          [EXPLICIT SCOPE]
            │               └─ V3-REGRESSION-REPLAY                  [REPRODUCED; SUPPORT ONLY]
            │
            AND E2-GLOBAL-UNBOUNDED-APERIODIC-EXCLUSION-v1           [OPEN]
                └─ E3A-FIXED-POSITIVE-APERIODIC-ESCAPE-v1            [OPEN]

Route D-survival fan-in (another root path):
F0-MAP-EQUIVALENCE-v1                                                [PROVED]
AND E4-SURVIVAL-SIEVE-TO-FIRST-DESCENT-v1                            [CONDITIONAL]
    ├─ E3P-ALL-UNBOUNDED-PERIODS-v1                                 [OPEN]
    ├─ E3A-FIXED-POSITIVE-APERIODIC-ESCAPE-v1                        [OPEN]
    └─ BRIDGE-S-T-RAW-v1                                             [PROVED]
AND F2-STRONG-INDUCTION-v1                                           [CONDITIONAL]
-> R-RAW-COLLATZ-v1
```

Explicit edge semantics:

- `F0 AND F1 AND F2 -> R` is the first-descent route.
- `E0 AND E1 AND E2 -> R` is the exhaustive failure-mode route: a bounded nonterminating positive orbit repeats; excluding cycles alone does not exclude an unbounded nonperiodic orbit.
- `E3P-ALL -> E1` is an implication only after exact cycle coverage/canonicalization; separately fixed finite `K_p` reductions are support-only and do not supply the all-`p` quantifier.
- `E3A -> E2` would exclude the fixed-positive aperiodic branch, but the supplied fixed evidence leaves E3A open and identifies its current formulation as target-equivalent rather than a derived bridge.
- `E3P-ALL AND E3A AND BRIDGE-S-T-RAW -> E4`; then `F0 AND E4 AND F2 -> R`. This fan-in is conditional because both substantive universal premises are open.
- `V3-FROZEN-INSTANCE AND V3-WITNESS-AND-DOMAIN-COVERAGE AND V3-TRANSITION-AND-INEQUALITY-SOUNDNESS AND V3-CLASS-EXHAUSTION-BOUNDARY -> LEM-C-...-v3` establishes the local method-class theorem. `V3-REGRESSION-REPLAY` is corroborating evidence only.
- `LEM-C-...-v3 -> ADAPTIVE-SHALLOW-FACTORWISE-PROMOTION-v3` sets the latter to `strategy-blocked`; it has **no implication edge** to `E3P-ALL`, `E1`, `E3A`, `F1`, or `R`.
- A future route retaining exact closure, divisibility, transition order, positive reconstruction, exact valuations, distinctness, primitive return, synchronized `L=p`, or deeper/unbounded state lies outside the killed child and requires a newly frozen bridge.

## Exact node ledger

`Parents` are downstream consumers. Evidence IDs refer to the frozen-input table.

| Node ID | Exact statement and scope | Parents / edge | Evidence and imported verdict | State | Maturity | Earliest blocker |
|---|---|---|---|---|---|---|
| `R-RAW-COLLATZ-v1` | `forall n>0 exists k>=0: C_RAW^k(n)=1`. | Root; `OR(Route F, Route E)`. | `I-PRIOR-READINESS`, `I-REFERENCE`: root open; no proof candidate. | `open` | `precise-conjecture` | `E3P-ALL... AND E3A...` on Route E; `F1...` on Route F. |
| `F0-MAP-EQUIVALENCE-v1` | Reaching `1` under the shortcut map and raw map is equivalent by finite clock expansion. | `R`; `AND` on Route F. | Imported from `I-PRIOR-READINESS`: accepted at finite-prefix scope. | `proved` | `valid-local-lemma` | None at its scope. |
| `F1-RAW-FIRST-DESCENT-v1` | `forall n>1 exists j>=1: C_RAW^j(n)<n`. | `R`; substantive `AND` premise. | `I-PRIOR-READINESS`, `I-REFERENCE`: incomplete. | `open` | `precise-conjecture` | Universal periodic and fixed-positive aperiodic exclusions. |
| `F2-STRONG-INDUCTION-v1` | Universal first descent implies termination by strong induction. | `R`; implication from F1. | `I-PRIOR-READINESS`: conditional implication accepted. | `conditional` | `conditional-theorem` | `F1-RAW-FIRST-DESCENT-v1`. |
| `E0-FAILURE-MODE-DICHOTOMY-v1` | Every nonterminating positive orbit is eventually periodic or unbounded and nonperiodic. | `R`; `AND` on Route E. | `I-PRIOR-READINESS`, `I-REFERENCE`: standard bounded-orbit repetition argument. | `proved` | `valid-local-lemma` | None. |
| `E1-GLOBAL-NONTRIVIAL-CYCLE-EXCLUSION-v1` | No nonterminal positive Collatz cycle exists, for all periods without cutoff. | `R`; `AND` on Route E. | `I-PRIOR-READINESS`, `I-REFERENCE`: incomplete. | `open` | `precise-conjecture` | `E3P-ALL-UNBOUNDED-PERIODS-v1`. |
| `E2-GLOBAL-UNBOUNDED-APERIODIC-EXCLUSION-v1` | No unbounded nonperiodic positive Collatz orbit exists. | `R`; `AND` on Route E. | `I-PRIOR-READINESS`, `I-REFERENCE`: incomplete. | `open` | `precise-conjecture` | `E3A-FIXED-POSITIVE-APERIODIC-ESCAPE-v1`. |
| `E3P-FIXED-P-KP-REDUCTION-v1` | For each separately fixed `p`, every positive minimal-period-`p` `S_ODD` cycle minimum lies in finite `K_p`. | `E3P-ALL`; support-only. | `I-PRIOR-READINESS`, `I-REFERENCE`: `valid-local-result`. | `proved` | `valid-local-lemma` | No all-`p` force. |
| `E3P-ALL-UNBOUNDED-PERIODS-v1` | No `K_p` contains a nonterminal cycle minimum for any positive period `p`. | `E1`; implication with exact cycle coverage. | `I-PRIOR-READINESS`, `I-REFERENCE`, `I-P7-AUDIT`: incomplete and unchanged by v3. | `open` | `precise-conjecture` | No exact all-`p` joint predicate/bridge outside the killed subclass. |
| `JOINT-CYCLE-PREDICATE-AND-COVERAGE-v1` | Required future child: a frozen exact joint predicate and proof that every nonterminal cycle yields a witness satisfying it. No such predicate or theorem is supplied in this snapshot. | `E3P-ALL`; prospective `AND` bridge. | `I-P7-AUDIT`: exact closure/order/divisibility and related joint predicates are outside scope and require a new bridge. | `unscoped` | `observation-or-analogy` | Statement, quantifiers, coverage theorem, and falsifier are not frozen. |
| `BRIDGE-S-T-RAW-v1` | Odd-only descent and shortcut descent lift by exact finite clock expansion to raw-map descent; even starts descend immediately. | `E4`; `AND` bridge. | `I-PRIOR-READINESS`: passes at finite-prefix scope. | `proved` | `valid-local-lemma` | None at its bridge scope. |
| `E4-SURVIVAL-SIEVE-TO-FIRST-DESCENT-v1` | `E3P-ALL` and `E3A`, with the exact map bridge, imply universal raw first descent through the periodic/injective dichotomy. | `F1` and `R`; conditional fan-in. | `I-PRIOR-READINESS`: `conditional-result`. | `conditional` | `conditional-theorem` | `E3P-ALL... AND E3A...`. |
| `V3-FROZEN-INSTANCE` | The P4-v3 theorem package and P7-v3 audit are the fixed byte instances identified above. | `LEM-C-...-v3`; `AND` identity prerequisite. | `I-P4-MANIFEST`, `I-P7-MANIFEST`; hashes match, and P7 replayed nested pins. | `independently-reproduced` | `reproducible-finite-computation` | None for identity; identity is not proof. |
| `V3-WITNESS-AND-DOMAIN-COVERAGE` | For `z_r=2^(L+1)(r+1)-1`, every required finite `S_ODD` iterate is an explicit positive odd integer at least `z_r`, so `z_r in C_{m,d}` and `c_{m,d}(r)<2^(L+1)(r+1)`. | `LEM-C-...-v3`; `AND`. | `I-P4-PACKET`, `I-P7-AUDIT`: `valid-local-result`. | `proved` | `valid-local-lemma` | None at stated finite-depth scope. |
| `V3-TRANSITION-AND-INEQUALITY-SOUNDNESS` | Exact valuation-one transitions, order statistics, logarithmic bounds, unique factorization, and Route-D comparison imply `2^alpha_p<Q_{m,d}(p)` and `rho_p<E_p(m)` for every quantified input. | `LEM-C-...-v3`; `AND`. | `I-P4-PACKET`, `I-P7-AUDIT`: fresh symbolic audit found no P0-P3 issue. | `proved` | `valid-local-lemma` | None at stated scope. |
| `V3-CLASS-EXHAUSTION-BOUNDARY` | The non-exclusion-witness conclusion applies only to a decision procedure exhausted by the displayed independent factorwise tests; joint predicates, synchronized `L=p`, and deeper/unbounded state are excluded from the class. | `LEM-C-...-v3`; scope-defining condition. | `I-P4-PACKET`, `I-P7-AUDIT`: essential scope boundary. | `proved` | `valid-local-lemma` | A concrete procedure must establish class membership before the no-go applies. |
| `V3-REGRESSION-REPLAY` | The P1 regression rerun returns `PASS` with `6,757` exact checks for its explicit finite fixtures. | `LEM-C-...-v3`; support-only, no universal implication. | `I-P7-AUDIT`: regression-only. | `independently-reproduced` | `reproducible-finite-computation` | No finite-to-universal bridge, and none is claimed. |
| `LEM-C-ADAPTIVE-SHALLOW-FACTORWISE-NOGO-v3` | The quantified theorem stated above and its necessary depth-growth corollary for the exact method subclass. | `ADAPTIVE-SHALLOW-FACTORWISE-PROMOTION-v3`; obstruction implication. | `I-P4-PACKET`, `I-P7-AUDIT`: `valid-local-result`; no P0-P3 finding. | `proved` | `valid-local-lemma` | None for the local theorem; universal cycle exclusion remains outside scope. |
| `ADAPTIVE-SHALLOW-FACTORWISE-PROMOTION-v3` | Claim that the qualifying shallow, finitely multiscale, independently factorized subclass can exclude all candidate minima needed for E3P. | No valid edge to `E3P-ALL`; this route child is retired. | `I-P7-AUDIT`: explicit non-exclusion witnesses at every qualifying `(p,L)`. | `strategy-blocked` | `valid-local-lemma` for the obstruction establishing the block | Any surviving method must leave this exact subclass. |
| `E3A-FIXED-POSITIVE-APERIODIC-ESCAPE-v1` | Every fixed-positive injective no-descent `S_ODD` orbit is excluded by a non-tautological pointwise mechanism. | `E2`; required implication. | `I-PRIOR-READINESS`, `I-REFERENCE`, `I-P7-AUDIT`: incomplete; v3 does not address it. | `open` | `precise-conjecture` | No fixed-positive aperiodic bridge. |

All ledger entries are checked at the 2026-08-21 assessment snapshot. P4 is the author/source of the new local theorem; P7 is the role-separated scope/identity auditor; prior readiness and the frozen reference report supply the unchanged root-route context. Agent-role agreement is treated as correlated review, not as peer review or theorem promotion.

## Route states, decisive cuts, and exact effect

| Route or child | State after v3 | Earliest decisive open/failed node | Strongest surviving result |
|---|---|---|---|
| Route F: first descent | `live/open` | `F1-RAW-FIRST-DESCENT-v1` | Exact finite map bridges and conditional strong-induction implication. |
| Route E: failure-mode split | `live/open` | Minimal `AND` cut: `E3P-ALL-UNBOUNDED-PERIODS-v1` and `E3A-FIXED-POSITIVE-APERIODIC-ESCAPE-v1` | Exact dichotomy plus audited local periodic reductions; neither global branch is excluded. |
| Route D-survival fan-in to first descent | `live/conditional` | `E3P-ALL-UNBOUNDED-PERIODS-v1 AND E3A-FIXED-POSITIVE-APERIODIC-ESCAPE-v1` | The map bridge and conditional fan-in are valid; both universal premises remain open. |
| E3P fixed-`p` Route-E sieve | `live/local` | `E3P-ALL-UNBOUNDED-PERIODS-v1` | A finite `K_p` reduction for each separately fixed `p`; no simultaneous all-`p` elimination. |
| Qualifying adaptive-shallow independent-factorwise promotion | `strategy-blocked` | `LEM-C-ADAPTIVE-SHALLOW-FACTORWISE-NOGO-v3` supplies a class-wide non-exclusion obstruction | Necessary depth growth for this subclass only. |
| Joint closure/order/divisibility or synchronized/deeper E3P route | `not yet scoped` | `JOINT-CYCLE-PREDICATE-AND-COVERAGE-v1` | None beyond the existing fixed-`p` reductions. |
| E3A aperiodic branch | `live/open`, separate | `E3A-FIXED-POSITIVE-APERIODIC-ESCAPE-v1` | No new result from v3. |

Exact effect on `E3P`: the strategy ledger gains one audited `strategy-blocked` child. The state, maturity, and truth status of `E3P-ALL-UNBOUNDED-PERIODS-v1` remain `open` / `precise-conjecture` / unestablished. The no-go does not exclude a real cycle.

Exact effect on the raw root: none. `R-RAW-COLLATZ-v1` remains open, `root_claim_changed=false`, `proof_candidate=none`, and no universal implication edge has closed.

## Open assumptions and bridges

- The local non-exclusion-witness consequence is conditional on exact membership in the stated method class: the decision procedure must be exhausted by the displayed Route-D and independently sorted survival-product tests.
- Independently sorted factors are not a synchronized orbit. No bridge to exact cycle closure `2^A-3^p`, divisibility `d|B`, transition order, positive reconstruction, exact valuations, distinctness, or primitive return is supplied.
- The theorem acts only at qualifying `(p,L)` and qualifying subsequences of an adaptive schedule. The negated depth inequality is necessary for evasion, not sufficient for cycle exclusion.
- No uniform all-period bound or simultaneous elimination theorem is supplied; `E3P-ALL-UNBOUNDED-PERIODS-v1` remains open.
- `E3A-FIXED-POSITIVE-APERIODIC-ESCAPE-v1` remains a separate open obligation. Cycle exclusion would not close it.
- The finite-clock map bridges are established only as bridges; they cannot lift this local obstruction to first descent or the raw root without the missing universal premises.

## Separate assurance axes

| Axis | Assessment |
|---|---|
| Theorem strength | Audited symbolic local method-class obstruction with universal quantifiers only inside its exact restricted class; no all-period cycle exclusion and no raw-root theorem. |
| Logical audit | P7-v3 re-audited the v3 wording, identities, quantifiers, inequalities, model lifting, dependencies, and scope; no actionable P0-P3 finding. This is a role-separated software-agent audit, not external human validation. |
| Machine assurance / TCB | The core result is symbolic and claims no machine certificate. Python arbitrary-precision arithmetic and filesystem SHA-256 support regression and identity checks only. No solver proof object or proof-assistant kernel check exists. |
| Reproducibility | P7 replayed the pinned dependency chain and reran `6,757` exact regression checks. This supports package identity and finite fixtures; it does not independently machine-check the universal theorem. |
| Formalization | No proof-assistant formalization, axiom audit, or kernel-checked statement is supplied. |
| Publication maturity | The v3 local obstruction is frozen, hash-bound, audited, limitation-disclosed, and sealable as a local result. There is no end-to-end proof manuscript or root review package. |
| Peer review | None evidenced. |
| Specialist-community acceptance | Unassessed and not self-certifiable. |

These axes are not averaged. Strong local audit and reproducibility cannot compensate for an open universal lifting edge.

## Release-gate decision

| Gate | Status | Evidence/reason |
|---|---|---|
| Exact local statement, quantifiers, map, and class boundary | `PASS` | P4-v3 is self-contained; P7-v3 found semantic parity and no P0-P3 issue. |
| Frozen local source and audit identities | `PASS` | P4 and P7 manifests and payload hashes match. |
| Independent logical audit at the claimed local scope | `PASS` | P7-v3 verdict `valid-local-result`. |
| Machine certificate for the local theorem | `NOT-APPLICABLE` | The theorem is symbolic; the finite script is regression-only. |
| Local-obstruction sealing | `PASS` | `READY_FOR_SEALING_AS_P7_VALID_LOCAL_RESULT` is supported. |
| E3P all-period lifting | `FAIL` | No exact nonfactorwise joint bridge or simultaneous all-`p` elimination. |
| E3A aperiodic exclusion | `FAIL` | E3A remains open and untouched. |
| Complete route to `R` with no core open edge | `FAIL` | Both Route F and Route E retain decisive universal gaps. |
| Root proof-candidate package | `FAIL` | `proof_candidate=none`; no complete manuscript/formal/certificate package. |
| External independent human review | `UNKNOWN` | No evidence supplied. |
| Peer review and community acceptance | `UNKNOWN` | No evidence supplied; cannot be self-certified. |

Overall local disposition is `KILL-SUBCLASS` with preservation/sealing of the valid obstruction. Overall E3P and root release gate is `FAIL`.

## Exactly one next action

**Target `E3P-ALL-UNBOUNDED-PERIODS-v1`: freeze one new P4 obligation that defines a single exact joint cycle predicate outside the killed independently factorized subclass and proves, or makes directly falsifiable, the coverage implication that every nonterminal positive cycle yields a witness satisfying that predicate.** The frozen statement must retain whichever of exact closure, divisibility, transition order, positive reconstruction, exact valuations, distinctness, and primitive return it uses; synchronized `L=p` or deeper/unbounded state must be stated explicitly if used. Acceptance is a hash-bound quantified statement plus an auditable cycle-to-predicate coverage argument or an exact counterexample. Further testing inside the killed shallow independent-factorwise subclass is not this action.

## Assessment limits

- This assessment imports the exact P7 verdict and prior readiness context; it does not re-prove the theorem, repair any source, or replay certificate arithmetic.
- Only the fixed hash-pinned inputs listed above were treated as evidence. Historical artifacts not incorporated by those fixed inputs were not re-evaluated.
- The reference report is a secondary synthesis and explicitly yields to canonical hash-bound source artifacts on conflict.
- The literature cutoff is 2026-08-13; later literature was not searched.
- The P7 audit's `6,757` checks are finite regression. They do not establish the symbolic theorem or any universal Collatz claim by exhaustion.
- Shared model/training/infrastructure correlation limits the independence of software-agent roles. No agent agreement is promoted to mathematical proof, peer review, or community acceptance.
- This assessment neither proves nor refutes the Collatz conjecture and does not alter `E3A`.
