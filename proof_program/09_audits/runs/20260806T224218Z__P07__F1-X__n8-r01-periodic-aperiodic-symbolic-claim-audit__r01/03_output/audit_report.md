# P7 independent symbolic audit — P1 N8 r01 periodic/aperiodic survivor

Package outcome: `AUDIT_PASS_NARROW_N8_R01_SPLIT`.

## Findings ordered by severity

No actionable P0, P1, P2, or P3 defect was found in the four frozen narrow audit objects within this pass.

| Severity | Location | Claim | Failure or evidence | Counterexample/test | Impact | Repair |
|---|---|---|---|---|---|---|
| None | `BL-N8-R01-01`, `BL-N8-R01-02`, `BL-N8-R01-03`, exact AND edge | Exact prefix budget; forward periodic-tail compiler; exhaustive split | The exact symbolic derivations below preserve all stated domains and quantifiers | `2^N-1`, all-ones `-1 in Z_2`, `(4,2)`, `(4,2,2,...)`, `(1,1,3)^∞`, `(3,1,1)`, `7` vs `23`, terminal period `(2)` | Supports only narrow local reduction statements; neither branch exclusion nor N8 closes | None to these fixed statements; new proofs are still required for both open branch obligations |

## 1. Normalized theorem and map convention

The raw map is

```text
C(n)=n/2  if n is even,
C(n)=3n+1 if n is odd.
```

For one fixed positive odd `n`, before terminality,

```text
m_0=n,
m_k>1 for every k>=0,
a_k=v2(3m_k+1)>=1,
m_(k+1)=(3m_k+1)/2^a_k,
A_j=sum_(i<j)a_i,
E_j=A_j-j,
B_0=0,
B_(i+1)=3B_i+2^A_i,
2^A_j*m_j=3^j*n+B_j.
```

The unaudited target remains:

```text
N8: no fixed scoped positive odd n=16q+r>1, r in {7,11,15},
has an infinite nonterminal exact itinerary with E_j unbounded and
3^j*2^(j+E_j)<=10^j for every j>=1.
```

State `1` is terminal. A finite prefix permits endpoint `m_j=1` but no later valuation; an infinite itinerary requires all-stage nonterminality independently.

## 2. Claim and dependency ledger

### A1 — `BL-N8-R01-01`: `AUDIT_PASS`

For `j>=1`, `e=0` is admissible because `6^j<10^j`, while only finitely many `e` satisfy the inequality, so `U_j` exists and is finite. Since each `a_i>=1`, `E_j>=0`. Exact division by `6^j` gives

```text
3^j*2^(j+E_j)<=10^j  iff  2^E_j<=(5/3)^j.
```

Because `U_j` is the largest nonnegative integer exponent meeting that same inequality, this is equivalent in both directions to `E_j<=U_j`. Monotonicity of `2^e` supplies the converse for every lower integer exponent.

Let `alpha=log_2(5/3)`. Then the exact real-order identity is

```text
U_j=floor(j*alpha).
```

The equality boundary causes no ambiguity: the floor/max identity is valid even at equality; additionally `2^e=(5/3)^j` is impossible for positive `j` by unique prime factorization. Since `1<5/3<2`, `0<alpha<1`, hence

```text
floor((j+1)alpha)-floor(j alpha) in {0,1}.
```

This is an exact recoding only. It supplies no positive-image theorem and no N8 conclusion.

### A2 — `BL-N8-R01-02`: `AUDIT_PASS`

Let a hypothetical N8 witness have an eventually periodic valuation tail starting at `J` with positive period word `w=(b_0,...,b_(p-1))`, `p>=1`, and let `x=m_J`. Write

```text
A=sum_(i<p)b_i,
B_0=0,
B_(i+1)=3B_i+2^(sum_(h<i)b_h),
B=B_p.
```

Induction through the block gives the correctly indexed affine formula

```text
m_(J+p)=(3^p*x+B)/2^A.
```

For block-boundary states `x_k=m_(J+kp)`, exact repetition yields

```text
2^A*x_(k+1)=3^p*x_k+B.
```

Set `q=2^A/3^p`. Reversing this equality and iterating gives in `Q_2`

```text
x_0=q^K*x_K-(B/3^p)*sum_(i=0)^(K-1)q^i.
```

Every `x_K` is an odd positive integer, so `v2(x_K)=0`, while `v2(q^K)=KA`; therefore `q^K*x_K -> 0` in `Q_2`. Also `|q|_2=2^(-A)<1`, so the geometric sum converges in the correct direction. Thus

```text
x=B/(2^A-3^p)
```

in `Q_2`. Both sides are rational and `Q -> Q_2` is injective, so this is the same identity in `Q`. Here `B>0`; actual `x>0` forces `d=2^A-3^p>0`. Actual all-stage nonterminality gives `x` an odd integer greater than `1`, hence `d|B`.

Substitution into the one-block affine formula gives `m_(J+p)=x`; this is a genuine returning state, not only a repeated label. Every within-block exact valuation and every nonterminal state is copied from the actual source itinerary, so no cycle is assumed to prove those predicates.

At indices `J+kp`, `A_(J+kp)=A_J+kA`. The source every-`j` inequality gives, for all admissible unbounded `k`,

```text
(3^J*2^A_J/10^J) * (3^p*2^A/10^p)^k <= 1.
```

The first factor is fixed and positive. If the block factor exceeded `1`, the left side would eventually exceed `1`; hence necessarily `3^p*2^A<=10^p`. For `J=0`, use `k>=1`; the conclusion is unchanged. No rotation or local period prefix is asserted subcritical, and no arbitrary tuple is decoded back to an N8 witness. No period bound is supplied.

