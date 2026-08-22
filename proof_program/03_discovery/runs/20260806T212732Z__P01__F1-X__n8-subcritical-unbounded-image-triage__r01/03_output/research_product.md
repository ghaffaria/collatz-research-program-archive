# Scope

Package outcome proposed from frozen bytes: `P1_DISCOVERY_SEPARATOR_SURVIVOR`.

All new mathematics in this packet is tagged `OBS`, `HYP`, `DEF-C`, `LEM-C`, `OBL`, `OBSX`, or author-side `REF`. The only imported external statuses are the six exact P7 `AUDIT_PASS` results at their frozen local scopes. This transition has discovery authority only.

## 1. Target lock and negation

Target ID/version: `P01/F1-X/n8-subcritical-unbounded-image-triage/r01`.

Raw map:

```text
C(n)=n/2  if n is even,
C(n)=3n+1 if n is odd.
```

For one fixed positive odd start `n`, under terminalized stop-at-1 semantics:

```text
m_0=n,
m_k>1 for every k>=0,
a_k=v2(3m_k+1)>=1,
m_(k+1)=(3m_k+1)/2^a_k,
A_j=sum_(0<=i<j) a_i,
E_j=A_j-j.
```

Exact N8 target:

```text
N8 / OBL-PIIS-R01-SUBCRITICAL-UNBOUNDED-IMAGE:
No scoped fixed positive odd integer has an infinite nonterminal exact itinerary
with E_j unbounded and 3^j*2^(j+E_j)<=10^j for every j>=1.
```

The scoped starts remain every `n=16q+r>1`, `q>=0`, `r in {7,11,15}`. The surviving candidate is stated for every fixed positive odd start, so restriction to all scoped lifts is direct; it does not replace the lifts by `7,11,15`.

Negation/counterexample schema: one fixed scoped positive odd integer `n`, not a sequence of starts, has an infinite exact itinerary satisfying all-stage nonterminality, `E_j` unbounded, and the displayed non-strict inequality at every `j>=1`.

Terminal endpoint rule: a finite length-`j` terminalized prefix excludes `m_k=1` only for `k<j`; endpoint `m_j=1` is allowed, and no later valuation is inferred. An infinite nonterminal itinerary independently requires `m_k>1` for every finite `k`.

Fixed downstream boundary:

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

## 2. Morphology diagnosis

- Quantifiers: universal exclusion over one fixed start; internally universal over every stage `j`; the negation is existential in one fixed start plus universal in time.
- Scale: a finite exact valuation cylinder is local, while positive diagonal image and infinite all-stage nonterminality are global. N8 adds an all-prefix Archimedean budget.
- Dynamics: deterministic on positive odd states before terminality; the inverse-limit word space contains nonpositive and noninteger `2`-adic points.
- Finiteness: no finite horizon, bounded period, or compactness-to-positive-image theorem is available.
- Termination: no well-founded rank is supplied. `E_j` is nondecreasing because `E_(j+1)-E_j=a_j-1>=0`, but unboundedness is not a checkpoint rate.
- Algebraic shape: affine word data satisfy `B_0=0`, `B_(i+1)=3B_i+2^A_i`, and `2^A_j m_j=3^j n+B_j`.
- Local-to-global burden: an ambient compatible word must be tied to one fixed positive integer, exact valuations, the terminal mask, and every prefix inequality without a hidden periodicity or bounded-memory assumption.
- Certificate boundary: finite computation can falsify a formula or check a finite tuple. No finite reduction exists for unbounded period or the aperiodic branch.

Bridge deficit: construct a strictly easier exclusion of the fixed-positive image inside the intersection of the exact terminalized image, unbounded excess, and the every-`j` budget. The surviving route narrows this deficit by splitting eventual-periodic tails from non-eventually-periodic tails.

## 3. Initial proof-obligation DAG

