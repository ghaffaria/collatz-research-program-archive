# P3 all-`p` theorem-advantage audit

```text
review_id: P3-JOINT-CYCLE-GATE-v1-20260821T155703Z
role: fresh all-p theorem-advantage reviewer
pinned_P1_manifest_sha256: 11fcc0b0561d16eb1f708d1d15f1f776f08e0c2812f05cb79fee09d25705f04b
manifest_integrity: PASS (manifest and every admitted P1 file matched pinned size/SHA-256)
map: S_ODD(u)=(3u+1)/2^v2(3u+1), positive odd integers, terminal 1 excluded
selection: KILL-CANDIDATES
recommendation: kill
P4_authority: none
peer_reports_seen: false
```

## Bottom line

No candidate satisfies every promotion gate. Candidate A's own exact falsifier replays. Candidate B is definitionally relaxed relative to exact return, but its proposed crossing/residue bridge is neither sufficiently quantified nor logically sufficient, as written, to imply emptiness of the frozen `VC3` witness class. Candidate C is also definitionally relaxed, but its proposed two-block delayed-descent lemma is exactly the logical expansion of `THM-C-RR-v1`, not a separate theorem or mechanism; it is a restricted, quantitatively bounded first-descent demand on the same full `2p` orbit data.

Thus B and C are uniform in `p` only at the level of writing `forall p`. Neither supplies a materially simpler, sufficiently small, freeze-ready all-`p` theorem obligation. Finite negative searches and correlated agent judgments do not close that deficit. Preserve `E3P-ALL-UNBOUNDED-PERIODS-v1`, `E3A-FIXED-POSITIVE-APERIODIC-ESCAPE-v1`, and the Collatz root as `OPEN`.

## Findings ordered by severity

| Severity | Candidate/location | Claim | Failure or evidence | Impact | Disposition |
|---|---|---|---|---|---|
| `P0` | B, `CANDIDATE_B_VALUATION_CLOSURE.md:84-101` | `OBL-B-CROSSING-RESIDUE` is a concrete uniform bridge to `THM-B-VC3-EMPTY`. | The bridge never orders or binds `tau` relative to endpoint `p`, never specifies the interval for “descent/early repeat,” and does not state the exact hypotheses needed to negate `VC3`. If endpoint repetition counts, every genuine period-`p` cycle satisfies the bridge through `z_p=m`, so the bridge is compatible with a `VC3` witness and cannot prove emptiness. If “early” means strictly before `p`, that restriction is unstated and mostly duplicates source distinctness. | The proposed P4 obligation does not imply the candidate theorem as frozen. Promotion gate 6 fails before any proof attempt. | `incomplete`; kill frozen B. |
| `P0` | C, `CANDIDATE_C_RECONSTRUCTION_RELAXATION.md:13-58,100-109` | The two-block delayed-descent lemma is a smaller theorem distinct from predicate emptiness. | Let `H(p,m)` be the exact first-block hypotheses (one orbit, minimum, distinct sources, primitive first word, `2^A>3^p`) and let `D(p,m)` mean `y_j>=m` for every `p<j<=2p`. The frozen definition is `R_C(p,m) iff H(p,m) and D(p,m)`. The proposed lemma is `H(p,m) => not D(p,m)`. Universally quantified, this is exactly `not R_C(p,m)`, i.e. `THM-C-RR-v1`, by propositional logic. It additionally demands descent below the original start within the next `p` steps. | No separate elimination bridge or theorem advantage exists; the original difficulty was moved into a renamed, restricted bounded-first-descent sentence. Promotion gates 5 and 6 fail. | `incomplete`; kill frozen C. |
| `P0` | A, `CANDIDATE_A_ORDERED_JOINT_SURVIVOR.md:118-135` | `A-EMPTY`: `OJS-BCR(p)` is empty for every `p>=2`. | Independent exact replay gives `27 -> 41 -> 31 -> 47 -> 71`. For `p=2`, sources `(27,41)` are distinct with minimum `27`, endpoint `31` satisfies `27<=31<41`, and the required depth-two continuations from `27`, `41`, and `31` remain at least `27`; no tested state is terminal. Hence `(27,41) in OJS-BCR(2)` and `31!=27`. | The all-`p` emptiness theorem is false. The selection rule mandates elimination. | `refuted`; kill A. |
| `P1` | B, `CANDIDATE_B_VALUATION_CLOSURE.md:22-42,84-101` | The proposed obligation uses materially smaller data than E3P. | `VC3` still retains one exact length-`p` integer orbit, the full ordered valuation word and all partial sums, distinct/minimum/primitive conditions, synchronized Route E, `d>0`, and endpoint congruence. The bridge's prose still invokes the primitive, distinct, minimum-preserving exact segment; the statement “only a sign crossing and one endpoint residue” omits those retained dependencies. Moreover, modulo the final transition, `z_p congruent (-1)^{b_{p-1}} (mod 3)`, so `z_p congruent m (mod 3)` is only a last-valuation-parity constraint relative to `m`, not a demonstrated closure mechanism. | Dropping `d|B_p` and exact return enlarges the witness class, but no invariant, monotonicity, induction, or smaller state space is supplied to eliminate the enlargement. The theorem-advantage claim is unsupported. | `incomplete`; no P4 freeze. |
| `P1` | C, `CANDIDATE_C_RECONSTRUCTION_RELAXATION.md:21-58,98-111` | Cheap falsifiability demonstrates simpler proof structure. | A falsifier is cheap to check, but verification cost is not proof cost. C retains an exact `2p`-transition orbit segment—more transition data than the period-`p` canonical core—and replaces equality at `p` by non-descent through `2p`. Its bridge is exactly witness emptiness, and its bounded author-side regression cannot establish a universal implication. | Non-target-equivalence by definition and cheap finite checking do not satisfy the theorem-advantage gate. | `incomplete`; no P4 freeze. |
| `P2` | B, `CANDIDATE_B_VALUATION_CLOSURE.md:22-32,84-97` | All definitions are total and the bridge is sufficiently specified for one obligation. | The witness imports `C_{m,p}` and `Q_{m,p}(p)` without defining them in the candidate statement, “displayed rotation uniquely minimum-normalized” has no separate formal predicate, and the bridge leaves `tau`, `p`, and the repeat/descent interval unbound. The witness quantifiers themselves are ordered uniformly, but the elimination theorem is not frozen at comparable precision. | Even apart from the logical failure above, the artifact is not compilation-ready as a single exact theorem obligation. | `new-bridge-required`, not a local wording fix within this frozen review. |

