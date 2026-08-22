# P7 independent symbolic audit report — PIIS r02 terminal scope

Package outcome: `AUDIT_PASS_NARROW_R02_TERMINAL_SCOPE`.

## Findings ordered by severity

No actionable P0, P1, P2, or P3 defect was found in the six frozen narrow
predicates within this audit.

| Severity | Location | Claim | Failure or evidence | Counterexample/test | Impact | Repair |
|---|---|---|---|---|---|---|
| None | R02-C1 through R02-C4; corrected DAG annotations | Exact totalized cylinders, terminal masks, diagonal stabilization, infinite terminalized image, minimal N6=>N7, and N5A/N5B translation | Both directions and all stated domains survive the symbolic derivations below | `(4,2)`, `(4,2,2,...)`, all ones, `2^N-1`, `(1,1,3)^infinity`, endpoint `1`, and distinct lifts | Supports only the reported local bridge statements; no target-reaching node closes | None to these frozen predicates; N8 remains a separate new bridge |

## 1. Normalized theorem and map convention

The downstream raw-map target remains:

```text
For every integer n>1 with n mod 16 in {7,11,15},
there exists k>=1 such that C^k(n)<n,
C(n)=n/2 for even n and C(n)=3n+1 for odd n.
```

That target is not proved or audited here. The audited local object is a positive
valuation word `a_0,...,a_(j-1)`, every `a_i>=1`, with

```text
A_0=0, A_j=sum_(i<j) a_i, E_j=A_j-j,
B_0=0, B_(i+1)=3B_i+2^A_i,
D_j(n)=3^j n+B_j, M_j=2^(A_j+1),
r_j=((2^A_j-B_j)(3^j)^(-1)) mod M_j,
tilde m_j(n)=D_j(n)/2^A_j.
```

Layer A is totalized algebra. Layer B stops at the first state `1`. A finite
prefix excludes `tilde m_k=1` only for `k<j`; its endpoint may equal `1`.

## 2. Claim and dependency ledger

### R02-C1 — `BL-PIIS-R02-01-TOTALIZED-EXACT-CYLINDER`: `AUDIT_PASS`

Necessity: induction from `D_(k+1)=3D_k+2^A_k` gives
`D_k=2^A_k tilde m_k`. Final oddness gives
`D_j==2^A_j (mod 2^(A_j+1))`; odd `3^j` is invertible, yielding exactly
`n==r_j (mod M_j)`.

Sufficiency: the final congruence gives the same congruence for `D_j`. For
`k<j`, expand

```text
D_j=3^(j-k)D_k+sum_(i=k)^(j-1)3^(j-1-i)2^A_i.
```

Because `A_j>=A_k+1` and `A_i>=A_k+1` for `i>k`, reduction modulo
`2^(A_k+1)` leaves

```text
3^(j-1-k)(3D_k+2^A_k)==0.
```

Odd invertibility, together with `-2^A_k==2^A_k (mod 2^(A_k+1))`, gives
`D_k==2^A_k (mod 2^(A_k+1))`. This also covers `k=0`, so `n` is odd.
Every `D_k` is positive; hence every quotient is a positive odd integer. Dividing
`D_(k+1)=3D_k+2^A_k` by `2^A_(k+1)` gives the recurrence, and oddness of the
next quotient gives the exact valuation `a_k`. Thus the endpoint congruence
forces every intermediate exact valuation, not merely the last one.

### R02-C2 — `BL-PIIS-R02-02-TERMINAL-AWARE-EXACT-CYLINDER`: `AUDIT_PASS`

By C1 the congruence class is exactly the totalized word. A terminalized
length-`j` prefix exists exactly when none of its pre-step states
`tilde m_k`, `0<=k<j`, is terminal. This proves both set inclusions. The filter
excludes `n=5` for word `(4,2)` because `tilde m_1=1`, retains `n=133`, and
allows the legitimate endpoint `n=5`, word `(4)`, with `tilde m_1=1`. It infers
no valuation after an endpoint.

### R02-C3 — `BL-PIIS-R02-03-DIAGONAL-STABILIZATION`: `AUDIT_PASS`

`A_(j+1)=A_j+a_j` gives `M_j | M_(j+1)`. Applying the C1 reverse propagation
to the length-`j+1` congruence gives `r_(j+1)==r_j (mod M_j)`. Also
`A_j>=j`, so the moduli are cofinal among powers of two. The least residues
satisfy `0<=r_j<M_j`; they are odd (at `j=0`, `r_0=1`; for `j>=1`, the
residue formula has an odd numerator and odd inverse). These compatible data
define one `x in Z_2`.

If `x` is the diagonal image of fixed positive integer `n`, then for all large
`j` with `M_j>n`, its least residue is exactly `n`. Conversely, eventual
`r_j=n` gives `x==n` modulo a cofinal family of powers of two and therefore
`x=n` in `Z_2`. An eventual value is odd. This is pure diagonal membership and
has no terminal or orbit conclusion.

### R02-C4 — `BL-PIIS-R02-04-INFINITE-TERMINALIZED-IMAGE`: `AUDIT_PASS`

Suppose `r_j=n` eventually and every `tilde m_k(n)!=1`. Compatibility propagates
membership from a stabilized index to every earlier cylinder; equality gives it
for every later cylinder. C1 therefore supplies every finite totalized valuation
prefix. The independent all-stage mask permits every terminalized step, so `n`
generates the infinite terminalized word.