```text
P7 local C1-C4 plus N6=>N7                       [imported narrow AUDIT_PASS]
└─ N7 bounded-E exclusion                         [valid local result]

Hypothetical N8 counterexample
├─ eventually periodic exact valuation tail
│  └─ BL-N8-R01-02 finite Diophantine tail compiler [LEM-C]
│     └─ OBL-N8-R01-PERIODIC-DIVISIBILITY          [OPEN]
└─ non-eventually-periodic exact valuation word
   └─ OBL-N8-R01-APERIODIC-IMAGE                    [OPEN]

BL-N8-R01-02 AND both branch exclusions => N8      [candidate implication]
N7 AND N8 AND N4 => N1                              [conditional edge only]
N1 AND N2 AND N3 AND N4 => F1-X                     [open dependencies]
F1-X -> F1 -> R with F0/coverage/induction bridges [open]
```

The decisive target-reaching cut remains N8. The surviving reduction does not close either new branch obligation.

# Representations

## 4. Duplicate-family test

Candidates were compared by admissible object, encoding image, transition relation, observable, promised lemma, bridge obligation, and cheapest falsifier. Symbolic budget and a drawing of the same budget walk were treated as one family. Cylinder residues and their extension digits were treated as one carry family. Real height, log drift, and checkpoint-product plots were treated as one rate-cocycle family. The periodic-tail compiler is not a relabeling: it replaces one branch of an infinite word by a finite Diophantine tuple while retaining a separate aperiodic branch.

Historical analogy `ANA-N8-R01-01`: a hypothetical counterexample can sometimes be compiled into a rigid finite object. Here an eventually periodic valuation tail compiles to `(p,w,A,B,x)`. Anti-analogy: no compactness, recurrence, or classification theorem makes an arbitrary exact positive-integer word eventually periodic. Therefore the aperiodic branch remains explicit and the finite tuple cannot cover N8 by itself.

## 5. Tournament table

| Representation | Semantic gate | Obstruction gate | Exact advantage | Bridge deficit | Decision |
|---|---|---|---|---|---|
| `R01-BEATTY-BUDGET-WORD` | Passes the exact every-`j` budget translation. | All-ones and `2^N-1` show that an ambient budget word need not have one fixed positive image. | Replaces the exponential inequality by an integer prefix budget with increments `0` or `1`. | The needed fixed-positive image exclusion is N8 rewritten on budget words. | `REF` as a live route: strict-advantage gate fails. |
| `R01-CYLINDER-EXTENSION-CARRY` | Passes exact compatible-cylinder and start-preserving semantics; terminal mask stays separate. | `(4,2)`, `(4,2,2,...)`, and all ones force two-layer semantics. | Gives a unique exact extension digit recurrence, checked on 30,948 bounded instances. | “Budget forces infinitely many nonzero carries” is equivalent to N8 through eventual stabilization. | `REF` as closure route; retain the exact local identity as `LEM-C`. |
| `R01-REAL-HEIGHT-RATE-COCYCLE` | Exact affine identities are total before terminality. | `(1,1,3)^infinity` has unbounded `E` and subcritical block ratio `108/125`. | Supplies exact normalized identities and rates. | No pointwise order, positive-image separator, or every-`j` terminal bridge. | `REF`: rate mechanism defeated. |
| `R01-PERIODIC-APERIODIC-TAIL-SPLIT` | Retains the original fixed start and word, then tags the exhaustive eventual-periodic dichotomy. | Survives all eight slots when the periodic branch uses block-average necessity, not local period-prefix sufficiency, and the aperiodic branch is not dropped. | Converts every periodic-tail counterexample into a finite exact Diophantine tuple and leaves a strictly narrower aperiodic image obligation. | Two branch exclusions remain open; no period bound exists. | Survivor at `HYP/LEM-C` discovery status. |

Exactly one of four nonduplicate representations survives. It is a candidate reduction, not a branch exclusion.

## 6. Candidate definition cards

### `DEF-N8-R01-PREFIX-BUDGET`

For `j>=1`, define

```text
U_j=max{e in Z_>=0 : 3^j*2^(j+e)<=10^j}.
```