## Normalized target and implication burden

For the terminalized odd-only map

```text
S_ODD(u)=(3u+1)/2^v2(3u+1),  u positive odd,
```

the target objects are positive nonterminal primitive minimum-normalized cycles of arbitrary minimal period `p`. Each admissible predicate must satisfy

```text
for every p and every target period-p cycle C,
there exists a witness W(C),
```

and promotion additionally requires a separate theorem, uniform in `p`, that eliminates every witness using materially less data/structure than the exact cycle core. Merely asserting `forall p: witness-class(p) is empty` meets the quantifier syntax but does not demonstrate theorem advantage.

All three cycle-to-witness maps are forward projections of a supplied canonical cycle. A and B use its first period; C copies it through two periods. Subject to the accepted Route-E necessity imported by the brief, coverage is supported for all three. This is not the failing gate.

## Candidate-by-candidate gate matrix

| Promotion gate | A — `CA-OJS-BCR-v1` | B — `CAND-B-VC3-v1` | C — `C-RR-TWO-BLOCK-POSITIVE-DEFECT-v1` |
|---|---|---|---|
| Total definition / ordered quantifiers | Pass for the predicate; `p>=2` is adequate because the only positive odd fixed point is terminal 1. | Partial fail: witness quantifiers are uniform, but Route-E symbols are imported and the bridge is not exactly quantified. | Pass: exact existential `2p` witness under `forall p>=2, forall odd m>=3`. |
| Every real target cycle maps to witness | Pass by unique-minimum rotation and exact orbit extraction. | Pass in the frozen Route-E context by exact extraction; exact closure gives `d>0` and residue closure. | Pass by listing the target cycle twice. |
| At least three genuinely joint fields | Pass: order, common orbit, distinct/minimum sources, synchronized `L=p`. | Pass: exact order/word/partial sums, common orbit, minimum/distinctness, `L=p`, sign and residue. | Pass: exact `2p` order, word/partial sums, common orbit, minimum/distinctness, sign. |
| Strict strengthening over Route D/E | Pass. Exact replay confirms the reported `(17,31)` Route-E product and endpoint rejection. | Pass. Exact replay confirms the reported `(17,27)` Route-E product; its actual first word has `A_17=23<27`, so B rejects it. | Pass by the same exact `(17,27)` Route-E object and `d<0`. |
| Exact-cycle data discarded | Closure, `d>0`, divisibility, primitive return. | Exact closure, `dm=B_p`, `d|B_p`, endpoint identity. | Zero defect, closure, divisibility, return, block repetition. |
| Non-target-equivalent by definition | Pass, but emptiness is strictly stronger and false. | Pass only syntactically; extensional relation remains open. | Pass only syntactically; emptiness excludes a broader finite-segment class. |
| Separate materially simpler elimination theorem | Fail: proposed theorem is refuted. | Fail: bridge is under-specified, does not imply emptiness as written, and retains essentially the same exact segment data. | Fail: delayed descent is logically identical to witness emptiness and is a bounded first-descent demand. |
| Exact cheap falsifier / consequence | `p=2`, `(27,41)` exactly refutes emptiness. | Endpoint residue reduces to the cheap necessary condition `m congruent (-1)^{b_{p-1}} (mod 3)`; a full nonreturn `VC3` witness remains open. | One `2p` orbit segment falsifies it, but this is only cheap checking, not a proof mechanism. |
| Uniform all-`p` mechanism | Fail: uniform statement false. | Fail: `forall p` is written, but no sufficient uniform theorem is specified. | Fail: uniform statement is only a renaming of `THM-C-RR-v1`. |
| Accepted shallow/Mersenne/lift obstructions | Joint exact-orbit construction avoids the exact shallow-factorwise class, but its own counterexample is decisive. | Does not collapse to the killed factorwise class; pure Mersenne prefixes fail `d>0`. Landing-family control remains open, and `L=p` merely restores the unbounded quantifier. | Same shallow/lift avoidance; pure Mersenne prefixes fail `d>0`. Landing overhead is explicitly open, and the requested delayed descent is unproved. |
| Terminal semantics / fixed start / necessary vs sufficient | Pass syntactically; false positive demonstrates necessary-only status. | Pass for the witness; bridge's repeat alternative breaks the claimed implication. | Pass for the witness; necessary-only status is explicit. |
| No reliance on finite negative search or agent agreement | A is killed by positive exact falsification. | Fail as a promotion case: the only supplied support beyond the definition is a bounded negative search, expressly non-probative. | Fail as a promotion case: the only supplied support beyond the restatement is bounded negative regression, expressly non-probative. |
| Promotion result | `KILL` | `KILL` | `KILL` |

