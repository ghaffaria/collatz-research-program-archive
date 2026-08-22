# Scope

Target ID/version: `P01/F1-X/valuation-checkpoint-totality-triage/r02`.

Exact target F1-X: for every integer `n>1` with `n mod 16` in `{7,11,15}`, there exists `k>=1` such that the raw Collatz iterate `C^k(n)<n`, where `C(n)=n/2` for even `n` and `C(n)=3n+1` for odd `n`.

Negation: there exists one scoped positive integer `n` such that `C^k(n)>=n` for every `k>=1`.

Candidate sufficient obligation: with `m_0=n`, `a_i=v2(3m_i+1)`, `m_{i+1}=(3m_i+1)/2^{a_i}`, and `A_j=sum_{i<j}a_i`, every scoped `n` has some `j>=1` for which `m_j=1` or `3^j*2^{A_j}>10^j`. Its negation is one scoped `n` with `m_j!=1` and `3^j*2^{A_j}<=10^j` for every `j>=1`.

The checkpoint is only sufficient for F1-X. It is not treated as equivalent. No uniform bound on `j` is assumed.

Morphology: this is a mixed `forall n exists j` unbounded-witness problem in deterministic, lossy arithmetic dynamics. Finite prefixes have exact certificates but there is no finite-reduction theorem. The main bridge deficit is universal exit from a valuation barrier while retaining the positive-integer image and all lifts. Average drift and compactness do not preserve the universal pointwise quantifier.

Initial obligation DAG:

```text
N1 checkpoint totality [open]
AND N2 checkpoint -> odd-only descent [candidate-complete author-side]
AND N3 odd-only -> raw simulation [candidate-complete author-side]
AND N4 all scoped lifts covered [open in totality routes]
=> N0 F1-X [open]
```

The decisive open cut is `N1`. No computation or representation below closes it.

# Representations

| ID | Exact object and translation contract | Exact advantage | Cheapest obstruction/result | Coverage/bridge deficit | Decision |
|---|---|---|---|---|---|
| `R01-DIRECT-VALUATION-SLACK` | Source: odd positive integers under the odd-only map. Target: exact rational slack `Q_j=3^j*2^{A_j}/10^j`, with `Q_{j+1}=Q_j*(3*2^{a_j}/10)`. Encoding is total for every scoped start and preserves the full valuation prefix when paired with `m_j`. | The event `Q_j>1` has an exact candidate bridge to `m_j<n`; no statistical approximation is used. | `2^N-1` gives arbitrarily long prefixes with `a_i=1` and `Q_j=(3/5)^j`. | Eventual barrier exit for every positive start is exactly the open checkpoint-totality node; no new invariant forces exit. | `REF` as a live route; retain bridge lemma only. |
| `R02-AFFINE-CONGRUENCE-CYLINDERS` | Source: a finite valuation word and start. Target: the exact affine identity `2^{A_j}m_j=3^j n+B_j`, with `B_0=0` and `B_{j+1}=3B_j+2^{A_j}`. Finite cylinders encode congruence realizability. | Separates valuation growth, affine offset, and positive-integer realizability; exact finite words can be falsified symbolically. | Arbitrarily long bad words are realized by varying starts `2^N-1`. Passing to compatible residue limits can yield a non-positive-integer object. | No theorem excludes every infinite bad cylinder chain from the positive-integer image. That missing separator is the decisive cut. | `REF` as a live route. |
| `R03-RENEWAL-BARRIER-BLOCKS` | Source: valuation words partitioned at indices with `a_i>=2`. Target: renewal blocks and cumulative extra valuation `E_j=A_j-j`. | A checkpoint is `2^{E_j}>(5/3)^j`; large valuations can be localized to blocks. | For odd `N`, the first renewal of `2^N-1` has `A_N=N+1`, ratio `2*(3/5)^N<1`, and remains above its start. The cases `7` and `27` also fail natural-renewal descent. | Every globally bounded block is killed. Unbounded adaptive renewal without a new well-founded object merely restates totality. | `REF`. |
| `R04-DISTRIBUTIONAL-VALUATION-DRIFT` | Source: ensembles of valuation words or local projections. Target: probability, density, or average excess valuation. | Can formulate typical drift or exceptional-set estimates. | The sparse infinite family `2^N-1` has arbitrarily long adverse prefixes and can lie entirely in an exceptional set. | No pointwise lifting theorem converts almost-all or average behavior to every scoped positive integer. | `REF` as a universal route. |

