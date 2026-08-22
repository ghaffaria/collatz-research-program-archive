# Scope

Package outcome proposed from frozen bytes: `P1_DISCOVERY_SEPARATOR_SURVIVOR`.

All new mathematics is tagged `OBS`, `ANA`, `HYP`, `DEF-C`, `LEM-C`, `OBL`, `OBSX`, or author-side `REF`. The fixed P7 labels are imported only with their exact artifact identities and local scopes. This transition has discovery and falsification authority only.

## 1. Target lock and negation

Target ID/version: `P01/F1-X/n8-r01-periodic-divisibility-triage/r01`.

Raw map convention:

```text
C(n)=n/2  when n is even,
C(n)=3n+1 when n is odd.
```

For a positive word `w=(b_0,...,b_(p-1))`, `p>=1`, every `b_i>=1`, define

```text
A_0=0,
A_i=sum_(h<i)b_h,
A=A_p,
B_0=0,
B_(i+1)=3B_i+2^A_i,
B=B_p,
d=2^A-3^p,
x=B/d.
```

Exact selected obligation:

```text
OBL-N8-R01-PERIODIC-DIVISIBILITY:
There is no such word of arbitrary unbounded length p for which
  d>0;
  x is an odd integer greater than 1;
  x realizes the ordered valuations b_0,...,b_(p-1) exactly;
  all represented odd states are greater than 1;
  the block returns exactly to x; and
  3^p*2^A<=10^p.
```

The order of the word and the recurrence for `B_i` are frozen. Divisibility, positivity, exact realization, nonterminality, return, and the block inequality begin as separate predicates. The sibling `OBL-N8-R01-APERIODIC-IMAGE` is not attacked.

Negation/counterexample schema: one finite positive ordered word at any length `p>=1` satisfies every displayed predicate. A bounded absence through any horizon does not negate this schema.

Acceptance standard for this discovery transition: three to six nonduplicate representations, the eight mandatory hostile slots, zero to two candidate survivors, explicit translation losses, and a frozen obligation DAG. No author-side output may assign an audit verdict.

## 2. Morphology diagnosis

- Quantifiers: universal exclusion over an unbounded disjoint union of finite word spaces; the negation is existential in `p` and `w`.
- Scale: every fixed word is finite and exact, but no period bound or finite reduction is available.
- Dynamics: deterministic odd-only transitions are encoded by an ordered affine word; cyclic rotation changes the distinguished start and `B` even though `A,p,d` stay fixed.
- Algebraic shape: an affine semigroup word has fixed point `B/(2^A-3^p)`; divisibility is coupled to ordered prefix offsets.
- Termination/terminality: the terminal fixed point `1` and nontrivial positive cycles must remain distinct.
- Symmetry: word repetition and cyclic rotation are genuine redundancies only after exact descent/lifting statements are supplied.
- Analytic shape: a returning block has an exact reciprocal product identity; logarithms expose a linear form but do not give an unbounded-period exclusion by themselves.
- Computability: fixed `(p,w)` predicates are decidable by exact arithmetic, but the family over all `p` is not finitely reduced.
- Certificate boundary: bounded enumeration is falsification/regression only. No finite certificate theorem or machine-ready finite obligation is supplied.

Bridge deficit at launch: exclude every exact positive nonterminal returning word over unbounded `p` without assuming a cycle theorem, a period bound, a reverse A2 decoder, or all-rotation prefix subcriticality.

## 3. Initial obligation DAG

```text
A2/BL-N8-R01-02                         [imported AUDIT_PASS, forward compiler only]
OBL-N8-R01-PERIODIC-DIVISIBILITY       [open selected node]
OBL-N8-R01-APERIODIC-IMAGE              [open sibling, not attacked]
A2 AND both exclusions => N8            [imported AUDIT_PASS conditional edge only]
N7 AND N8 AND N4 => N1                  [conditional; N8,N4 open]
N1 AND N2 AND N3 AND N4 => F1-X         [open/unaudited dependencies]
F1-X, F1, F0, R                         [open]
```

The decisive discovery cut inside the selected node is initially the full tuple exclusion itself.

