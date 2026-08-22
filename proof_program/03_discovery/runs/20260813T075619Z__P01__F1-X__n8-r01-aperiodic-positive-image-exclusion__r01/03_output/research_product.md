# Scope

## Target lock and negation

Target: exclude a single fixed positive odd start `n` whose terminalized odd-only itinerary never reaches `1`, whose exact valuation word `a_j=v2(3m_j+1)` is not eventually periodic, and for which `3^j 2^A_j <= 10^j` at every `j>=1`.

Negation: such one fixed positive odd `n` exists. Varying-start families, arbitrary compatible words, and block-end inequalities do not instantiate this negation.

Run `20260813T075619Z__P01__F1-X__n8-r01-aperiodic-positive-image-exclusion__r01` is upstream discovery only. Novel nodes remain observations, hypotheses, candidate definitions, candidate lemmas, obstructions, or open obligations. `candidate-complete` is author-side and is not an audit verdict.

## Morphology diagnosis and initial obligation DAG

The target is universal exclusion of one infinite deterministic orbit. The burden is local-to-global and exact-image: finite cylinders must cohere to the same positive integer, all-stage nonterminality must survive, and every prefix—not average drift—must obey the budget. A successful route needs a finite bad-prefix certificate or a well-founded ranking, but none is currently available.

Backward chain:

`fixed positive start + exact cylinders + terminal mask + pointwise slack + aperiodicity`
`-> CUT-AE-R01-IMAGE-RIGIDITY`
`-> OBL-N8-R01-APERIODIC-IMAGE`
`+ separate periodic exclusion -> N8`
`+ N4/N2/N3 -> F1-X -> F1 -> F0 -> R`.

Excluded scope: periodic-image exclusion, even starts, arbitrary or negative 2-adic starts, N4/N2/N3 construction, compilation, verification, audit, readiness, and root release.

# Representations

## Tournament

| Card | Representation | Cheapest falsifier | Decision | Exact reason |
|---|---|---|---|---|
| A | exact cylinders + diagonal stabilization + terminal mask | sparse aperiodic compatible chain | killed | exact membership language, but no rigidity excluding a stabilized aperiodic positive chain |
| B | carry/slack automaton | unbounded carry and sparse slack path | killed | exact recurrence, but infinite-state and no well-founded ordering or finite decoder |
| C | low-complexity aperiodic subshift | sparse power-of-two defects | killed | recognizes structured aperiodicity but supplies no positive-image exclusion |
| D | renewal/block defects | rotated periodic block and early-prefix failure | killed | block/average data lose every-prefix phase and carry identity |
| E | finite quotient + decoder | 7/23 shared prefix and sidecar loss | killed | no quotient passed coverage, soundness, terminal semantics, and fixed-start lifting simultaneously |

Duplicate-family test: A is inverse-limit/cylinder, B arithmetic state dynamics, C symbolic complexity, D renewal/block coding, and E finite abstraction. None is merely a rename of another.

## Translation contracts

Cylinder contract: source is a finite positive word plus one fixed positive odd start; target is the congruence `n=r_j mod 2^(A_j+1)` with totalized affine states. Exact finite valuations are preserved. Terminal semantics and positive ordinary-integer diagonal membership are lost unless separately restored.

Carry/slack contract: source is one exact odd-only orbit. Target is `(c_j,L_j)` where `c_j=(m_j-1)/2`, `E_j=A_j-j`, `U_j=max{e:3^j2^(j+e)<=10^j}`, and `L_j=U_j-E_j`. Exact dynamics and the every-prefix budget are preserved; a finite state space and ranking are not.

Sparse-word contract: source is the power-of-two-defect word; target records factor complexity and slack. It preserves aperiodicity and budget and deliberately loses positive-integer image. Its role is obstruction, not construction.

# Falsifiers

1. Fixed versus varying: `n_N=2^N-1` realizes `N-1` valuation-one steps before an exceptional step, but changes the start with `N`.
2. Positive image: the all-ones exact-cylinder chain converges to `-1` in `Z_2`, not a positive ordinary integer.
3. Terminal mask: `(4,2,2,...)` has residues stabilized at `5` but the terminalized orbit `5->1` ends after the first symbol.
4. Budget-only: the sparse word `a_j=2` at power-of-two positions and `1` otherwise is aperiodic and satisfies the every-prefix budget.
5. Long nonclosure: start `47` reaches odd state `23` only after 34 odd-only steps.
6. Lift collision: starts `7` and `23` share prefix `(1,1)` but diverge.
7. Periodic control: `(1,1,3)^infinity` has block ratio `108/125<1`; deleting aperiodicity enters the separately open periodic branch.
8. Computation: no finite scan may be promoted without a finite-reduction theorem and independent replay.