Because `E_j>=0`, the every-`j` N8 inequality is equivalent to `E_j<=U_j` for every `j`. Also

```text
U_j=floor(j*log_2(5/3)),
U_(j+1)-U_j in {0,1}.
```

The logarithmic expression is descriptive; the max-definition is the exact arithmetic definition. There is no equality ambiguity: a power of `2` cannot equal `(5/3)^j` for positive `j` by prime factorization.

Correctness obligation: exact equivalence at each `j`, with no average or selected subsequence.

Target connection deficit: an exact budget path remains an ambient word until fixed-positive realizability and terminality are supplied. This definition is retained as an auxiliary `LEM-C`, not as a survivor route.

### `DEF-N8-R01-CYLINDER-EXTENSION-CARRY`

For a finite positive word prefix, retain the audited affine data and let

```text
M_j=2^(A_j+1),
r_j=least exact-cylinder residue modulo M_j,
u_j=(3^j*r_j+B_j)/2^A_j.
```

Compatibility gives a unique integer

```text
r_(j+1)=r_j+c_j*M_j,
0<=c_j<2^a_j.
```

For the lift `r_j+cM_j`, the stage-`j` totalized state is `u_j+2*3^j*c`. Hence the extension digit is the unique `c` in the displayed range satisfying

```text
v2(3*(u_j+2*3^j*c)+1)=a_j.
```

This exact identity survived 30,948 bounded word-position checks. Tool correctness is local. The target connection would require:

```text
all-stage nonterminality
AND E_j unbounded
AND every-j budget
=> c_j!=0 for infinitely many j.
```

But fixed-positive diagonal image is exactly eventual stabilization, equivalently eventual `c_j=0`, with terminality separate. Without a new invariant, the displayed implication merely renames N8. The route is stopped at the non-circularity gate.

### `DEF-N8-R01-PERIODIC-TAIL-TUPLE`

For a positive period word `w=(b_0,...,b_(p-1))`, define

```text
A=sum_(i<p)b_i,
B_0=0,
B_(i+1)=3B_i+2^(sum_(h<i)b_h),
B=B_p,
d=2^A-3^p,
x=B/d.
```

The finite tuple is admissible for the periodic branch only when:

1. `p>=1`, every `b_i>=1`;
2. `d>0`;
3. `x` is an odd integer greater than `1`;
4. starting from `x`, the exact valuations through the block are `b_i`, every intermediate state is greater than `1`, and the block returns to `x`;
5. `3^p*2^A<=10^p`.

No condition is hidden inside “realizable.” Divisibility `d|B` is necessary, but exact valuations and terminal scope remain separately listed.

# Falsifiers

## 7. Mandatory hostile suite: exact results