## 4. First obstruction: the block budget is redundant on a nontrivial positive exact cycle

`OBS-PD-R01-CYCLE-PRODUCT`: if the displayed word is realized by positive odd states `m_0,...,m_(p-1)` and returns, then

```text
2^b_i m_(i+1)=3m_i+1=3m_i(1+1/(3m_i)).
```

Multiplication around the cycle and cancellation of the positive state product give

```text
2^A=3^p product_(i<p)(1+1/(3m_i)).
```

If every state is nonterminal, then every positive odd `m_i>=3`, hence

```text
1+1/(3m_i) <= 10/9
```

and therefore

```text
3^p*2^A <= 9^p*(10/9)^p = 10^p.
```

Equality would require every `m_i=3`, while the exact odd-only successor of `3` is `5`; thus a nontrivial exact cycle actually gives a strict block inequality. This is an obstruction to every route that treats the A2 block budget as extra exclusion power after exact positive return has already been imposed. It does not exclude a nontrivial cycle.

Fixed boundary throughout:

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

# Representations

## 5. Duplicate-family test and historical analogy

Candidates were compared by `(admissible object, encoding image, transition relation, observable, promised lemma, bridge obligation, falsifier)`. The affine normal form is not counted again as a graph, grammar, or residue picture. Prime-order sieving differs because its observable is factorwise multiplicative order. The reciprocal-product route differs because its proposed observable is the real linear form `A log 2-p log 3`.

`ANA-PD-R01-01`: the primitive/minimum normalization resembles the minimal-counterexample and symmetry-reduction operator: remove repeated traversals, choose a canonical representative, and force a local constraint at the minimum. Anti-analogy: there is no finite unavoidable family, reducibility theorem, Euler-type charge, or period bound. Canonicalization is not exclusion.

## 6. Tournament table

| Representation | Semantic gate | Obstruction gate | Exact advantage | Decisive deficit | Decision |
|---|---|---|---|---|---|
| `R01-ARITHMETIC-CYCLE-NORMAL-FORM` | Candidate derivations retain ordered words, positive denominator, divisibility, exact state reconstruction, terminal scope, return, and unbounded `p`. | Survives all eight slots because bare `d|B` is never promoted and rotations are transformed explicitly. | Candidate exact collapse from the full tuple to `d>0, d|B, B>d`, followed by primitive descent and unique minimum rotation with `b_0=1` and strict prefix-minimum inequalities. | Universal emptiness of the canonical arithmetic core remains open and may retain the full nontrivial-cycle difficulty. | One `LEM-C` survivor for independent symbolic audit. |
| `R01-CYCLOTOMIC-ORDER-SIEVE` | Keeps `d` and ordered `B` factorwise. | Terminal all-two words give unbounded divisibility examples; varying prime factors and unbounded `p` defeat a fixed-modulus closure. | `gcd(d,6)=1` and every prime factor obeys an order relation. | No theorem forces `B` nonzero modulo some divisor of `d` for every unbounded ordered word. | `REF`: strict universal advantage absent. |
| `R01-RECIPROCAL-PRODUCT-LINEAR-FORM` | Exact on a genuine positive cycle and preserves the minimum state. | The block budget becomes automatic rather than contradictory; no all-prefix strengthening is valid. | Exact identity `A log 2-p log 3=sum log(1+1/(3m_i))` and bounds by the minimum/maximum state. | An explicit lower bound for the linear form plus an independent incompatible bound on the minimum is missing; no frozen imported theorem supplies it. | `REF`: quantitative exclusion mechanism absent. |

Exactly one of three nonduplicate representations survives. It is a candidate normalization/reduction, not an exclusion result.

## 7. Translation cards

### 7.1 `R01-ARITHMETIC-CYCLE-NORMAL-FORM`

Source object and domain: every full tuple in the negation schema, with arbitrary `p>=1` and the original ordered positive word.

Target object and codomain: a primitive positive word, rotated to the unique least reconstructed state, with block data `(p,w,A,B,d)`, arithmetic core

```text
d>0, d|B, B>d,
```

and strict minimum-envelope inequalities

```text
3^j B+B_j d > 2^A_j B   for 1<=j<p.
```