### A3 — `BL-N8-R01-03` split: `AUDIT_PASS`

For every one infinite valuation word, “eventually periodic” and “not eventually periodic” are exhaustive and disjoint predicates. The periodic branch retains the original `n`, prefix through `J`, exact states, terminal mask, unbounded `E`, and every-`j` ledger while A2 additionally emits a finite tuple. The aperiodic branch retains the original witness unchanged and adds only non-eventual-periodicity.

The finite tuple loses the original prefix and its local slack when viewed alone; this loss is harmless only in the forward/exclusion direction. Accordingly, the periodic branch is an unbounded finite Diophantine witness schema, not a finite reduction, while the aperiodic branch is merely the N8 counterexample schema narrowed by an explicit non-eventual-periodicity predicate.

### Exact AND edge: `AUDIT_PASS`

Assume A2 and both open branch exclusions. A hypothetical N8 witness lies in exactly one branch. If periodic, A2 produces every predicate forbidden by `OBL-N8-R01-PERIODIC-DIVISIBILITY`. If aperiodic, the original fixed scoped witness is forbidden by `OBL-N8-R01-APERIODIC-IMAGE`. Both alternatives contradict their respective assumptions, so N8 follows conditionally. The implication direction is correct and the periodic obligation is broad enough to forbid every tuple produced by A2.

This audit does not establish either branch exclusion. The edge is conditional, not a closure of N8.

## 3. Model-lifting and hostile-family assessment

- Coverage: A1 and A2 are universal at their stated fixed-start domains; A3 restricts only after preserving the original start. No lift `16q+r` is replaced by `r`.
- `2^N-1`: starts varying with `N` realize arbitrarily long all-one valuation prefixes; no fixed infinite positive trajectory or bounded period is inferred.
- Positive image: all-one cylinder residues tend to `-1 in Z_2`, not a stabilized positive integer. A2 instead starts from one actual positive integer and uses only its exact tail.
- Terminal scope: `(4,2)` is totalized from `5` but terminalized only through `(4)`; `133` realizes `(4,2)`. The terminal period `(2)` gives `x=1` and is excluded only by all-stage nonterminality/`x>1`.
- Unbounded is not rate: `(1,1,3)^∞` has `A=5`, `B=19`, block ratio `108/125`, and rational `19/5`; it is not an integer tail state.
- Every-`j`: rotation `(3,1,1)` has prefix ratios `12/5`, `36/25`, and `108/125`; only the final block is subcritical. A2 uses block subcriticality solely as a necessary consequence.
- Lift completeness: `7` and `23` share residue `7 mod 16` but have prefixes `(1,1,2,3)` and `(1,1,5)`. A3 preserves all lifts.
- Roundtrip: the rational fixed-point identity supplies return only after the source itinerary has separately supplied positivity, integrality, exact valuations, and nonterminality. Divisibility alone is never promoted.
- Target boundary: candidate correctness, both exclusions, N8, N4, N1, N2, N3, F1-X, F1, F0, and R remain distinct nodes.

## 4. Computation and formalization assessment

All 35 frozen identities matched exact size and SHA-256. Both live registries parsed from raw bytes with exactly 31 and 22 JSON objects. Preflight found no existing r01 audit run and exactly one active v2 launch request.

An independent Python exact-integer/fraction pass used no floating arithmetic. It checked A1 boundaries for `1<=j<=512` over 98,065 equivalence cases; the affine indexing on 97,655 words and 292,965 evaluations; all hostile fixtures; 127 starts `2^N-1` for `2<=N<=128`; and all 228,379 subcritical positive period compositions with `p<=12`. The bounded period scan reproduced 159,657 positive denominators and found no positive integer `x`, but this horizon has no universal force.

No LP, graph, SAT/SMT, exhaustive finite reduction, proof-assistant artifact, solver certificate, or formalization is present. Certificate verification is inapplicable. The universal statuses above rest on the displayed symbolic derivations, not the bounded scans or package validation.

## 5. Strongest surviving result

Under the frozen fixed-positive-odd, exact odd-only, all-stage nonterminal, and every-`j` assumptions, A1 is an exact budget recoding; every eventually periodic valuation tail of a hypothetical N8 witness compiles forward to the stated exact returning Diophantine tuple with positive denominator and necessary block inequality; and the exhaustive periodic/aperiodic split plus the two separately open branch exclusions conditionally implies N8.

Evidence type: independent symbolic exact-arithmetic audit with bounded falsification regressions. This is a `valid-local-result`; it is not N8.

It does not establish either branch exclusion, a period bound, a finite reduction, N8, N4, checkpoint totality, F1-X, F1, F0, R, or the Collatz conjecture.

## 6. Verdict and confidence limits

Package outcome: `AUDIT_PASS_NARROW_N8_R01_SPLIT`.

Calibrated proof-auditor verdict: `proof-candidate-no-gap-found-in-this-audit`, restricted to the fixed A1/A2/A3 statements and exact conditional edge. Strongest result class: `valid-local-result`.

Confidence is limited to this independent symbolic pass over the fixed bytes. No proof assistant or second independent auditor checked the derivations. Finite regressions, hash agreement, and package validation are not theorem proof. Both branch obligations and N8 remain open.

## 7. Minimal next action

Return the immutable fixed audit pass to `collatzproof`. The controller may route the fixed narrow pass to readiness, where the decisive open cut must remain the conjunction of the periodic-divisibility and aperiodic-image obligations. Only this bounded audit pass, not N8 or any target-reaching theorem, is eligible for that transition.

## Fixed boundary at end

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