| Slot | Exact result | Route effect |
|---|---|---|
| `FIXED-VS-VARYING` | For every `N>=2`, start `2^N-1` realizes an all-one prefix of length `N-1`; the start changes with `N`. | Triggered against compactness or arbitrary-prefix promotion. The survivor retains one original fixed `n`. |
| `POSITIVE-IMAGE` | The all-ones compatible residues are `r_j=2^(j+1)-1`, with inverse limit `-1 in Z_2`, not a positive integer. | Triggered against ambient word/budget routes. In the periodic split it lands in a negative-denominator periodic tuple and cannot be a positive tail state. |
| `TERMINAL-SCOPE` | For `(4,2)`, `(A,B,M,r)=(6,19,128,5)`. Start `5` reaches endpoint `1` after `(4)`, while `133` realizes `(4,2)`. For `(4,2,2,...)`, `r_j=5` for every `j>=1`, but `5` has already terminated. | Triggered against pure congruence and stabilization-alone. The survivor imports the separate all-stage mask and requires `x>1`. |
| `UNBOUNDED-NOT-RATE` | For `(1,1,3)^infinity`, `A=5`, `B=19`, `E_(3t)=2t`, block ratio `3^3*2^5/10^3=108/125`, and periodic `2`-adic rational `x=19/5`. | Triggered against every unbounded-`E` rate promotion. It does not defeat the survivor because `19/5` is not an integer tail state. |
| `ALL-J-INEQUALITY` | Rotation `(3,1,1)` has prefix ratios `12/5`, `36/25`, `108/125`: the block is subcritical but `j=1,2` fail. | Triggered against replacing every-`j` by block average. The periodic reduction uses block subcriticality only as a necessary consequence of the original every-`j` condition; it never decodes a tuple back to an N8 witness without the original prefix ledger. |
| `LIFT-COMPLETENESS` | Starts `7` and `23` share residue `7 mod 16`, but exact prefixes are `(1,1,2,3)` and `(1,1,5)`; both then reach `5` in the displayed bounded trace. | Triggered against representative reasoning. The survivor is universal over fixed positive odd starts and then restricts to every lift. |
| `NON-CIRCULARITY-AND-ROUNDTRIP` | The carry recurrence is exact, yet its universal nonquiescence target is equivalent to rejecting eventual fixed-positive stabilization. | Triggered against the carry route. The survivor instead states an independently checkable finite compiler for only the eventually periodic branch and leaves both exclusions open. |
| `TARGET-BOUNDARY` | Candidate correctness, positive image, periodic exclusion, aperiodic exclusion, N8, N4, N2, N3, F1-X-to-F1, F0, F1, and R are distinct nodes. | Triggered against any hidden target edge. The survivor adds no target-reaching status. |

Terminal endpoint regression: word `(4)` retains start `5` with endpoint `m_1=1`; no value `a_1` is inferred. The periodic-tail tuple excludes `x=1` only because an infinite nonterminal tail cannot start at terminal state `1`.

## 8. Additional exact exploration, typed as non-universal

`OBS-N8-R01-START-SCAN`: exact integer iteration over the 187,500 scoped odd starts `n<=1,000,000`, with a 999-step ceiling, classified 821 starts as reaching terminal `1` before a strict checkpoint and 186,679 as triggering the strict checkpoint before terminality; no start reached the ceiling. This is bounded exploration only.

`OBS-N8-R01-PERIOD-SCAN`: all 228,379 positive compositions of periods `1<=p<=12` satisfying block subcriticality were enumerated. Of these, 159,657 had `2^A>3^p` and therefore positive rational `B/(2^A-3^p)`; none produced a positive odd integer greater than `1`. This does not bound `p` and does not close `OBL-N8-R01-PERIODIC-DIVISIBILITY`.

`OBS-N8-R01-CARRY-SCAN`: 30,948 exact extension positions from words of lengths `1..6` with entries `1..4` satisfied the unique carry formula above. This supports formula debugging only.

The two smallest displayed noninteger positive period examples are `(1,1,3)` with `19/5` and `(1,2,2)` with `23/5`. The terminal period `(2)` gives `x=1` and is excluded only by all-stage nonterminality.

## 9. Route stop decisions

Author-side `REF`:

- budget/Sturmian coding as a standalone image separator;
- cylinder carry as closure when nonquiescence is merely asserted;
- real-height or drift as a well-founded rate mechanism;
- block-average promotion to every-prefix subcriticality;
- normalized-residue convergence along selected cofinal moduli as stabilization;
- every inherited killed family named in the launch prompt.

No stopped route was silently repaired or extended. The sole survivor has a new identifier and a different mechanism: a finite Diophantine compiler for one exhaustive branch, plus an explicit complementary branch.

# Survivors

## 10. Survivor card: `R01-PERIODIC-APERIODIC-TAIL-SPLIT`

Status: `HYP/LEM-C`, discovery-only. Survivor count: one.

Source object: one hypothetical N8 witness consisting of the original fixed scoped positive odd start `n`, its complete exact valuation word `(a_j)`, all exact states, all-stage nonterminality, unbounded `E`, and the exact inequality for every `j`.

Target object: a disjoint sum.