Encoding: first derive exact arithmetic roundtrip; if the word is a proper power, descend to its primitive root; then rotate to the unique minimum state. The rotated offset is recorded rather than identified with the old `B`.

Decoder/lift: set `x=B/d`, reconstruct

```text
m_j=(3^j x+B_j)/2^A_j,
```

then use the roundtrip lemma. Lift a rotation by its recorded index and lift primitive descent by repeating the root word.

Information preserved: period remains finite but unbounded; ordered valuations after the chosen rotation; positive denominator; nontrivial positive integer start; every exact state; nonterminality; return; and the block inequality as a derived predicate.

Information lost: the original distinguished start is replaced by a canonical rotation, and traversal multiplicity is removed. Both losses have explicit finite lifts. No original N8 preperiod or reverse A2 decoder is constructed.

Quantifier movement: existence of any source tuple is mapped to existence of one canonical tuple; conversely any canonical arithmetic core decodes to a source tuple. No bounded `p` is introduced.

Ordered-word preservation: yes up to one recorded cyclic rotation and deletion of a proved proper-power traversal.

Predicate ledger:

```text
positive denominator: retained as d>0
divisibility: retained as d|B
odd integer x>1: candidate-derived from B,d odd and B>d
exact valuations: candidate-derived by prefix integrality and odd successor states
all-stage nonterminality: candidate-derived from x>1 and deterministic exact return
exact return: candidate-derived from d x=B
block inequality: candidate-derived from the reciprocal product and m_i>=3
```

Candidate intermediate theorem and advantage: `BL-PD-R01-04-CANONICAL-EQUIVALENCE` removes separately checked realization/terminal/budget predicates and exact repetition/rotation symmetries, while adding `b_0=1` and strict minimum-envelope inequalities.

Period-unboundedness: retained; `p` is arbitrary and no primitive-period upper bound is asserted.

Primitive/rotation assumptions: none assumed. Both are conclusions of separately stated candidate lemmas.

Exact implication to the selected obligation: emptiness of the canonical core, together with the candidate normalization lemmas, implies `OBL-N8-R01-PERIODIC-DIVISIBILITY`. The canonical core is still open.

Excluded downstream nodes: the aperiodic sibling, N8, N4, N2, N3, F1-X, F1, F0, R, formalization, external review, and root release.

Cheapest decisive falsifier: an exact word with `d>0,d|B,B>d` for which a reconstructed prefix is nonintegral/even, or a proper-power full return that does not descend. No such witness was found in the exact regressions; this is author-side stress, not an audit verdict.

TCB/non-TCB: the symbolic identities use exact integer algebra. Python regressions are non-TCB for the universal candidate. Package hashing and validation are identity evidence only.

Status: `DEF-C/LEM-C` survivor.

### 7.2 `R01-CYCLOTOMIC-ORDER-SIEVE`

Source object: the same ordered positive word and `(A,B,d)`.

Target object: prime-power factors `ell^e|d`, multiplicative-order constraints from `2^A=3^p mod ell^e`, and the ordered sum `B mod ell^e`.

Encoding/decoding: factoring `d` is exact for a fixed word; lifting a factorwise contradiction would exclude that word. There is no uniform decoder from a bounded factor set to all `d`.

Information loss: a fixed set of local moduli loses new prime factors at larger `p`; multiplicative order alone loses the ordered prefix offsets in `B`.

Predicate ledger: `d>0` and `d|B` are visible, but positivity, exact realization, terminality, return, and the block inequality require the arithmetic roundtrip bridge and cannot be inferred from a single congruence.

Candidate theorem requested: every unbounded candidate `d` has a prime-power factor at which its ordered `B` is nonzero. This is merely the universal divisibility exclusion without a new invariant.

Period-unboundedness: no fixed modulus or finite factor list covers it.

Cheapest falsifier: all-two terminal words have `d=B>0` for every `p`, so order constraints alone permit unbounded exact divisibility; all-ones has `d=-B` and defeats positivity-free local compatibility.

Status: author-side `REF` at the strict-advantage gate.

### 7.3 `R01-RECIPROCAL-PRODUCT-LINEAR-FORM`

