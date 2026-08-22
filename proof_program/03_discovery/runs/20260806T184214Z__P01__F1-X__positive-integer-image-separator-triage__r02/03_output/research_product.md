# P1 F1-X PIIS terminal-scope author revision r02

Package outcome: `P1_AUTHOR_REVISION_CANDIDATE_READY`.

All r02 formulations below are author-side candidate material unless an exact external audit status is imported. This package repairs only the terminal scope and minimal DAG annotation returned by the immutable P7 r01 audit. It does not self-audit the revision and does not address N8.

## 1. Target lock and negation

Target ID/version: `P01/F1-X/positive-integer-image-separator-triage/r02`.

Exact root target F1-X remains:

```text
For every integer n>1 with n mod 16 in {7,11,15},
there exists k>=1 such that C^k(n)<n,
where C(n)=n/2 for even n and C(n)=3n+1 for odd n.
```

Negation: there is one fixed scoped positive integer `n` such that `C^k(n)>=n` for every `k>=1`.

All lifts `n=16q+r`, `q>=0`, `r in {7,11,15}`, remain in the downstream domain. These starts are odd. No minimum-representative, one-successor residue reduction, bounded horizon, or even-start broadening is used.

For one fixed positive odd start, before terminality define

```text
m_0=n
a_i=v2(3m_i+1)>=1
m_(i+1)=(3m_i+1)/2^a_i
A_0=0
A_j=sum_(i<j) a_i
E_j=A_j-j
B_0=0
B_(i+1)=3B_i+2^A_i
D_j=3^j*n+B_j=2^A_j*m_j
M_j=2^(A_j+1)
r_j=((2^A_j-B_j)*(3^j)^(-1)) mod M_j,
0<=r_j<M_j.
```

State `1` is terminal. Once `m_k=1`, the terminalized itinerary stops. The separately named totalized algebraic recurrence continues the same formula at `1`; it is an auxiliary model and is never silently identified with the terminalized map.

The inherited sufficient checkpoint event remains only

```text
m_j=1 OR 3^j*2^A_j>10^j.
```

It is not known equivalent to F1-X. The negation of checkpoint totality is one fixed scoped positive integer with `m_j!=1` and `3^j*2^A_j<=10^j` for every `j`. The decisive unbounded-but-subcritical cut remains open.

Exact frozen correction source:

```text
09_audits/runs/20260806T175919Z__P07__F1-X__piis-r01-symbolic-claim-audit__r01/03_output/audit_report.md
sha256=402158452bc39845f1a5f7e82a08d0d0cba14e29b246b4aa5a9af734e5f397c7

09_audits/runs/20260806T175919Z__P07__F1-X__piis-r01-symbolic-claim-audit__r01/03_output/claim_ledger.json
sha256=df2a273e6b8e1947db1eb188dfabd91d976467a6eda899998603512a1d2a5f22
```

Quoted failed predicates, imported verbatim from the frozen controller history:

```text
CONGRUENCE_CLASS_EQUALS_TERMINALIZED_EXACT_PREFIX_SET
STABILIZATION_IMPLIES_INFINITE_TERMINALIZED_EXACT_ITINERARY
DEPENDENCY_AND_DOMAIN_ANNOTATION_IS_NOT_MINIMAL_OR_EXACT
```

## 2. Morphology diagnosis and initial obligation DAG

Morphology:

- Quantifiers: root `forall n exists k`; the local r02 bridges quantify over every finite positive valuation word, every compatible infinite chain, or every one fixed positive odd start.
- Dynamics: deterministic and lossy under terminalization; the totalized auxiliary model agrees only before the first terminal visit.
- Scale: exact finite congruence cylinders pass to a cofinal inverse system in `Z_2`; the bridge deficit is model-to-fixed-positive-integer plus terminal scope.
- Termination: this revision supplies no well-founded order and no checkpoint-rate theorem.
- Computation: exact arithmetic can expose a bad set equality or indexing error but cannot close any universal node.
- Certificate needs: none. The candidate is symbolic and must go directly to a fresh independent symbolic auditor through the controller.