```text
PER:
  original fixed n and finite prefix through J,
  period length p and period word w,
  tail state x=m_J,
  exact tuple (p,w,A,B,d,x),
  all terminal and valuation predicates;

APER:
  the same original fixed n and full witness,
  plus the predicate that (a_j) is not eventually periodic.
```

Encoding: apply the exhaustive classical predicate “eventually periodic.” In `PER`, retain a witness `(J,p)` and compile the repeated tail word. In `APER`, retain the entire original witness; nothing is quotiented.

Information preserved: fixed start, all exact states, valuation timing, affine offset, terminal mask, `E`, every-`j` inequality, and scoped-lift identity.

Information lost: the finite periodic tuple alone does not retain how much subcritical slack accumulated before `J`; therefore block subcriticality is used only in the forward necessary direction. No reverse claim from an arbitrary tuple to N8 is made.

Exact advantage: every periodic-tail counterexample produces a finite Diophantine witness with an independently checkable divisibility and exact-cycle predicate. The remaining aperiodic branch is strictly narrower than N8. There is no bound on tuple length `p`.

## 11. `BL-N8-R01-02` candidate derivation

Assume a hypothetical fixed-start N8 witness has valuation tail beginning at `J` and repeating a positive word `w` of length `p`. Let `x=m_J` and let `(A,B)` be the block data.

One block has the exact affine form

```text
m_(J+p)=(3^p*x+B)/2^A.
```

Repeating the exact word forever determines a unique `2`-adic tail state. Iterating `k` blocks and taking the exact `2`-adic limit of the affine identity gives

```text
x=B/(2^A-3^p).
```

The equality is in `Q_2`, but both sides are rational and the embedding of `Q` into `Q_2` is injective, so it is the same rational equality. Since `x` and `B` are positive, `2^A>3^p`. Since `x` is an actual odd state and all-stage nonterminality holds, `x` is an odd integer greater than `1`; thus `2^A-3^p` divides `B`. The actual itinerary supplies every exact period valuation and every within-block terminal predicate.

At indices `J+kp`, the original every-`j` inequality gives

```text
(3^J*2^A_J/10^J) * (3^p*2^A/10^p)^k <= 1
for every k>=0.
```

The first factor is fixed and positive. Therefore the block factor cannot exceed `1`:

```text
3^p*2^A<=10^p.
```

This derivation intentionally does not require each rotation or local period prefix to be subcritical; the `(3,1,1)` falsifier shows that would be an invalid strengthening. Positive denominator also gives `A>p*log_2(3)>p`, so excess grows linearly along the periodic tail, consistent with the N8 unbounded-`E` premise.

Candidate status: `candidate-complete author-side`. Independent symbolic audit is absent.

## 12. Two branch obligations

`OBL-N8-R01-PERIODIC-DIVISIBILITY`:

```text
There is no finite positive word w of length p>=1 whose block data satisfy
2^A>3^p,
3^p*2^A<=10^p,
x=B/(2^A-3^p) is an odd integer >1,
and x realizes w exactly, stays nonterminal, and returns to x.
```

This is a strictly scoped cycle/Diophantine obligation. For each fixed `p,w` it has a finite exact witness predicate, but `p` is unbounded and no finite reduction is supplied.

`OBL-N8-R01-APERIODIC-IMAGE`:

```text
There is no one fixed scoped positive odd start with an infinite nonterminal
exact non-eventually-periodic valuation word, E_j unbounded, and
3^j*2^(j+E_j)<=10^j for every j>=1.
```

This branch remains substantial. It is not replaced by genericity, probability, entropy, bounded search, or a compactness assertion.

## 13. Exact connection to N8

Candidate lemma `BL-N8-R01-03`:

```text
BL-N8-R01-02
AND OBL-N8-R01-PERIODIC-DIVISIBILITY
AND OBL-N8-R01-APERIODIC-IMAGE
=> N8-SUBCRITICAL-UNBOUNDED-IMAGE.
```