Source object: a genuine positive returning tuple with reconstructed states.

Target object: the real quantity

```text
Lambda=A log 2-p log 3=sum_(i<p) log(1+1/(3m_i)).
```

Encoding: exact product identity followed by the real logarithm. Decoding does not recover the ordered word or states from `Lambda`.

Information loss: order, divisibility, integrality, individual states, and rotation are lost. Only minimum/maximum bounds remain.

Exact candidate bounds:

```text
0<Lambda<=p log(1+1/(3m_min))<=p/(3m_min).
```

The block inequality gives no extra contradiction because it already follows from `m_min>=3`.

Candidate theorem requested: a fully stated lower bound for `|A log 2-p log 3|` that, together with an independent state/period inequality, contradicts every unbounded `p`. Neither ingredient is supplied in the frozen inputs. Importing an unnamed Diophantine estimate is forbidden.

Cheapest falsifier: any proposed period-independent positive gap is defeated by rational approximations of the logarithmic ratio; any block-budget contradiction is defeated symbolically by the automatic-budget identity.

Status: author-side `REF`; the exact identity is retained as an auxiliary observation.

## 8. Candidate object and two-theorem barrier

`DEF-PD-R01-CANONICAL-ARITHMETIC-CORE`:

A canonical core is a positive primitive word `w` of arbitrary length `p>=2` with its exact ordered recurrence, satisfying

```text
d=2^A-3^p>0,
d|B,
B>d,
3^j B+B_j d > 2^A_j B for every 1<=j<p.
```

The strict prefix inequalities say that `x=B/d` is the unique minimum among reconstructed cycle states. The proposed definition contains no oracle, period bound, future terminal time, no-cycle assumption, or hidden reverse decoder.

Tool-correctness obligations:

1. arithmetic roundtrip from `d>0,d|B,B>d`;
2. product identity and derived block inequality;
3. proper-power descent;
4. rotation formula and existence/uniqueness of the minimum rotation;
5. exact reconstruction and finite lifting of deleted rotation/power data.

Target-connection obligation: canonical-core emptiness implies the selected periodic-divisibility exclusion. This implication remains candidate material until independent review, and canonical-core emptiness itself remains open.

# Falsifiers

## 9. Mandatory hostile suite: exact outcomes

| Slot | Exact result | Route effect |
|---|---|---|
| `TERMINAL-PERIOD` | `w=(2)` gives `A=2,B=1,d=1,x=1`; additionally `3*2^2/10=6/5>1`. | `TRIGGERED` against bare divisibility and any forgotten terminal predicate. The survivor requires `B>d`, so it does not absorb `x>1`. |
| `RATIONAL-NONINTEGER` | `w=(1,1,3)` gives `A=5,B=19,d=5,x=19/5` and full ratio `108/125`. | `TRIGGERED` against real-only and divisibility-free promotion. |
| `ROTATION-ALL-J` | The rotations of `(1,1,3)` have `(B,x)=(19,19/5),(31,31/5),(49,49/5)`. For `(3,1,1)`, prefix ratios are `12/5,36/25,108/125`. | `TRIGGERED` against all-rotation/every-prefix strengthening. The survivor transforms `B` and start explicitly and uses only the full-block inequality. |
| `NEGATIVE-DENOMINATOR` | For `w=(1,...,1)`, `A=p`, `B=3^p-2^p`, `d=2^p-3^p=-B<0`, and `x=-1`; bare `d|B` still holds. | `TRIGGERED` against positivity-free periodic labels, p-adic compatibility, and bare divisibility. |
| `PROPER-POWER-PRIMITIVITY` | `(2,2)` is the repeated terminal word and descends to `(2)`. For a general repeated word `u^q`, the affine fixed point of the `q`th iterate equals the fixed point of `u` because the positive affine slope is not `1`. | `NOT_TRIGGERED` against the candidate primitive-descent lemma after explicit derivation; `TRIGGERED` against primitive reduction without that derivation. |
| `DIVISIBILITY-NOT-ROUNDTRIP` | `d|B` alone permits all-ones with `x=-1` and all-two with `x=1`; neither is an OBL witness. | `TRIGGERED` against bare `d|B`. The survivor adds `d>0,B>d` and separately exposes the candidate prefix-integrality/oddness derivation. |
| `UNBOUNDED-P` | Exact enumeration through `p<=12` covered 228,379 block-subcritical compositions; 159,657 had `d>0`; none had integral `x`. | `TRIGGERED` against finite enumeration as universality. The survivor keeps arbitrary `p`. |
| `TARGET-BOUNDARY` | The candidate lemmas, canonical-core emptiness, selected periodic obligation, aperiodic sibling, N8, N4, N2, N3, F1-X, F1, F0, R, and root release remain separate. | `TRIGGERED` against hidden target edges; no target-reaching status changes. |