Initial obligation skeleton for this revision:

```text
R1 totalized exact-cylinder equivalence
AND explicit earlier-terminal exclusion
=> terminalized finite-prefix equivalence

compatible nested exact cylinders + cofinal moduli
=> one x in Z_2

x is a fixed positive odd integer n
<=> least residues eventually stabilize at n

stabilization at n
AND all-stage nonterminality of the induced totalized states
<=> n generates the infinite terminalized exact word

N6 terminality-or-unbounded-E on fixed positive odd starts
=> N7 fixed-start bounded-excess bad-image exclusion
```

Bridge deficit preserved rather than hidden:

```text
N8 / OBL-PIIS-R01-SUBCRITICAL-UNBOUNDED-IMAGE:
exclude a scoped fixed positive odd infinite nonterminal exact itinerary with
E_j unbounded and 3^j*2^(j+E_j)<=10^j for every j.
```

## 3. Obstruction ledger

The three audit failures are active author-side obstructions to the frozen r01 formulations:

1. `OBSX-PIIS-R02-TERMINAL-SHADOW`: word `(4,2)` has `A_2=6`, `B_2=19`, `M_2=128`, `r_2=5`. Start `133` has terminalized states `133,25,19` and valuations `(4,2)`, while congruent start `5` reaches `1` after valuation `4`. Pure congruence does not equal a terminalized length-two prefix set.
2. `OBSX-PIIS-R02-STABILIZATION-SHADOW`: the compatible totalized word `(4,2,2,...)` has `r_j=5` for every `j>=1`, but fixed start `5` terminates at `m_1=1`. Stabilization does not imply all-stage nonterminality.
3. `OBSX-PIIS-R02-DAG-INFLATION`: deleting N5 leaves the fixed-start implication N6=>N7 unchanged. The exact domain is positive odd starts.

Surviving hostile families:

- All-ones chain: `M_j=2^(j+1)`, `r_j=2^(j+1)-1`; residues do not stabilize and the limit is `-1 in Z_2`.
- Starts `2^N-1`: they realize all-one prefixes of length `N-1`, so arbitrary finite depth uses varying starts and supplies no fixed infinite positive start.
- Abstract periodic word `(1,1,3)^infinity`: `E_(3t)=2t`, every three-step checkpoint ratio is `108/125`, and the associated 2-adic rational is `19/5`. Fixed-positive-integer realizability is not assumed. This blocks any unbounded-E to checkpoint-rate promotion.
- Lift family: every `16q+r`, `r in {7,11,15}`, remains distinct. In particular, `7` and `23` share residue `7 mod 16` but have valuation prefixes `(1,1,2,3)` and `(1,1,5)`.
- All r01 rejected routes remain rejected: finite-cylinder compactness without positive-image control, universal static 2-adic separation that restates N1, periodic-only coverage, height-indexed finite ranks without induction, coarse modulus `2^A_j`, bounded-memory routes, first-renewal forcing, and minimum-representative reasoning.

## 4. Representation tournament

| Representation/formulation | Semantic gate | Obstruction gate | Exact advantage | Bridge deficit | Decision |
|---|---|---|---|---|---|
| `R02-A-PURE-CONGRUENCE-AS-TERMINAL-PREFIX` | Fails: totalized and terminalized semantics are conflated. | Killed by `(4,2)` with starts `5` and `133`. | Exact algebraic cylinder only. | Earlier terminal shadows are not removed. | `REF` as formulated. |
| `R02-B-TOTALIZED-CYLINDER-PLUS-TERMINAL-FILTER` | Total auxiliary recurrence and terminal filter are separately typed. | Survives all mandatory hostile regressions. | Gives an exact finite-prefix equality with an explicit predicate `m_k!=1` for every `k<j`. | Independent audit of both congruence directions remains required. | Survivor, candidate-only. |
| `R02-C-STABILIZATION-ALONE-AS-INFINITE-TERMINAL-IMAGE` | Fails: diagonal `Z_2` membership is confused with orbit nonterminality. | Killed by `(4,2,2,...)`, stabilized at `5`. | Pure diagonal membership survives. | All-stage nonterminality is absent. | `REF` as formulated. |
| `R02-D-TWO-LAYER-Z2-DIAGONAL-PLUS-TERMINAL-PREDICATE` | Pure `Z_2` membership and terminalized orbit semantics are separate. | Survives all-ones, varying-start, and terminal-shadow regressions. | Exact biconditional for infinite terminalized-word membership without changing quantifiers. | Supplies no rate or N8 mechanism. | Survivor, candidate-only. |