Edge semantics: AND implication by contradiction after an exhaustive OR split. If a hypothetical N8 witness has an eventually periodic word, BL-N8-R01-02 produces a tuple forbidden by the periodic obligation. Otherwise it is forbidden by the aperiodic obligation. The original fixed start and every scoped lift are retained throughout. N4, N2, N3, F1-X, F1, F0, and R are outside this edge.

ZERO_SURVIVOR_BRANCH: if an independent reviewer finds a gap in the periodic-tail compiler or rules that the split does not deliver strict advantage, survivor count becomes zero; preserve every obstruction and return the unchanged N8 cut to a new sibling route rather than silently repairing r01.

# Bridge Status

## 14. Translation contract

Source domain `S`: exact N8 counterexample objects at the frozen fixed-positive-odd and all-stage terminal scope.

Target domain `T`: `PER + APER` as defined above.

Forward bridge: total by the eventual-periodic dichotomy. `PER` compilation uses the exact affine block formula and the original all-`j` inequality. `APER` is identity-with-tag.

Reverse/lifting bridge needed for N8: none from arbitrary `PER` tuples. The target implication uses exclusion of every necessary `PER` tuple and every exact `APER` witness. A reverse tuple-to-orbit claim would require exact valuations, terminality, original prefix, and every-`j` slack and is intentionally not asserted.

Coverage: every infinite valuation word belongs to exactly one branch. This is word-classification coverage only; it does not supply N4 or F1-X coverage.

Transition soundness: in `PER`, all block quantities are copied from the actual tail, not synthesized from divisibility alone. In `APER`, the original dynamics are unchanged.

Terminal semantics: the infinite source has `m_k>1` for every `k`; hence the compiled periodic tail has `x>1` and all intermediate period states nonterminal. Endpoint `1` remains allowed only for finite prefixes outside an infinite witness.

## 15. Frozen proof-obligation DAG statuses

| Node | Status | Dependencies | Evidence type / excluded scope |
|---|---|---|---|
| P7 R02-C1 through C4 | imported `AUDIT_PASS` | frozen P7 bytes | local exact semantics only |
| minimal `N6=>N7` | imported `AUDIT_PASS` | fixed positive odd start | no N8 implication |
| `N7-BOUNDED-EXCESS-EXCLUSION` | valid local result | N6 | fixed positive odd scope |
| `BL-N8-R01-01` | `LEM-C`, candidate-complete author-side | exact arithmetic | no image theorem |
| `BL-N8-R01-02` | `LEM-C`, candidate-complete author-side | eventual periodicity, affine identity, all-`j` premise | independent audit absent |
| `OBL-N8-R01-PERIODIC-DIVISIBILITY` | `OBL` open | unbounded finite tuple family | no finite bound on `p` |
| `OBL-N8-R01-APERIODIC-IMAGE` | `OBL` open | fixed positive image | nonperiodic branch only |
| `N8` | open decisive cut | both branch exclusions | no evidence imported |
| `N4` | open and separate | all scoped lifts | not attacked here |
| `N1` | open | N7 AND N8 AND N4 | conditional edge only |
| `N2`, `N3` | open/unaudited dependencies | checkpoint and simulation | not attacked here |
| `F1-X`, `F1`, `F0`, `R` | open | downstream route edges | no promotion |

Decisive open cut after this transition: N8, now with the candidate internal cut

```text
OBL-N8-R01-PERIODIC-DIVISIBILITY
AND
OBL-N8-R01-APERIODIC-IMAGE.
```

The split is a candidate refinement, not a replacement for the frozen readiness cut until independent review imports an exact result.

## 16. Computation, certificate plan, and TCB ledger

Computation role: exploration and falsification only. No machine-ready universal obligation, finite-reduction theorem, solver artifact, interval certificate, proof-assistant source, or certificate checker is produced.

TCB for package identity only:

- the exact frozen source bytes and SHA-256 identities in `00_input/visibility_ledger.json`;
- UTF-8/JSON parsing, SHA-256, file sizes and modes;
- the qualified outcome-neutral package validator at SHA-256 `744de3631667de69ba004f3fed3bc327e510837318ae4e827cf48b0fddf9d357`;
- Python standard-library exact integers/rationals for the reported bounded calculations.

