# Scope

Target ID/version: `P01/F1-X/positive-integer-image-separator-triage/r01`.

Exact target F1-X: for every integer `n>1` with `n mod 16` in `{7,11,15}`, there exists `k>=1` such that the raw Collatz iterate `C^k(n)<n`, where `C(n)=n/2` for even `n` and `C(n)=3n+1` for odd `n`.

Negation: one scoped positive integer `n` satisfies `C^k(n)>=n` for every `k>=1`.

For odd-only states,

```text
m_0=n
a_i=v2(3m_i+1)
m_(i+1)=(3m_i+1)/2^a_i
A_j=sum_(i<j) a_i
E_j=A_j-j.
```

The inherited sufficient checkpoint obligation is

```text
for every scoped n, some j>=1 has
m_j=1 or 3^j*2^A_j>10^j.
```

Its negation is one scoped fixed positive integer with `m_j!=1` and `3^j*2^A_j<=10^j` for every `j`. The checkpoint is sufficient, not known equivalent, to F1-X. No uniform index or globally bounded block is assumed.

Morphology: mixed `forall n exists j` termination with an unbounded witness; exact finite congruence cylinders exist, but inverse limits live in `Z_2` and need not remain in the diagonal positive-integer image. The principal quantifier hazard is changing a family of varying finite starts into one fixed start. The initial obligation skeleton is:

```text
N1 checkpoint totality [open]
AND N2 checkpoint -> odd-only descent [candidate-complete author-side]
AND N3 odd-only -> raw simulation [candidate-complete author-side]
AND N4 all scoped lifts covered [open downstream]
=> N0 F1-X [open].
```

The inherited decisive cut `N1` remains open. This r01 tournament asks whether exact positive-image data can eliminate a structurally defined subfamily of checkpoint-avoiding chains without restating N1.

# Representations

## Exact translation contract used by the survivor

For a finite word `(a_0,...,a_(j-1))`, set

```text
A_0=0
B_0=0
B_(i+1)=3 B_i+2^A_i
2^A_j m_j=3^j n+B_j.
```

The quotient `m_j` must be odd. Thus a divisibility congruence modulo `2^A_j` is too coarse. The candidate exact cylinder is

```text
M_j=2^(A_j+1)
r_j=((2^A_j-B_j)*(3^j)^(-1)) mod M_j,
0<=r_j<M_j.
```

Candidate bridge `BL-PIIS-R01-01` says that the starts with this exact valuation prefix are exactly `n congruent to r_j mod M_j`. The extra factor 2 records oddness of `m_j`; for example, `a_0=1` requires `n=3 mod 4`, not merely `n` odd.

Nested exact cylinders define one `x in Z_2`. Candidate bridge `BL-PIIS-R01-02` says that `x` is a positive integer `n` exactly when the least residues `r_j` eventually stabilize at `n`. Forward: `M_j` tends to infinity, so the residue of fixed `n` equals `n` once `M_j>n`. Reverse: stabilization places that fixed `n` in every exact cylinder. Information lost by the target representation is explicit: it also contains negative, noninteger, and non-diagonal 2-adic states.

## Tournament