Conversely, an infinite terminalized exact word gives every finite C1 prefix and
all-stage nonterminality. Thus `n` lies in every cylinder, the inverse-limit
point equals the diagonal image of `n`, and C3 yields eventual least-residue
stabilization. Both directions preserve one fixed positive odd `n`.

### Minimal fixed-start edge — `N6=>N7`: `AUDIT_PASS`

The imported fixed C3/N6 statement says that every fixed positive odd start
either reaches terminal state `1` or has unbounded `E_j`. A fixed positive odd
infinite nonterminal itinerary with bounded `E_j` would negate both disjuncts.
Therefore N6 alone gives N7 on exactly that domain. Deleting N5A/N5B changes
nothing; no even-start conclusion is inferred.

### Abstract-chain translation — `N5A + mask + C1 <=> N5B`: `AUDIT_PASS`

Under an infinite compatible chain with cofinal moduli and one fixed positive odd
`n`, interpret N5A as diagonal membership `x=n` and N5B as generation of the
infinite terminalized exact word. Then N5A, the all-stage nonterminal mask, and
C1 are sufficient and necessary by R02-C3/R02-C4. This translation is separate
from the fixed-start N6=>N7 edge. Its compatibility, cofinality, fixed-`n`, and
terminal assumptions must remain explicit.

Imported P7 r01 status is preserved exactly: C3/N6 passes only on fixed positive
odd starts; C4 passes only as
`3^j*2^A_j>10^j iff 2^E_j>(5/3)^j`. C4 supplies no unboundedness-to-rate edge.

## 3. Model-lifting and hostile-family assessment

- Coverage: C1 quantifies over every positive word and positive integer; C2-C4
  use every positive odd start in their stated local domains. No minimum
  representative, one-successor residue quotient, bounded horizon, or finite
  scan is used as a lift.
- Terminal bridge: totalized and terminalized semantics are separated by the
  exact finite/all-stage masks. The `(4,2)` and `(4,2,2,...)` shadows are
  excluded without deleting a terminal endpoint.
- Finite-to-infinite bridge: compatible cofinal cylinders define `x in Z_2`, but
  only eventual stabilization identifies a fixed positive integer; all-stage
  nonterminality is independently required for an infinite terminalized orbit.
- All ones: `r_j=2^(j+1)-1`, no stabilization, limit `-1 in Z_2`.
- `2^N-1`: arbitrarily long all-one prefixes use varying starts; no one fixed
  infinite positive start or uniform finite horizon is inferred.
- `(1,1,3)^infinity`: `E_(3t)=2t`, block ratio `108/125`, and `x=19/5`; no
  fixed-positive realizability or N8 conclusion is inferred.
- Scoped lifts: all `16q+r`, `r in {7,11,15}`, remain downstream. The local
  claims do not collapse `7` and `23` or claim downstream N4/F1-X coverage.

## 4. Computation and formalization assessment

All 32 frozen input identities matched size and SHA-256. A fresh execution of the
frozen author regression reproduced its output byte-for-byte with SHA-256
`a9d4c506383948410487741507518730aaad2cf113fbf4e46652f84e8a809bd8` and
reported 7,140 terminal checks and 336 compatibility checks.

An independent exact-integer falsification pass checked 3,905 positive words
(entries 1..5, lengths 1..5), 19,525 congruent lifts, 1,003,585 arbitrary-positive-
`n` equivalence cases, 3,900 nesting cases, hostile `N<=64`, and 300 periodic
prefixes. It returned `PASS`. These bounded computations support falsification
only; the universal statuses above rest on the displayed symbolic derivations.

No LP, graph certificate, SAT/SMT output, exhaustive reduction theorem, proof
assistant artifact, solver, or formalization is present. Certificate verification
is neither claimed nor applicable to this symbolic packet.

## 5. Strongest surviving result

Under the positive-word, compatible-chain, fixed-positive-odd, and two-layer
terminal assumptions stated above, the frozen r02 packet establishes the four
local equivalences, the minimal fixed-start N6=>N7 implication, and the separately
typed N5A/N5B abstract-chain translation. Evidence type is independent symbolic
exact-integer derivation with bounded falsification regressions.

It does not establish N8, checkpoint totality, N4 scoped coverage, F1-X, F1, R,
or the Collatz conjecture. The decisive unbounded-but-subcritical image cut
remains open.

## 6. Verdict and confidence limits

Package outcome: `AUDIT_PASS_NARROW_R02_TERMINAL_SCOPE`.

Calibrated proof-auditor verdict:
`proof-candidate-no-gap-found-in-this-audit`, restricted strictly to the six
frozen narrow predicates. Strongest result class: `valid-local-result`.

Confidence is limited to this independent symbolic pass over the fixed bytes.
No proof assistant checked the derivations, no second independent auditor is
imported, and no target-reaching implication or N8 argument was assessed.
Artifact identity validation and finite regression success are not theorem proof.

## 7. Minimal next action

Return this immutable fixed audit pass to `collatzproof`. Under the governed loop,
only the fixed narrow pass is eligible for downstream readiness assessment. Any
readiness role must keep N8 and every target-reaching node open and must not treat
this package as checkpoint totality or a Collatz proof.

## Fixed boundary at end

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