Duplicate-family test: the direct slack and renewal candidates share valuation data but promise different mechanisms (global exact barrier versus bounded block forcing); the latter is kept only to record its structural failure. The affine-cylinder candidate adds realizability and offset data absent from slack alone. Distributional drift changes the object to ensembles and is rejected for quantifier loss. Decorative geometric, spectral, and finite-state aliases were not counted.

Translation losses are decisive: `Q_j` alone loses the current magnitude; finite cylinders lose the identity of a fixed positive start in an inverse limit; renewal summaries lose unbounded intra-block timing; distributions lose exceptional individual starts.

# Falsifiers

1. `F01 TRIGGERED` — For every `J`, choose `N>=max(4,J+1)` and `n_N=2^N-1`. For `1<=j<=J`, exact induction gives `m_j=3^j*2^{N-j}-1`, `a_i=1`, `A_j=j`, and `3^j*2^{A_j}=6^j<=10^j`. Hence no uniform checkpoint index or globally bounded-block reduction survives.

2. `F02 TRIGGERED` — For odd `N>=3`, the first `N-1` valuations are `1`, the next is `2`, so `A_N=N+1` and `m_N=(3^N-1)/2`. Since `2*(3/5)^N<1`, the checkpoint is inactive; since `3^N>2^{N+1}`, `m_N>2^N-1`. The first renewal does not descend.

3. `F03 TRIGGERED` — `7 -> 11 -> 17 -> 13` has valuations `(1,1,2)`, `A_3=4`, `3^3*2^4=432<1000`, and `13>7`.

4. `F04 TRIGGERED` — Raw `27 -> 82 -> 41 -> 124 -> 62 -> 31` corresponds to odd-only valuations `(1,2)`, `A_2=3`, `3^2*2^3=72<100`, and `31>27`.

5. `F05 TRIGGERED` — Two lifts of residue `7` differ: `7` has valuation prefix `(1,1,2,3)` and first checkpoint at `j=4`, while `23` has `(1,1,5)` and first checkpoint at `j=3`. One minimum representative or deterministic finite-residue successor cannot cover all lifts.

6. `F06 NOT_TRIGGERED` as an omission check — all three classes were retained. Each has `a_0=1`, but for `n=16q+r` the next odd values are `24q+11`, `24q+17`, and `24q+23` for `r=7,11,15`, respectively. Exact examples `7`, `11`, and `15` were separately replayed; examples are not universal evidence.

7. `F07 NOT_TRIGGERED` against the two candidate bridge lemmas — each odd-only transition consists of one odd raw step followed by `a_i` halvings, so with `K_j=sum_{i<j}(1+a_i)`, `C^{K_j}(n)=m_j`. If no earlier `m_i=1` and the checkpoint inequality holds, then

```text
m_j/n = product_{i<j} (3+1/m_i)/2^{a_i}
      <= (10/3)^j / 2^{A_j}
      < 1,
```

because every odd `m_i>1` is at least `3`. These are candidate-complete author-side derivations and require independent symbolic audit before any downstream status change.

8. `F08 TRIGGERED` — probability-one, density-one, negative drift, and 2-adic genericity permit exceptional paths. The infinite sparse family `2^N-1` can be contained in such an exceptional set, so no universal conclusion follows.

Exact author-side regression computations checked raw/odd-only and affine identities for `n=7,11,15,23,27`, and checked the odd-`N` first-renewal formulas for every odd `N` from `3` through `101`. A bounded search over the 37,500 scoped starts `n<=200000` observed a maximum first-checkpoint index `141` at `n=156159`; a separate scan of 187,500 scoped starts `n<=1000000` found no same-index bridge counterexample. These finite observations are falsification aids only and are not promotion evidence.