| ID | Source and target | Candidate theorem/advantage | Cheapest falsifier and result | Image, lifting, and target bridge | Decision |
|---|---|---|---|---|---|
| `R01-EXACT-CYLINDER-CARRY-EXCESS` | Fixed positive odd trajectory -> exact cylinders `(M_j,r_j,B_j)`, carry history, and unbounded state `E_j=A_j-j`; decode to one `Z_2` point. | `LEM-PIIS-R01-03`: a fixed positive start either hits 1 or has unbounded `E_j`. This excludes every bounded-excess infinite bad chain from the positive-integer image by a fixed-start divisibility argument. | A positive nonterminal orbit with bounded `E` would kill it. If `E` were bounded, eventually every `a_i=1`; then `L` tail steps force `2^L | m_t+1` for every `L`, impossible for positive `m_t`. The `2^N-1` family causes arbitrary finite delay but does not supply one fixed infinite counterexample. | Positive image iff `r_j` stabilizes. All positive odd starts, hence all scoped lifts, are retained. Checkpoint requires the stronger rate `3^j*2^(j+E_j)>10^j`; that connection remains open and separate. | `SURVIVOR`, `LEM-C`, candidate-complete author-side only. |
| `R02-FINITE-CYLINDER-KONIG-COMPACTNESS` | All finite bad cylinders over varying starts -> a finitely branching tree and an infinite branch. | Infinite-branch extraction. | The all-ones prefixes have `r_j=2^(j+1)-1`, are realized to arbitrary depth by varying `2^N-1`, and converge to `-1` in `Z_2`. | Fixed-start identity and positive-integer image are lost. Adding stabilization is the missing theorem. | `REF` as a live route. |
| `R03-STATIC-2ADIC-SERIES-SEPARATOR` | Infinite valuation words -> `x=-sum 2^A_i/3^(i+1)` in `Z_2`; periodic words -> exact rationals. | Static integrality/divisibility questions, with exact formulas for periodic words. | The universal “subcritical implies not positive integer” statement is N1 after translation. The periodic word `(1,1,3)^infinity` is subcritical and has `x=19/5`, so positivity/rationality alone does not separate integers. | Universal version is circular; periodic restriction omits nonperiodic all-lifts coverage. | `REF` as a universal route. |
| `R04-HEIGHT-INDEXED-FINITE-RANK` | Starts of bit length `h` -> finite horizon `J(h)` or bounded rank. | Parameterized finite search. | The concrete `J(h)=h^2` candidate fails for `n=27`: `h=5`, first terminal/checkpoint event `j=41>25`. Any globally bounded replacement is killed by `2^N-1`. | Defining `J(h)` as the finite maximum is tautological; no induction or lifting across all `h` is supplied. | `REF`. |

Duplicate-family test: coarse congruence cylinders modulo `2^A_j` were collapsed into R01 and rejected as a lossy alias; they omit the odd quotient bit. Ultimately periodic affine-semigroup and rational-series variants were collapsed into R03 because they have the same exact object, denominator formula, coverage deficit, and falsifier. Decorative geometric, distributional, and bounded-state aliases were not admitted.

## Candidate object and two-theorem barrier

Candidate object: exact-cylinder carry/excess state

```text
X_j=(M_j,r_j,B_j,E_j),
M_j=2^(A_j+1),
E_j=A_j-j.
```

Correctness obligations:

1. `BL-PIIS-R01-01`: exact cylinder round trip, including valuation timing and odd quotient.
2. `BL-PIIS-R01-02`: positive-integer image iff residue stabilization.
3. `LEM-PIIS-R01-03`: fixed positive nonterminal image implies `E_j` unbounded.

The candidate derivation for item 3 is separate from the target connection. Since

```text
E_(j+1)-E_j=a_j-1>=0,
```

bounded `E` forces `a_j=1` eventually. If a tail begins at positive odd `m_t` and has `L` consecutive valuations 1, exact iteration gives

```text
m_(t+L)+1=3^L(m_t+1)/2^L.
```

Thus an infinite all-one tail would require `2^L` to divide the fixed positive integer `m_t+1` for every `L`, impossible. This is an author-side candidate derivation, not an independent verdict.

Target-connection obligation:

```text
3^j*2^A_j>10^j
iff
3^j*2^(j+E_j)>10^j
iff
2^E_j>(5/3)^j.
```

Unboundedness is not a rate theorem. The survivor therefore does not assert checkpoint exit. Its exact advantage is narrower: bounded-excess checkpoint-avoiding chains are removed from the positive-integer image, reducing the remaining target cut to unbounded but subcritical excess.

# Falsifiers

Exactly eight primary falsifier slots were run.

1. `F01 TRIGGERED` — Unbounded-delay family. For every `J`, choose `N>=max(4,J+1)` and `n=2^N-1`. Through `j<=J`, `a_i=1`, `A_j=j`, `m_j=3^j*2^(N-j)-1`, and `3^j*2^A_j=6^j<=10^j`. Uniform-index and globally bounded-block/rank routes fail. R01 survives because it assumes no bound and distinguishes each fixed `N` from an infinite all-ones image.

2. `F02 TRIGGERED` — Fixed versus varying quantifiers. The length-`j` all-ones exact cylinder has `M_j=2^(j+1)` and `r_j=M_j-1`; these residues grow rather than stabilize. Arbitrarily long compatible prefixes from varying starts are not one positive trajectory.