All eight primary slots are preserved exactly once in `obstruction_ledger.json`.

## 10. Additional exact regressions, typed as non-universal

`OBS-PD-R01-P12-SCAN`: the exact per-period totals `(subcritical,d>0,integral x,integral x>1)` were

```text
p=1:  (1,0,0,0)
p=2:  (3,0,0,0)
p=3:  (10,6,0,0)
p=4:  (15,0,0,0)
p=5:  (56,35,0,0)
p=6:  (210,126,0,0)
p=7:  (792,462,0,0)
p=8:  (1287,792,0,0)
p=9:  (5005,3003,0,0)
p=10: (19448,16445,0,0)
p=11: (75582,63206,0,0)
p=12: (125970,75582,0,0).
```

This reproduces totals `228379` and `159657`. It supplies no period bound.

`OBS-PD-R01-BARE-DIVISIBILITY-SCAN`: among 11,854,512 positive words with `1<=p<=8` and `p<=A<=4p`, the positive integral fixed-point cases found were exactly the eight all-two words, all with `x=1`; this is bounded falsification only.

`OBS-PD-R01-ROTATION-SCAN`: 30,948 word/rotation positions for lengths `1..6` and entries `1..4` satisfied

```text
B^(i)=(3^i B+B_i d)/2^A_i,
d^(i)=d.
```

For the non-palindromic fixture `(1,1,3)`, the rotated offsets are `19,31,49`, not one unchanged `B`.

`OBS-PD-R01-POWER-SCAN`: 5,456 exact rational proper-power checks satisfied

```text
B_(u^q)/(2^(qA_u)-3^(q|u|))=B_u/(2^A_u-3^|u|)
```

for tested positive words and `2<=q<=5`. The symbolic affine derivation, not this scan, is the candidate basis.

## 11. Candidate lemma derivations and route stops

### `BL-PD-R01-01-ARITHMETIC-ROUNDTRIP` — `LEM-C`, candidate-complete author-side

Assume a positive word with `d>0,d|B,B>d`; put `x=B/d`. Both `B` and `d` are odd, so `x` is an odd integer greater than `1`.

For a prefix `i`, let `D_i` be the affine offset of the suffix from position `i` to `p`. Composition gives

```text
B=3^(p-i)B_i+2^A_i D_i.
```

Hence

```text
3^iB+B_i d
=2^A_i(3^iD_i+B_i 2^(A-A_i)).
```

The left side is divisible by `d`; since `gcd(d,2^A_i)=1`, it is divisible by `d*2^A_i`. Therefore

```text
m_i=(3^iB+B_i d)/(d*2^A_i)
```

is a positive integer for every `i`. The recurrence gives

```text
3m_i+1=2^b_i m_(i+1).
```

If some `m_i` were even, the left side would be odd while the right side is even; therefore every represented state is odd. It follows that `v2(3m_i+1)=b_i`. At `i=p`, `d x=B` gives `m_p=x`, so return is exact. If a represented state were `1`, exact determinism would remain at `1` around the cycle and force `x=1`, contrary to `B>d`. Thus all represented states exceed `1`.

No claim is made from `d|B` alone.

### `BL-PD-R01-02-BUDGET-REDUNDANCY` — `LEM-C`, candidate-complete author-side

Apply the reciprocal product identity in Section 4. Since every state supplied by BL-01 is an odd integer greater than `1`, every state is at least `3`, and the block inequality follows. This derives the budget after exact positive nonterminal return; it does not turn the budget into a cycle exclusion.