Duplicate-family result: visual, geometric, probabilistic, and finite-state aliases add no new object or bridge and are excluded. The two survivors are complementary layers of one minimal symbolic/local-field representation rather than independent evidence.

## 5. Translation contracts and candidate bridge lemmas

### Contract TC-R02-01: finite word to totalized exact cylinder

Source objects: a length-`j>=1` word `a_0,...,a_(j-1)` of positive integers and a positive integer start `n`.

Target objects: affine values `D_k=3^k n+B_k`, quotients `tilde m_k=D_k/2^A_k`, and the final congruence class `n==r_j (mod M_j)`.

Admissible image: positive odd starts whose totalized recurrence has the exact prescribed valuations.

Candidate lemma `BL-PIIS-R02-01-TOTALIZED-EXACT-CYLINDER`:

```text
For every positive word of length j>=1 and every positive integer n,
n == r_j (mod M_j)
iff
for every 0<=k<=j, tilde m_k is a positive odd integer,
and for every 0<=k<j,
tilde m_(k+1)=(3 tilde m_k+1)/2^a_k
with v2(3 tilde m_k+1)=a_k.
```

Candidate derivation, forward from dynamics to congruence: induction gives

```text
D_k=3^k n+B_k=2^A_k tilde m_k.
```

Oddness of `tilde m_j` gives `D_j==2^A_j (mod 2^(A_j+1))`; invertibility of odd `3^j` gives the displayed class `r_j`.

Candidate derivation, reverse from congruence to all valuations: the final congruence gives `D_j==2^A_j (mod 2^(A_j+1))`. For `k<j`,

```text
D_j=3^(j-k)D_k + sum_(i=k)^(j-1) 3^(j-1-i)2^A_i.
```

Modulo `2^(A_k+1)`, `D_j` vanishes and every summand with `i>k` vanishes, leaving

```text
0 == 3^(j-1-k)(3D_k+2^A_k) (mod 2^(A_k+1)).
```

Odd invertibility implies `D_k==2^A_k (mod 2^(A_k+1))`. Hence every `tilde m_k` is a positive odd integer. The identity `D_(k+1)=3D_k+2^A_k` then yields the recurrence and exact valuation `a_k`. This is an author-side candidate derivation, not an audit verdict.

Information loss: the congruence records the totalized algebraic continuation and does not record whether an earlier quotient equals `1`.

### Contract TC-R02-02: totalized cylinder to terminalized finite prefix

Source: the totalized exact-cylinder object above.

Target: the terminalized odd-only map, stopped at first state `1`.

Candidate lemma `BL-PIIS-R02-02-TERMINAL-AWARE-EXACT-CYLINDER`:

```text
The positive odd starts having a genuine terminalized length-j prefix
with valuations a_0,...,a_(j-1) are exactly

{n>0 odd : n==r_j (mod M_j)
and tilde m_k(n)!=1 for every 0<=k<j}.
```

Endpoint `tilde m_j=1` is allowed. No valuation after that endpoint is inferred. Both directions use `BL-PIIS-R02-01`; the extra conjunction is precisely the terminal semantics and is not hidden inside “realizable.”

Information loss repaired: the explicit filter removes all earlier terminal shadows, including `n=5` for the word `(4,2)`.

### Contract TC-R02-03: compatible chain to pure diagonal `Z_2` membership

