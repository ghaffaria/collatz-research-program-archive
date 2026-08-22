# P3 target-equivalence audit — joint-cycle predicate gate

```text
review_id: P3-JOINT-CYCLE-GATE-v1-20260821T155703Z
role: statement / target-equivalence reviewer
decision: KILL-CANDIDATES
promotion_count: 0
P4_authority: none
E3P: OPEN
E3A: OPEN
root: OPEN
peer_reports_seen: false
```

The pinned P1 manifest has SHA-256
`11fcc0b0561d16eb1f708d1d15f1f776f08e0c2812f05cb79fee09d25705f04b`;
all 12 files admitted by it matched both their recorded sizes and hashes. The
pinned accepted-no-go manifest has SHA-256
`3daf4d23dd75edb740754d8a343d4041d50a7d3ba82a56da6d6b64b8df4032b4`;
its five admitted files also matched. No peer P3 output was inspected.

## Answer-first decision

Promote none. Candidate A's proposed emptiness theorem is exactly refuted.
Candidate B has a mostly coherent relaxed predicate, but its purported all-`p`
bridge is not a sufficiently specified theorem and, under either natural
formalization, is either a stronger unsupported assertion or a restatement of
predicate emptiness. Candidate C's delayed-descent “bridge” is exactly the
universal negation of its witness predicate, not a separate smaller bridge or a
proof mechanism. B and C establish definitional nonidentity with the canonical
cycle core, but do not establish extensional non-equivalence or a materially
simpler all-period elimination route. Thus no candidate satisfies every
promotion gate.

## Findings ordered by severity

| Severity | Location | Claim | Failure or evidence | Impact | Classification |
|---|---|---|---|---|---|
| `P0` | `CANDIDATE_A_ORDERED_JOINT_SURVIVOR.md:118-135` | `A-EMPTY`: `OJS-BCR(p)` is empty for every `p>=2` | Exact replay gives `27 -> 41 -> 31 -> 47 -> 71`. For `(m_0,m_1)=(27,41)`, endpoint `m_2=31` satisfies `27<=31<41`; every required depth-two continuation stays at least `27`, all tested values exceed `1`, and `31!=27`. | The proposed all-`p` elimination theorem is false. | `refuted`; `kill` |
| `P0` | `CANDIDATE_C_RECONSTRUCTION_RELAXATION.md:100-109` versus `:13-58` | The two-block delayed-descent lemma is an independent, simpler elimination bridge. | For fixed `(p,m)`, the exact orbit and valuations are deterministic. `R_C(p,m)` is precisely the first-block hypotheses together with absence of a descent on `p<j<=2p`. The displayed lemma asserts those hypotheses imply such a descent. Universally quantified, it is exactly `THM-C-RR-v1`, i.e. `forall p,m, not R_C(p,m)`. | The difficulty is renamed, not bridged. “Finite-window” and cheap one-witness falsifiability do not supply a proof mechanism. | `incomplete`; `new-bridge-required`; `kill` |
| `P0` | `CANDIDATE_B_VALUATION_CLOSURE.md:84-101` | `OBL-B-CROSSING-RESIDUE` is a concrete all-`p` theorem materially simpler than E3P. | The obligation does not quantify `p,m,b,tau`, define the index range of “descent/early repeat,” say whether primitivity belongs to the full word or the prefix through `tau`, or state whether Route-E clause 4 is an antecedent. If all `VC3` antecedents are intended, it is just `THM-B-VC3-EMPTY` in prose. If clause 4 is omitted, it is a strictly stronger theorem about a larger class, with no supplied mechanism. | It is not freeze-ready as one P4 obligation and does not pass the selection rule. | `not-a-formal-claim` as bridge; `new-bridge-required`; `kill` in this gate |
| `P1` | Candidate B `:30-32,84-99`; Candidate C `:51-58,130-147` | Removing exact return establishes a useful non-target-equivalent route. | It establishes definitional nonidentity only. Neither B nor C supplies a noncycle witness, a converse-separation theorem, or any proof that the relaxed class is extensionally broader than canonical cycles. Their own bounded negative searches cannot resolve that question. | Extensional target-equivalence remains open; relaxation alone earns no promotion. | `incomplete` |
| `P1` | Candidate B `:30-32` | The modulus-3 condition is a substantial closure fragment. | From the last exact transition, `1 = 2^{b_{p-1}}z_p (mod 3)`, so `z_p = (-1)^{b_{p-1}} (mod 3)`. Hence clause 6 reduces to the local condition `m = (-1)^{b_{p-1}} (mod 3)`. It retains no information from earlier partial sums. | Any elimination must create a new global theorem connecting the first crossing/minimum constraints to this last-letter parity; none is supplied. | `valid-local-result` only for the congruence reduction |
| `P2` | Candidate C `:13-21,60-64` | Coverage is stated for the full `p>=1` target. | `R_C` is defined only for `p>=2`, while the frozen target says `p>=1`. The omitted case is harmless but unstated: a positive odd fixed point satisfies `(2^a-3)m=1`, whose only solution is `m=1,a=2`, excluded as terminal. | Coverage is mathematically recoverable, but the submitted statement is not fully scope-complete on its face. | `local-fix`; not used to rescue promotion |