Mathematical dependency ledger for the candidate derivation:

- exact affine block identity copied from the frozen local semantics;
- injectivity of the rational embedding into `Q_2`;
- elementary Archimedean fact that a fixed positive factor times `R^k` cannot remain at most `1` for all `k` when `R>1`;
- exhaustive eventual-periodic/non-eventually-periodic dichotomy.

Non-TCB for the universal claim:

- start scan through `10^6`;
- period enumeration through length `12`;
- 30,948 carry checks;
- package-validator acceptance, hash agreement, model judgment, or absence of a bounded witness.

No catalog, analogy, finite scan, or package checker is forwarded as mathematical evidence.

## 17. Downstream question

Next owner: controller profile `collatzproof` with skill `collatz-autonomous-proof-loop`.

Exact proposed independent symbolic-audit question, with no desired verdict:

```text
At the frozen fixed-positive-odd, all-stage nonterminal, and every-j budget scope,
is BL-N8-R01-02 valid: does every eventually periodic exact valuation tail of a
hypothetical N8 witness yield x=B/(2^A-3^p), x an odd integer >1 with exact period
valuations, 2^A>3^p, and 3^p*2^A<=10^p? Does BL-N8-R01-03 correctly combine
that forward compiler with the two explicitly open branch exclusions to imply N8,
without reverse-decoding an arbitrary tuple, changing the all-j quantifier, dropping
the original fixed start, or absorbing N4/N2/N3/target bridges?
```

No compiler or verifier is requested: the survivor is symbolic and the two branch exclusions remain open.

# Limitations and Nonclaims

## 18. Calibrated conclusion

Established only by imported evidence: the six fixed P7 local predicates retain their exact `AUDIT_PASS` statuses, including the minimal fixed-start `N6=>N7` edge. No status is enlarged.

`OBS`: exact arithmetic reproduces the hostile fixtures and bounded enumerations stated above.

`LEM-C`, candidate-complete author-side: the prefix-budget equivalence, the eventual-periodic tail compiler, and the AND connection from both open branch exclusions to N8.

`HYP/LEM-C` survivor: `R01-PERIODIC-APERIODIC-TAIL-SPLIT` creates a finite Diophantine witness schema for one branch and a strictly narrower aperiodic branch. It has not received independent review.

Author-side `REF`: the three other tournament routes as target-closing mechanisms, every quantifier-losing promotion, and every inherited killed branch.

Open: both new branch exclusions, N8, N4, N1, N2, N3, F1-X, F1, F0, R, all downstream review gates, and root release.

Limitations:

- the periodic obligation is infinite over unbounded `p`;
- the aperiodic obligation may retain the central nonperiodic difficulty;
- no bounded computation has universal force;
- no reverse map from an arbitrary Diophantine tuple to a globally every-`j` N8 witness is claimed;
- no state or registry mutation is authorized in this run.

`NO_MATHEMATICAL_CORRECTNESS_CLAIM`: this discovery packet, its candidate derivations, finite calculations, package validation, frozen hashes, and single survivor do not establish N8, checkpoint totality, F1-X, F1, R, or the Collatz conjecture.

## 19. Handoff packet

Frozen candidate identifiers:

```text
R01-PERIODIC-APERIODIC-TAIL-SPLIT
BL-N8-R01-01
BL-N8-R01-02
BL-N8-R01-03
OBL-N8-R01-PERIODIC-DIVISIBILITY
OBL-N8-R01-APERIODIC-IMAGE
```

Reviewer independence requirement: a downstream auditor must be a fresh profile, receive exact frozen bytes and hashes, and receive no proposed verdict. Re-import is allowed only with exact verdict, scope, assumptions, report text, and report digest.

If the candidate reduction does not survive independent review, issue a versioned sibling-route request. Do not repair frozen r01 bytes, do not pause on ordinary mathematical failure, and do not authorize root release.