Source: an infinite positive word `(a_i)`, with the finite-prefix quantities above for every `j>=0`; use `A_0=B_0=0`, `M_0=2`, `r_0=1`.

Compatibility and coverage conditions:

```text
M_j divides M_(j+1)
r_(j+1)==r_j (mod M_j)
M_j=2^(A_j+1) and A_j>=j, hence M_j is cofinal among powers of two
0<=r_j<M_j
r_j is odd
```

These conditions define one `x in Z_2` with `x==r_j (mod M_j)` for every `j`.

Candidate lemma `BL-PIIS-R02-03-DIAGONAL-STABILIZATION`:

```text
For every fixed positive integer n,
x is the diagonal image of n in Z_2
iff
there exists J such that r_j=n for every j>=J.
```

The stabilized value is necessarily odd because every residue is odd. Forward: once `M_j>n`, the least nonnegative residue of fixed `n` is `n`. Reverse: stabilization gives congruence to `n` in every cofinal power-of-two modulus, hence equality in `Z_2`. This claim is purely about diagonal membership and contains no terminal conclusion.

### Contract TC-R02-04: pure membership plus terminal predicate to infinite terminalized word

Source: the compatible chain, a fixed positive odd `n`, and the totalized states `tilde m_k(n)` induced by the chain.

Candidate lemma `BL-PIIS-R02-04-INFINITE-TERMINALIZED-IMAGE`:

```text
[there exists J such that r_j=n for every j>=J]
AND [tilde m_k(n)!=1 for every k>=0]
iff
n generates the infinite terminalized exact word (a_i)_(i>=0).
```

Forward: stabilization yields diagonal membership, so `n` belongs to every finite totalized cylinder by compatibility and cofinality; `BL-PIIS-R02-01` gives every finite valuation prefix, and the separate all-stage nonterminal condition permits each next terminalized step. Reverse: an infinite terminalized exact word puts `n` in every cylinder and supplies all-stage nonterminality; cofinality then gives eventual least-residue stabilization.

Information loss repaired: stabilization alone does not imply the second conjunct. The chain `(4,2,2,...)` is the decisive regression.

## 6. Candidate object/tool and two-theorem barrier

Candidate definition `DEF-PIIS-R02-TWO-LAYER-TERMINAL-SCOPE`:

```text
Layer A: totalized exact-cylinder data (A_j,B_j,D_j,M_j,r_j,tilde m_j).
Layer B: terminal mask tau_j(n)=[tilde m_k(n)!=1 for every 0<=k<j].
For an infinite chain, tau_infinity(n)=[tilde m_k(n)!=1 for every k>=0].
```

Declared domain: positive valuation words; compatible nested chains; fixed positive odd starts when terminal semantics are asserted.

Hidden-choice/oracle audit: no eventual terminal time, future branch, minimum representative, solver, or unknown theorem is used. The terminal mask is an explicit predicate, not an assumed certificate.

Tool-correctness candidate obligations:

- `BL-PIIS-R02-01`: totalized congruence round trip.
- `BL-PIIS-R02-03`: compatibility, cofinal inverse-limit existence, and pure diagonal stabilization.

Target-connection candidate obligations:

- `BL-PIIS-R02-02`: adding the finite terminal mask gives exactly the genuine terminalized prefix set.
- `BL-PIIS-R02-04`: diagonal stabilization plus the infinite terminal mask gives exactly infinite terminalized-itinerary membership.

The tool buys semantic correctness only. It does not make N8 easier, imply a checkpoint rate, or close a target-reaching node.

Fixed audited local inputs are imported without author promotion:

```text
C3 / LEM-PIIS-R01-03 = AUDIT_PASS
Exact audited domain: every fixed positive odd start.
Statement: either terminal state 1 is reached or E_j=A_j-j is unbounded.
Source: audit_report.md sha256=402158452bc39845f1a5f7e82a08d0d0cba14e29b246b4aa5a9af734e5f397c7
Ledger: claim_ledger.json sha256=df2a273e6b8e1947db1eb188dfabd91d976467a6eda899998603512a1d2a5f22

C4 / BL-PIIS-R01-04 = AUDIT_PASS as the exact identity only.
Statement: 3^j*2^A_j>10^j iff 2^E_j>(5/3)^j.
Same exact audit and ledger identities.
```