## Normalized target and quantifiers

The map is the terminalized odd-only map

```text
S_ODD(u)=(3u+1)/2^v2(3u+1)
```

on positive odd integers, with `1` terminal. The periodic target is

```text
for every integer p>=1,
there is no positive nonterminal primitive minimum-normalized
S_ODD cycle of minimal period p.
```

A candidate requires two distinct implications with unchanged period
quantifiers:

```text
forall p, forall real period-p cycles C, exists witness w: P(p,w),
forall p, forall witnesses w: not P(p,w).
```

The first is coverage. The second must be supported by a genuinely smaller
theorem/mechanism; merely writing it as a universal “crossing” or “delayed
descent” sentence does not reduce the obligation.

## Candidate-by-candidate gate matrix

| Gate | A — `CA-OJS-BCR-v1` | B — `CAND-B-VC3-v1` | C — `C-RR-TWO-BLOCK-POSITIVE-DEFECT-v1` |
|---|---|---|---|
| Total predicate / ordered quantifiers | `PASS`; `p=1` is explicitly discharged | Predicate largely `PASS`; bridge `FAIL` for missing quantifiers and cases | `PASS_WITH_LOCAL_GAP`; `p=1` exclusion is omitted but elementary |
| Every real nonterminal primitive cycle maps to a witness | `PASS`, by minimum rotation and periodic continuation | `PASS`, using exact closure plus accepted Route-E necessity | `PASS`, by two-block repetition; the vacuous `p=1` case needs the fixed-point lemma above |
| At least three genuinely joint fields | `PASS`: actual order, exact transitions/valuations, distinct minimum sources, synchronized continuations | `PASS`: actual order, valuation word/partial sums, minimum/distinctness, sign, endpoint residue | `PASS`: actual `2p` segment, valuations/partial sums, minimum/distinctness, sign |
| Strict advantage over Route D/E | `PASS` under the brief's rejection criterion, not as set inclusion. Exact replay confirms `(17,31)` passes Route E and fails bottom-cell re-entry (`m_17=251`, second source `47`). | `PASS`; exact replay confirms `(17,27)` passes Route E but has `A_17=23<alpha_17=27` and fails VC3. | `PASS`; `R_C subset K_p` follows from the `2p` survival window and telescoping product; `(17,27)` witnesses strictness. |
| Exact-cycle data genuinely removed | `PASS`: closure, `d>0`, divisibility, primitive return | `PASS`: exact closure and full divisibility | `PASS`: zero defect, closure, divisibility, repetition, primitive return |
| Definitionally identical to E3P | `NO`; explicit noncycle witness proves genuine overcoverage | `NO`; return is relaxed | `NO`; return is relaxed |
| Extensionally equivalent risk | Eliminated by explicit noncycle witness, but emptiness is already false | `OPEN`; no noncycle VC3 witness or separation theorem | `OPEN`; no noncycle `R_C` witness or separation theorem |
| Concrete, smaller all-`p` bridge | `FAIL`; displayed theorem is refuted | `FAIL`; bridge is underspecified and either stronger than needed or a restatement | `FAIL`; delayed-descent lemma is exactly predicate emptiness |
| Uniform all-`p` proof route | `FAIL`; only the false theorem is uniform | `FAIL`; syntactic all-`p` quantification without a closed mechanism | `FAIL`; syntactic all-`p` quantification without a separate mechanism |
| Promotion recommendation | `kill` | `rework` as future theorem design, but `kill` in this frozen gate | `kill` |