The JSON product marks all eight deletion tests `TRIGGERED`. They are author-side route-mechanism REF witnesses, not controlled audit verdicts.

## Falsification execution

Scratch diagnostics checked the corrected `2^N-1` formula for `2<=N<=16`, the sparse budget/formula through `j=4096`, exact terminal examples, carry/slack identities on starts 7 and 23 and the 34-step 47-to-23 trace, and prefix factor complexity through length 32. The executable returned `PASS`. This supports only those finite predicates.

# Survivors

ZERO_SURVIVOR_BRANCH: VALID — `NO_GO_MATHEMATICAL`.

No card passed soundness, obstruction, measurable-advantage, bridge, and fixed-target gates together. A stopped for missing image rigidity; B for unbounded state/no ranking; C for missing positive image; D for phase/prefix loss; E for missing decoder.

Ordinary zero-survivor failure must produce a fresh sibling-route transition from the decisive cut. It is not a pause condition and it is not a compiler, verifier, auditor, or readiness handoff.

# Bridge Status

## Candidate bridge lemmas

- `BL-AE-R01-01` (imported externally audited local contract): exact terminal-aware cylinders and diagonal stabilization characterize positive-integer image only when all-stage nonterminality is a separate conjunct.
- `BL-AE-R01-02` (candidate-complete author derivation):
  `2^(a_j-1)(2c_(j+1)+1)=3c_j+2`,
  `L_(j+1)=L_j+(U_(j+1)-U_j)+1-a_j`.
  Thus the every-prefix budget is exactly `L_j>=0`.
- `BL-AE-R01-03` (candidate-complete obstruction): `a_j=2` iff `j+1` is a power of two at least four, otherwise `a_j=1`, is aperiodic, has `E_j=max(0,floor(log2 j)-1)`, and obeys the pointwise budget.

## Candidate objects/tools

Candidate carry-slack state: correctness obligations are the two recurrences; the theorem-connection obligation is to force eventual periodicity or finite budget failure from every infinite nonterminal path with `L_j>=0`. Only correctness is candidate-complete.

Candidate image-rigidity language: cylinder stabilization plus all-stage nonterminality captures one fixed positive image at imported narrow scope. Its connection to eventual periodicity or budget failure remains open.

Candidate decoder-preserving quotient: must provide coverage, transition soundness, terminal semantics, and recovery of the same fixed start. No such object survived.

## Frozen DAG and decisive cuts

The machine-readable DAG is in `research_product.json`. The decisive open cut is `CUT-AE-R01-IMAGE-RIGIDITY`: derive from one fixed positive start, exact carry recurrence, all-stage nonterminality, and nonnegative slack that the valuation word is eventually periodic or the budget fails at some finite prefix.

`OBL-N8-R01-APERIODIC-IMAGE`, periodic exclusion, N8, N4/N2/N3, F1-X, F1, F0, and R remain open.

## Computation/certificate and TCB

No machine certificate is essential and nothing is sent to the compiler. TCB for this packet: frozen source bytes, SHA-256 binding, exact integer algebra for displayed recurrences, and imported audit reports only at exact narrow scope. Non-TCB: agent agreement, finite scans as universal evidence, schema acceptance as mathematics, and generated prose.

# Limitations and Nonclaims

Calibrated conclusion: candidate carry/slack identities and a structured abstract aperiodic budget-compatible word expose positive fixed-start image rigidity as the missing mechanism. Budget-only, compactness-only, terminal-mask-free, block-average, and decoder-free quotient routes are stopped. The target and every downstream node remain open.

Handoff: next owner is the autonomous controller (`collatzproof`, skill `collatz-autonomous-proof-loop`). Classify this packet as `NO_GO_MATHEMATICAL` and create a versioned sibling discovery prompt centered on `CUT-AE-R01-IMAGE-RIGIDITY`. Its novelty predicate must require positive ordinary-integer image membership together with exact unbounded carry/slack dynamics and forbid mere cylinder compactness, budget/complexity, renewal-average, or decoder-free finite-quotient restatements. User action is not required.

NO_MATHEMATICAL_CORRECTNESS_CLAIM

No proof of aperiodic image exclusion, N8, F1-X, F1, F0, R, or the Collatz conjecture is claimed. No machine compilation, finite scan, agent agreement, or package validator is mathematical evidence for the open cut. The five-card tournament is not claimed exhaustive.