C4 supplies no implication from unbounded `E_j` to exponential checkpoint rate. C3 excludes only bounded-excess infinite nonterminal fixed positive odd starts.

## 7. Falsification results and route stop decisions

Exact author-side regression execution:

```text
Python 3.10.18 exact integers and fractions.Fraction
340 words with lengths 1..4 and entries 1..4
21 positive lifts per word
7140 totalized-cylinder and terminal-filter checks
336 nesting compatibility checks
result=PASS
```

The execution is recorded in `05_tests/regression.py` and `05_tests/regression_output.json`. It is falsification/regression evidence only.

Mandatory hostile results:

1. `(4,2)`: exact values `A_2=6`, `B_2=19`, `M_2=128`, `r_2=5`; `133` realizes two terminalized steps and `5` is an earlier terminal shadow. Pure terminalized-congruence formulation stopped as `REF`; explicit-filter formulation survives.
2. `(4,2,2,...)`: `r_j=5` for every `j>=1`, while fixed `5` terminates at `m_1=1`. Stabilization-alone formulation stopped as `REF`; two-layer formulation survives.
3. All ones: `r_j=2^(j+1)-1`, no stabilization, limit `-1 in Z_2`. Compactness-to-positive-start route remains `REF`.
4. `2^N-1`: arbitrarily long finite all-one prefixes use varying starts. No fixed-infinite or bounded-horizon promotion is made.
5. `(1,1,3)^infinity`: unbounded excess, block ratio `108/125`, 2-adic rational `19/5`; no positive-integer realizability assumption. Any unboundedness-to-rate edge remains stopped.
6. All lifts of `{7,11,15}`: retained by universal positive-odd domains and exact fixed-start identity. No minimum representative or finite-horizon promotion is present.

No candidate was extended after a structural failure. The rejected pure formulations and all predecessor killed routes are preserved in `03_output/rejected_route_ledger.json`.

## 8. Frozen proof-obligation DAG

| Node | Exact status | Dependencies | Edge semantics |
|---|---|---|---|
| `N0-F1X` | open | `N1,N2,N3,N4` | AND implication; unchanged |
| `N1-CHECKPOINT-TOTALITY` | open | bounded and unbounded bad-image branches | required |
| `N2-CHECKPOINT-TO-ODD-DESCENT` | inherited candidate; no promotion here | product inequality | implication |
| `N3-ODD-TO-RAW-SIMULATION` | inherited candidate; no promotion here | exact indices | equivalence |
| `N4-SCOPED-DOMAIN-COVERAGE` | open downstream | every `16q+r` lift | AND |
| `N5A-Z2-DIAGONAL-MEMBERSHIP` | candidate-complete author-side r02 | compatibility, nesting, cofinal moduli | equivalence |
| `N5B-INFINITE-TERMINALIZED-IMAGE` | candidate-complete author-side r02 | `N5A` plus all-stage nonterminality plus finite-cylinder round trip | equivalence |
| `N6-NEW-UNBOUNDED-STATE-INVARIANT` | imported `AUDIT_PASS`, fixed positive odd starts | frozen P7 r01 audit | implication |
| `N7-BOUNDED-EXCESS-BAD-IMAGE-EXCLUSION` | direct narrow audited consequence on fixed positive odd starts | `N6` only | implication |
| `N8-SUBCRITICAL-UNBOUNDED-IMAGE-EXCLUSION` | open decisive cut | absent rate/separator mechanism | required |

Minimal edges:

```text
N6 => N7
```

on fixed positive odd starts. N5 is not a dependency of this fixed-start edge.

Separate abstract-chain translation:

```text
N5A AND all-stage nonterminality AND BL-PIIS-R02-01
<=> N5B
```