## Information loss and target-equivalence assessment

All three coverage maps consume an already complete real cycle and project it
forward. Coverage is therefore easy because the full target object is supplied;
none reconstructs a cycle from weaker data.

- A drops return arithmetic so aggressively that an actual nonreturning orbit
  segment survives. This proves non-equivalence but also refutes the proposed
  stronger emptiness theorem.
- B keeps a full exact `p`-step segment, cumulative valuations, Route-E
  membership, `d>0`, and one endpoint residue, while dropping equality and
  divisibility. This is definitionally weaker data than a canonical cycle, but
  its mod-3 fragment collapses to a last-valuation parity condition. No global
  crossing-to-parity theorem is supplied.
- C keeps an exact `2p`-step segment and replaces return by a no-descent window.
  Its proposed elimination statement is simply that every eligible first block
  must violate that no-descent window; this is the exact negation of the
  predicate.

Thus B and C are not rejected because they preserve too much exact-cycle data.
They are rejected because the lost data do not expose a demonstrated smaller
elimination mechanism. A stronger statement with fewer symbols is not thereby
an easier theorem.

## Mandatory obstruction suite

| Test | Audit result |
|---|---|
| Accepted shallow factorwise no-go | None of A/B/C lies in the killed exact subclass: each uses one actual ordered orbit and depth growing with `p`. This avoids that no-go's scope but provides no positive evidence. |
| Mersenne / valuation-one families | Pure long valuation-one prefixes fail A's re-entry and B/C's supercritical sign. For B and C, landing-prefix overhead remains an open uniform issue; rejection of the pure family is not an all-`p` mechanism. |
| All-lift failure | Avoided by all three because witnesses use actual integers and exact transitions, not representative-only quotient edges. |
| Fixed-depth obstruction | Avoided syntactically through `L=p` or a `2p` window; the price is restoration of the unbounded-period quantifier. |
| Primitive/minimum semantics | Adequate for real cycles. For B/C, the fact that a proper-power valuation word on a minimal cycle would force a shorter return is valid but only supports coverage. |
| Exact return/divisibility | Deliberately removed in all three. A shows the resulting false positive explicitly; B/C do not turn the removal into a proved advantage. |
| Terminalized semantics | Adequate: witnesses require states at least an odd `m>=3`; A explicitly excludes terminal continuations. |
| Changing starts | Avoided inside each witness. No candidate changes its start with depth. |
| Necessary versus sufficient | Correctly distinguished in the candidate prose; P3 does not upgrade necessary predicates to cycle characterizations. |
| Finite negative searches / agent agreement | No universal weight. The author-side negative scans for B/C and operational role separation do not close any gate. |

## Strongest supported classification

- A supplies a valid local coverage predicate and an exact Route-E separation,
  but `A-EMPTY` is `refuted` by `(27,41)`.
- B supplies a valid local predicate definition, coverage map, and exact strict
  Route-E separation. Its universal elimination theorem is `incomplete`; its
  named bridge is presently `not-a-formal-claim`.
- C supplies a valid local predicate definition, coverage map (with the small
  unstated `p=1` discharge), and exact strict Route-E separation. Its universal
  elimination theorem is `incomplete`, and its bridge is a restatement rather
  than an independent implication.

No result excludes any nonterminal cycle. No result addresses nonperiodic
escape. The periodic node `E3P`, the separate aperiodic node `E3A`, and the raw
Collatz root therefore remain `OPEN`.

## Recommendation

`KILL-CANDIDATES`. Do not emit a freeze-ready packet and do not authorize P4.
Candidate B may motivate a future fresh P1 formulation only after its bridge is
made fully quantified and shown to be neither predicate emptiness restated nor
a stronger unstructured universal claim. That possible future rework is not a
survivor in this frozen gate.

Independence declaration: `peer_reports_seen:false`; no peer reviewer output was
read and no reviewer communication occurred. Exact computation was used only
to replay the displayed finite falsifier and strictness examples.