3. `F03 TRIGGERED` — Positive-integer image. The all-ones inverse limit is `-1 in Z_2`. Compactness without residue stabilization admits it and other nonpositive/noninteger states. R01 records this loss explicitly.

4. `F04 TRIGGERED` — Lift completeness. `7` and `23` share residue 7 modulo 16 but have prefixes `(1,1,2,3)` and `(1,1,5)`. Their exact carry histories stabilize at different starts. Minimum-representative reasoning fails; R01 quantifies over every positive odd start.

5. `F05 TRIGGERED` — Translation round trip. Modulo `2^A_j` records only divisibility. At one step, `a_0=1` requires `n=3 mod 4`; modulo 2 would also admit `n=1`, whose valuation is 2. The corrected modulus `2^(A_j+1)` round-tripped the exact words `(1)`, `(1,1)`, `(1,2)`, `(1,1,3)`, `(2)`, and `(3,1,2)` over 20 lifts each. This finite replay is regression only.

6. `F06 TRIGGERED` — Non-circularity. The general statement “every subcritical exact word has 2-adic value outside positive integers” is N1 under a static encoding and was rejected. R01 asserts only the bounded-excess subcase, with a separate divisibility derivation.

7. `F07 NOT_TRIGGERED` — Target connection. The DAG separates cylinder correctness, image characterization, bounded-excess exclusion, open rate/image exclusion, inherited odd descent, raw simulation, and F1-X. The periodic abstract word `(1,1,3)^infinity` has `E_(3t)=2t` but each three-letter block multiplies the checkpoint ratio by `864/1000`; its value is `19/5`, not a positive integer. This exact anti-example prevents promotion of unbounded `E` to checkpoint exit.

8. `F08 TRIGGERED` — Exceptional-set/unbounded-memory test. Finite-state, bounded correction, probability, density, and genericity can retain an exceptional scoped start. R01 retains unbounded `M_j`, `r_j`, `B_j`, `E_j`, and fixed-start identity and uses no ensemble statement.

Inherited exact obstructions also remain active: the renewal witnesses `7 -> 11 -> 17 -> 13` and raw `27 -> 82 -> 41 -> 124 -> 62 -> 31`; different lift behavior; and the sparse `2^N-1` exceptional family. No killed r02 route is revived.

Discovery-only computations: 375000 scoped starts through `n<=2000000` had observed maximum first terminal/checkpoint index 207 at `n=1723519`; enumeration of 5483 subcritical periodic words of period at most 10 with symbols 1 through 4 found 2856 positive rational values and no positive integer value. Neither computation supplies a finite reduction or universal evidence.

# Survivors

Survivor count: `1`.

`R01-EXACT-CYLINDER-CARRY-EXCESS` survives only at discovery status. Its narrow candidate lemma is:

```text
LEM-PIIS-R01-03:
For every fixed positive odd start n, either the terminal state 1 is reached,
or E_j=A_j-j is unbounded.
```

Combined with the exact-cylinder stabilization criterion, it separates every bounded-excess infinite compatible chain—including the all-ones varying-start limit—from the positive-integer image. It uses no uniform checkpoint index, globally bounded block, probability, density, finite-state quotient, or minimum representative.

The survivor does not close N1. Its decisive open cut is:

```text
OBL-PIIS-R01-SUBCRITICAL-UNBOUNDED-IMAGE:
No scoped positive integer has an infinite nonterminal exact itinerary with
E_j unbounded and 3^j*2^(j+E_j)<=10^j for every j.
```

`ZERO_SURVIVOR_BRANCH:` inactive (`valid=false`) because one candidate survivor is frozen. If an independent auditor later rejects the candidate, preserve this r01 package and request a new sibling route; do not edit r01.

# Bridge Status

Candidate bridge ledger:

- `BL-PIIS-R01-01` — exact cylinder modulus/residue formula; candidate-complete author-side.
- `BL-PIIS-R01-02` — positive-integer image iff eventual least-residue stabilization; candidate-complete author-side.
- `LEM-PIIS-R01-03` — terminality or unbounded valuation excess for one fixed positive start; candidate-complete author-side survivor.
- `BL-PIIS-R01-04` — checkpoint/excess-rate identity; candidate-complete author-side.
- `BL-R02-01`, `BL-R02-02` — imported with unchanged candidate-complete author-side status.
- `OBL-PIIS-R01-SUBCRITICAL-UNBOUNDED-IMAGE` — open decisive survivor cut.

Frozen proof-obligation DAG:

| Node | Status | Dependencies | Edge semantics |
|---|---|---|---|
| `N0-F1X` | open | `N1,N2,N3,N4` | AND implication |
| `N1-CHECKPOINT-TOTALITY` | open inherited decisive cut | bounded and unbounded bad-image branches | required |
| `N2-CHECKPOINT-TO-ODD-DESCENT` | candidate-complete author-side inherited | product inequality | implication |
| `N3-ODD-TO-RAW-SIMULATION` | candidate-complete author-side inherited | definitions | indexed equivalence |
| `N4-SCOPED-DOMAIN-COVERAGE` | open downstream | every `16q+r` lift | AND |
| `N5-POSITIVE-INTEGER-IMAGE-SEPARATOR` | candidate-complete author-side | exact cylinders and `M_j -> infinity` | equivalence |
| `N6-NEW-UNBOUNDED-STATE-INVARIANT` | candidate-complete author-side survivor | fixed-start divisibility | implication |
| `N7-BOUNDED-EXCESS-BAD-IMAGE-EXCLUSION` | candidate-complete author-side | `N5 AND N6` | AND implication |
| `N8-SUBCRITICAL-UNBOUNDED-IMAGE-EXCLUSION` | open decisive survivor cut | new separator/rate mechanism absent | required |

Target-reaching edges:

```text
N5 AND N6 => N7                       [candidate author-side]
N7 AND N8 AND N4 => N1                [N8,N4 open]
N1 AND N2 AND N3 AND N4 => N0-F1X     [N1,N4 open; N2,N3 unaudited]
```

Computation role: falsification and regression only. TCB for the finite observations includes the inline exact-integer implementation, Python big integers, valuation/cylinder formulas, and stdout transcription. Non-TCB rule: no finite observation closes a mathematical node. No certificate, finite reduction, compiler input, or verifier question is frozen.

Handoff: controller `collatzproof`, required skill `collatz-autonomous-proof-loop`, exact outcome `P1_DISCOVERY_SEPARATOR_SURVIVOR`. The controller should choose a separately governed obligation freeze or independent symbolic-audit launch for the four candidate statements, without proposing an audit verdict. The exact downstream question is whether the cylinder formula, image-stabilization equivalence, and bounded-excess divisibility argument are valid on their frozen domains, and what narrow node—if any—they are allowed to close.

# Limitations and Nonclaims

What is author-side candidate material: exact target lock; exact-cylinder translation with the additional oddness bit; residue stabilization as a positive-integer image criterion; the bounded-excess exclusion lemma; checkpoint/excess-rate identity; and the selection of one narrow survivor.

What is suggested: a future separator must act on unbounded but checkpoint-subcritical excess and prove non-stabilization or checkpoint exit without assuming totality. Carry digits, Archimedean residue height, or another unbounded observable may be relevant only if it yields a strictly narrower falsifiable lemma.

What is author-side `REF`: finite-cylinder compactness without fixed-start image, universal static 2-adic integer exclusion that restates N1, periodic-only coverage, height-indexed finite maxima without induction, `J(h)=h^2`, coarse modulus `2^A_j`, and every inherited r02 killed mechanism.

What remains open: independent audit of every novel lemma; the subcritical unbounded-image cut; checkpoint totality; all-lifts downstream coverage; F1-X; F1; R; and every readiness/release gate.

NO_MATHEMATICAL_CORRECTNESS_CLAIM. No candidate derivation, exact computation, representation, frozen artifact, local validator acceptance, or agent agreement establishes F1-X, F1, R, or the Collatz conjecture. `p3_admissible=false`, `p3_started=false`, `integration_started=false`, `F1-X=open`, `F1=open`, `R=open`, `proof_candidate=none`, and `root_release_gate=FAIL` remain fixed.