This bridge may translate an abstract compatible chain to one fixed positive odd start with an infinite terminalized exact word. If that translated chain also has bounded `E`, N6 rules it out. This does not alter the minimal fixed-start edge.

Target-reaching edges remain open and unchanged in force:

```text
N7 AND N8 AND N4 => N1       [N8 and N4 open]
N1 AND N2 AND N3 AND N4 => N0-F1X  [open/unaudited dependencies remain]
```

Decisive open cut: `N8 / OBL-PIIS-R01-SUBCRITICAL-UNBOUNDED-IMAGE`.

## 9. Computation, certificate plan, and TCB ledger

Computation role: exact falsification and regression only. It checks displayed arithmetic, finite sample round trips, terminal filters, nesting, and quantifier regressions. No finite-reduction theorem exists; therefore no finite computation is allowed to close a universal node.

Certificate plan: none. No LP, SAT/SMT, solver proof, interval artifact, exhaustive coverage claim, Lean file, or machine-ready obligation is produced. The next question is symbolic and bypasses Compiler/Verifier.

TCB for the finite execution only:

- frozen input paths and SHA-256 identities;
- Python 3.10.18 exact integer semantics;
- `fractions.Fraction` for `108/125` and `19/5`;
- the formulas encoded in `05_tests/regression.py`;
- UTF-8/JSON parsing, file hashing, and manifest replay.

Non-TCB rule: validator acceptance, hash agreement, finite test success, compilation, and agent agreement are not mathematical correctness evidence.

## 10. Calibrated conclusion

Established only by imported external evidence: the frozen P7 r01 audit reports `AUDIT_PASS` for C3 on fixed positive odd starts and C4 as an exact identity, with the exact audit and ledger hashes listed above.

Author-side candidate-complete in r02: `BL-PIIS-R02-01` through `BL-PIIS-R02-04`, the two-layer terminal-scope definition, and the corrected minimal DAG annotation. These remain candidates pending fresh independent symbolic audit.

Author-side `REF`: the r01 pure-congruence terminalized set equality, stabilization-alone infinite-terminalized-image implication, inflated N5-and-N6 dependency edge, and every predecessor killed route.

Suggested only: explicit separation of totalized algebraic semantics, diagonal `Z_2` membership, and terminal predicates prevents the audited terminal-scope errors. It supplies no new N8 mechanism.

Open: independent audit of every r02 candidate, N8, checkpoint totality, N4 downstream coverage, inherited target bridges, F1-X, F1, R, and every readiness/release gate.

Fixed boundary:

```text
p3_admissible=false
p3_started=false
integration_started=false
N8=open
N1-CHECKPOINT-TOTALITY=open
F1-X=open
F1=open
R=open
proof_candidate=none
root_release_gate=FAIL
```

`NO_MATHEMATICAL_CORRECTNESS_CLAIM`: this author package, its exact computations, its frozen identities, and its candidate derivations do not establish F1-X, F1, R, or the Collatz conjecture.

## 11. Handoff packet

Next owner: controller profile `collatzproof` with skill `collatz-autonomous-proof-loop`.

Requested next governed role after controller classification: a fresh independent `collatzauditor` symbolic audit, not Compiler, Verifier, Readiness, P3, or N8 discovery.

Exact downstream independent-audit question:

```text
On the frozen positive-word, compatible-chain, and fixed-positive-odd domains,
are BL-PIIS-R02-01 through BL-PIIS-R02-04 valid with the stated totalized versus
terminalized semantics, both congruence directions, compatibility/nesting,
cofinal moduli, diagonal positivity/oddness, and all-stage nonterminal condition?
Does the corrected DAG record N6=>N7 as the minimal fixed-start edge while using
N5 only for abstract-chain translation? Preserve N8, checkpoint totality, F1-X,
F1, and R as open and propose no desired verdict.
```

Reviewer independence requirement: the next auditor must be a fresh profile, receive the exact frozen bytes and hashes, and not inherit a desired verdict. Re-import is allowed only with exact verdict, scope, assumptions, report text, and report digest.