### `BL-PD-R01-03-PRIMITIVE-MINIMUM-NORMALIZATION` — `LEM-C`, candidate-complete author-side

If `w=u^q`, let the one-`u` block map be `f(z)=alpha z+beta` with `alpha=3^r/2^C>0`. Unique prime factorization gives `alpha!=1`. From `f^q(x)=x`, the affine iterate identity gives `(alpha^q-1)(x-x_*)=0`, where `x_*` is the unique fixed point of `f`; hence `f(x)=x`. Exact valuations and nonterminal states of `u` are copied from the source traversal. Repeating this descent yields a primitive word.

A primitive exact cycle has distinct states; otherwise determinism supplies a smaller returning subblock and makes the valuation word a proper power. Rotate to its unique minimum state. If the rotated first state is `m`, then the next state is at least `m`, so

```text
2^b_0 <= 3+1/m <4,
```

and therefore `b_0=1`. At the unique maximum, the departing valuation is at least `2`. For every nonfull prefix at the minimum rotation,

```text
3^jB+B_jd > 2^A_jB.
```

Rotation is not silent: the exact transformed offset is

```text
B^(i)=(3^iB+B_i d)/2^A_i,
```

and the transformed start is `B^(i)/d=m_i`.

### `BL-PD-R01-04-CANONICAL-EQUIVALENCE` — `LEM-C`, candidate-complete author-side connection

BL-01 through BL-03 map every selected-obligation counterexample to a canonical arithmetic core. Conversely, the canonical core decodes by BL-01, obtains the block inequality by BL-02, and already has the required positivity and nontriviality. Thus canonical-core emptiness would imply the selected obligation. This is a symbolic candidate connection; no independent audit has been performed.

Author-side `REF` route stops:

- block budget as extra cycle exclusion power after exact positive return;
- bare divisibility as roundtrip;
- fixed-modulus or bounded-factor cyclotomic closure;
- a period-independent logarithmic gap without a stated theorem;
- primitive or rotation reduction without transformed-state accounting;
- any finite `p` scan as universal exclusion;
- every inherited killed route named in the launch prompt.

No frozen branch is silently repaired.

# Survivors

## 12. Survivor card

Survivor: `R01-ARITHMETIC-CYCLE-NORMAL-FORM`.

Status: `DEF-C/LEM-C`, candidate-complete author-side derivations, discovery-only. Survivor count: one.

Strict advantage: it proposes a bidirectional exact reduction from the full tuple predicate to an unbounded primitive minimum-normalized arithmetic family. The reduction separately derives rather than assumes exact valuation roundtrip, nonterminality, return, and the block budget; it quotients proper powers and rotations with explicit lifts; and it adds `b_0=1` plus strict prefix-minimum inequalities.

Decisive remaining open cut:

```text
OBL-PD-R01-CANONICAL-CORE-EMPTY:
No primitive positive word of arbitrary unbounded p satisfies
  d>0,
  d|B,
  B>d,
  and 3^jB+B_jd>2^A_jB for every 1<=j<p.
```

This open obligation may retain the full nontrivial positive odd-cycle difficulty. It has not been compiled, checked by a proof assistant, independently audited, or finitely reduced.

ZERO_SURVIVOR_BRANCH: if independent review finds an error in BL-PD-R01-01, BL-PD-R01-02, BL-PD-R01-03, or the bidirectional connection, survivor count becomes zero. Preserve the full tuple obligation and every obstruction, then request a sibling unbounded-period discovery route rather than editing frozen r01 bytes.

## 13. Calibrated answer to the launch question

No universal exclusion of every A2-emitted tuple is obtained. One candidate separator survives: the block inequality is derived for every nontrivial positive exact returning cycle, so it supplies no extra exclusion power; the full tuple family can candidate-reduce to a canonical primitive minimum-normalized arithmetic core. Emptiness of that core remains open for arbitrary unbounded `p`.

# Bridge Status

## 14. Translation contract

Source domain `S`: all exact selected-obligation tuple counterexamples at arbitrary `p`.