# Survivors

Survivor count: `0`.

Every admitted representation either leaves universal checkpoint totality unchanged as its decisive node, loses the positive-integer image under finite-to-infinite passage, is structurally defeated by unbounded low-valuation prefixes, or changes the universal quantifier to an ensemble statement.

ZERO_SURVIVOR_BRANCH: valid. Return `P1_DISCOVERY_NO_SURVIVOR` to `collatzproof`. A sibling discovery revision should seek either (i) an unbounded positive-integer image separator for checkpoint-avoiding symbolic chains, or (ii) a genuinely new unbounded-state invariant with separate correctness and target-connection obligations. It must not revive finite-state plus bounded correction plus globally bounded block length.

# Bridge Status

`BL-R02-01` — candidate lemma, author-side `candidate-complete`: `C^{K_j}(n)=m_j` for `K_j=sum_{i<j}(1+a_i)`.

`BL-R02-02` — candidate lemma, author-side `candidate-complete`: checkpoint activation or terminality yields an odd-only iterate below the original start, and `BL-R02-01` lifts that iterate to the raw map. This closes only the sufficient-condition bridge if independently accepted; it does not supply checkpoint totality.

`OBSX-R02-UNBOUNDED-DELAY` — exact symbolic obstruction and author-side `REF` of every uniform checkpoint bound: the family `2^N-1` delays activation beyond every prescribed finite index.

Frozen DAG status:

| Node | Status | Dependencies | Edge semantics |
|---|---|---|---|
| `N0-F1X` | open | `N1,N2,N3,N4` | AND implication |
| `N1-CHECKPOINT-TOTALITY` | open decisive cut | new mechanism absent | required |
| `N2-CHECKPOINT-TO-ODD-DESCENT` | candidate-complete author-side | exact product identity | implication |
| `N3-ODD-TO-RAW-SIMULATION` | candidate-complete author-side | definitions | equivalence at indexed checkpoints |
| `N4-SCOPED-DOMAIN-COVERAGE` | open in every totality route | all lifts | AND |
| `N5-POSITIVE-INTEGER-IMAGE-SEPARATOR` | open; no candidate | symbolic cylinders | would imply `N1` only if non-circular |

Computation role: falsification and exact regression only. No finite-reduction theorem, machine-ready obligation, certificate, compiler handoff, or verifier claim exists. Computation TCB is therefore not allowed to close a mathematical node. If a future route produces a finite artifact, its TCB must separately bind the encoding, partition coverage, exact arithmetic, checker, file identities, and lifting theorem.

Handoff: controller `collatzproof`, required skill `collatz-autonomous-proof-loop`, exact outcome `P1_DISCOVERY_NO_SURVIVOR`, decisive open cut `N1-CHECKPOINT-TOTALITY`, sibling-route request as stated above. No proposed downstream verdict.

# Limitations and Nonclaims

What is established only as author-side candidate material: exact target lock; the obstruction family against every uniform checkpoint index; exact finite witness calculations; candidate bridge lemmas `BL-R02-01` and `BL-R02-02`; and a zero-survivor route decision.

What is suggested: a useful sibling route would need to distinguish fixed positive integers from bad compatible residue limits or invent an unbounded-state invariant. No such object is supplied here.

What is author-side `REF`: uniform checkpoint bounds, first-renewal forcing, globally bounded renewal blocks, minimum-representative residue reasoning, finite-cylinder compactness without positive-integer lifting, and distributional-to-universal promotion.

What remains open: checkpoint totality, F1-X, F1, R, every root implication, and all independent audit/readiness gates.

NO_MATHEMATICAL_CORRECTNESS_CLAIM. No finite computation, representation elegance, local validator acceptance, absence of a bounded counterexample, or agent agreement establishes the target or the Collatz conjecture. `p3_admissible=false`, `p3_started=false`, `integration_started=false`, `F1-X=open`, `F1=open`, `R=open`, `proof_candidate=none`, and `root_release_gate=FAIL` remain fixed.