## A/B/C comparison without hybridization

A loses the most cycle arithmetic and gains an order-cell condition, but the resulting relaxed class contains an explicit small noncycle witness. B retains more of the canonical core than A and adds a weak mod-3 endpoint fragment; this avoids A's displayed falsifier class but supplies no valid bridge from a first crossing to witness emptiness. C removes closure while extending the exact orbit window to `2p`; its purported advantage is not a new lemma at all, because the delayed-descent statement is the exact negation of the second-block non-descent clause.

No hybrid is considered. Adding endpoint nonrepetition or binding `tau=p` to B, or weakening/restructuring C's descent demand, would define a new candidate and require a fresh frozen design/gate. Those repairs are outside this review.

## Strongest supported classification

- **A:** `refuted` as an emptiness theorem. A valid local result survives: it is a genuinely joint necessary filter that strictly strengthens Route E and has a concrete noncycle witness showing non-sufficiency.
- **B:** `incomplete`. A definitionally relaxed joint witness and an exact strictness example survive, but the claimed all-`p` bridge is not a sufficient or fully specified theorem and its material simplicity is not demonstrated.
- **C:** `incomplete`. Coverage, jointness, and strictness survive, but the all-`p` obligation is exactly predicate emptiness recast as bounded first descent; no independent mechanism survives.
- **Tournament:** `KILL-CANDIDATES`. No candidate is freeze-ready, and there is no admissible P4 obligation from this set.

## Recommendation

`kill` all three frozen candidates. Do not promote, freeze, synthesize, or launch P4 from A, B, or C. Any future route must provide, before promotion, an exactly quantified lemma whose conclusion genuinely implies relaxed-witness emptiness, whose hypotheses omit a material part of the candidate's exact orbit/core data, and whose proof attack is more than the emptiness assertion or first descent rewritten. E3P, E3A, and the root remain `OPEN`.

## Independence and limits

I read the complete P3 review brief, its input manifest, the pinned P1 manifest, and every file admitted by that P1 manifest. I did not inspect any peer P3 review output and did not communicate with any other reviewer. Exact computation was limited to replaying the displayed A falsifier and the reported A/B/C strictness arithmetic; no absence-of-counterexample inference is used. This is a scoped theorem-advantage gate, not a proof or disproof of E3P, E3A, or Collatz.