Target domain `T`: canonical arithmetic cores in Section 8.

Encoding `E:S->T`: arithmetic roundtrip recognition, iterative proper-power descent, and rotation to the unique minimum, retaining the transformed offset and lift data.

Admissible image: primitive words satisfying `d>0,d|B,B>d` and the strict minimum-envelope inequalities.

Lift `L:T->S`: reconstruct every state from `B/d`, derive exact valuations/nonterminality/return, derive the block inequality, and optionally repeat/rotate according to finite lift data.

Forward bridge: candidate BL-01 through BL-03.

Reverse bridge: candidate BL-01 and BL-02; no A2 preperiod or arbitrary tuple-to-N8 decoder is claimed.

Coverage: every hypothetical source tuple has a primitive root and a unique minimum rotation. Coverage is only for the selected periodic tuple family, not for N8 starts or the aperiodic sibling.

Transition soundness: every reconstructed step satisfies `3m_i+1=2^b_i m_(i+1)` with odd `m_(i+1)` under the candidate derivation.

Terminal semantics: `B>d` gives `x>1`; exact cyclic determinism excludes state `1` anywhere in the reconstructed block.

Information-loss ledger: rotation index and traversal multiplicity are quotiented but have finite explicit lifts; the original N8 preperiod is neither retained nor needed for tuple exclusion; no every-prefix N8 slack is reconstructed.

## 15. Frozen candidate proof-obligation DAG

| Node | Status | Dependencies | Edge semantics / excluded scope |
|---|---|---|---|
| `A2/BL-N8-R01-02` | imported `AUDIT_PASS` | fixed P7 bytes | forward compiler only; no reverse decoder or period bound |
| `BL-PD-R01-01` | `LEM-C`, candidate-complete author-side | positive ordered word; exact integer algebra | no independent audit |
| `BL-PD-R01-02` | `LEM-C`, candidate-complete author-side | BL-01 reconstructed exact cycle | block budget becomes derived, not exclusion |
| `BL-PD-R01-03` | `LEM-C`, candidate-complete author-side | exact cycle; affine word action | finite power/rotation lift only |
| `BL-PD-R01-04` | `LEM-C`, candidate-complete author-side | BL-01 through BL-03 | equivalence candidate at selected periodic scope |
| `OBL-PD-R01-CANONICAL-CORE-EMPTY` | `OBL` open | arbitrary unbounded `p` | no finite reduction |
| `OBL-N8-R01-PERIODIC-DIVISIBILITY` | open selected node | BL-04 AND canonical-core emptiness | candidate implication; no closure |
| `OBL-N8-R01-APERIODIC-IMAGE` | open sibling | not attacked | separate AND input to N8 |
| `N8` | open | A2 AND both branch exclusions | imported conditional edge only |
| `N4`, `N2`, `N3`, `N1` | open/unaudited as recorded | fixed downstream DAG | not attacked |
| `F1-X`, `F1`, `F0`, `R` | open | downstream route edges | no promotion |

Candidate edge:

```text
BL-PD-R01-01
AND BL-PD-R01-02
AND BL-PD-R01-03
AND OBL-PD-R01-CANONICAL-CORE-EMPTY
=> OBL-N8-R01-PERIODIC-DIVISIBILITY.
```

Evidence type: author-side symbolic candidate derivations plus exact bounded falsification. Assumptions: positive ordered words and exact integer arithmetic. Excluded scope: A2 reverse decoding, aperiodic image, N8, N4, N2, N3, F1-X, F1, F0, and R.

Independently checkable downstream question:

```text
Do BL-PD-R01-01 through BL-PD-R01-04 validly reduce the full selected tuple
predicate to the primitive minimum-normalized arithmetic core for arbitrary p,
including prefix integrality/oddness, terminal exclusion, automatic block budget,
proper-power descent, the transformed rotation offset, and both lift directions,
without assuming a no-cycle theorem or changing any downstream quantifier?
```

## 16. Computation, certificate plan, and TCB

Computation role: exact exploration and falsification only.

Executed regressions:

- 228,379 block-subcritical compositions through `p<=12`;
- 11,854,512 broader words for bare-divisibility stress;
- 30,948 rotation-transform identities;
- 5,456 proper-power rational identities.

These computations establish no universal node. No solver, LP, SAT/SMT, interval proof, finite graph, proof assistant, certificate generator, or replay checker for the mathematical obligation is present. There is no finite-reduction theorem, so a compiler/verifier transition is not requested.

TCB for package identity:

- exact frozen input paths, sizes, and SHA-256 identities;
- UTF-8/JSON parsing, SHA-256, regular-file/mode checks;
- the qualified outcome-neutral validator at SHA-256 `744de3631667de69ba004f3fed3bc327e510837318ae4e827cf48b0fddf9d357`.

Mathematical dependency ledger for the candidate:

- the frozen ordered affine recurrence;
- elementary parity and coprimality of odd `d` with powers of `2`;
- exact affine composition and fixed-point identities;
- deterministic exact odd-state transitions within the finite block;
- finite word primitive-root and cyclic-rotation operations;
- ordered real inequalities only after exact positive state reconstruction.

Non-TCB for the universal claim:

- all bounded scans;
- lack of a witness through `p<=12`;
- package validator acceptance and hash agreement;
- author confidence or agent agreement.

## 17. Handoff packet

Next owner: controller profile `collatzproof` with skill `collatz-autonomous-proof-loop`.

Recommended governed route: a fresh independent symbolic implication audit of the frozen survivor and four candidate lemmas. No desired audit verdict is supplied. Compilation is premature because the remaining canonical-core emptiness obligation is not finitely reduced or otherwise machine-ready.

Frozen candidate identifiers:

```text
R01-ARITHMETIC-CYCLE-NORMAL-FORM
DEF-PD-R01-CANONICAL-ARITHMETIC-CORE
BL-PD-R01-01-ARITHMETIC-ROUNDTRIP
BL-PD-R01-02-BUDGET-REDUNDANCY
BL-PD-R01-03-PRIMITIVE-MINIMUM-NORMALIZATION
BL-PD-R01-04-CANONICAL-EQUIVALENCE
OBL-PD-R01-CANONICAL-CORE-EMPTY
```

Reviewer independence: use a fresh auditor profile, exact frozen bytes and hashes, no proposed verdict, and re-import only an exact verdict with scope, assumptions, report text, and report digest.

# Limitations and Nonclaims

## 18. Calibrated conclusion

Established only by imported evidence: A2 remains an `AUDIT_PASS` forward compiler and the two-branch-to-N8 edge remains an `AUDIT_PASS` conditional implication at the fixed scope. Neither branch exclusion is imported as closed.

`OBS`: exact arithmetic gives the hostile fixtures, bounded scan counts, rotation formula regressions, and the cycle-product budget obstruction.

`LEM-C`, candidate-complete author-side: arithmetic roundtrip under `d>0,d|B,B>d`; automatic block inequality on the reconstructed nontrivial positive cycle; primitive descent and minimum rotation; and equivalence to the canonical arithmetic core.

Survivor: one symbolic candidate normalization/reduction. It does not establish canonical-core emptiness.

Author-side `REF`: cyclotomic/order closure without a universal factorwise theorem, reciprocal-product/linear-form closure without explicit quantitative inputs, bare divisibility, block-budget-as-extra-exclusion, and all inherited killed branches.

Open: canonical-core emptiness, the selected periodic obligation, the aperiodic sibling, N8, N4, N1, N2, N3, F1-X, F1, F0, R, all downstream gates, and root release.

Limitations:

- period `p` remains arbitrary and unbounded;
- canonical normalization may retain the full nontrivial positive odd-cycle difficulty;
- no finite reduction or certificate plan closes the canonical core;
- no raw-cycle route, A2 reverse decoder, aperiodic argument, or target-reaching implication is added;
- all novel derivations await independent review.

`NO_MATHEMATICAL_CORRECTNESS_CLAIM`: this discovery packet, its candidate derivations, bounded computations, package validation, hashes, and survivor do not establish the selected periodic exclusion, N8, checkpoint totality, F1-X, F1, F0, R, or the Collatz conjecture.
