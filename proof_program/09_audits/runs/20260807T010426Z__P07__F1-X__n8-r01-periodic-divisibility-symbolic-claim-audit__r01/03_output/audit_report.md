# P7 independent symbolic audit — P1 N8 r01 periodic-divisibility arithmetic normal form

Package outcome: `AUDIT_PASS_NARROW_PD_R01_NORMALIZATION`.

## Findings ordered by severity

No actionable P0, P1, P2, or P3 defect was found in the frozen narrow P1–P4 normalization claims within this audit.

| Severity | Location | Claim | Failure or evidence | Counterexample/test | Impact | Repair |
|---|---|---|---|---|---|---|
| None | `BL-PD-R01-01` through `BL-PD-R01-04`, exact AND edge | Arithmetic roundtrip, derived budget, primitive/minimum normalization, selected-scope existence equivalence | The exact symbolic derivations below preserve the fixed domains, terminal convention, and arbitrary unbounded period | `(2)`, `(1,1,3)`, all rotations, all-ones, `(2,2)`, non-palindromic powers, `p=1`, `2^N-1`, exact bounded regressions | Supports only a narrow local normalization/equivalence result; canonical-core emptiness and every target node stay open | None to these fixed statements; a new proof of canonical-core emptiness is still required |

## 1. Normalized theorem and map convention

The raw map is

```text
C(n)=n/2  if n is even,
C(n)=3n+1 if n is odd.
```

A positive ordered word records one odd-only cycle candidate via

```text
A_0=0, A_i=sum_(h<i)b_h, A=A_p,
B_0=0, B_(i+1)=3B_i+2^A_i, B=B_p,
d=2^A-3^p, x=B/d,
m_i=(3^i x+B_i)/2^A_i.
```

The selected source counterexample predicate quantifies existentially over arbitrary finite, unbounded `p>=1` and positive ordered words, and requires `d>0`, an odd integer `x>1`, exact ordered valuations, every represented state greater than `1`, exact return, and `3^p*2^A<=10^p`.

The canonical target is a primitive positive word at arbitrary finite, unbounded `p>=2` satisfying

```text
d>0, d|B, B>d,
3^j B+B_j d > 2^A_j B  for every 1<=j<p.
```

The audited narrow theorem is existence equivalence between these two selected periodic families. It is not canonical-core emptiness and has no direct implication to N8 or Collatz.

The `p=1` source boundary is empty: `B=1`, while exact return gives `d x=B=1`; `d>0` and integer `x>1` are impossible. Equivalently, the P1 arithmetic premises would require `1=B>d>0` and `d|1`, forcing `d=1` and contradicting `B>d`. Thus target restriction `p>=2` loses no source counterexample.

## 2. Claim and dependency ledger

### P1 — `BL-PD-R01-01-ARITHMETIC-ROUNDTRIP`: `AUDIT_PASS`

Assume only a positive word of arbitrary `p>=1` with `d>0`, `d|B`, and `B>d`. The recurrence gives odd `B`; `d=2^A-3^p` is odd. Since `B=d x`, integral `x` is odd and `x>1`.

For each `0<=i<=p`, let `D_i` be the exact suffix offset. Affine composition gives, including both endpoints,

```text
B=3^(p-i)B_i+2^A_i D_i,
3^iB+B_i d=2^A_i(3^iD_i+B_i 2^(A-A_i)).
```

The left side is divisible by `d` because `d|B`; the second identity makes it divisible by `2^A_i`; and `gcd(d,2^A_i)=1`. Hence

```text
m_i=(3^iB+B_i d)/(d 2^A_i)
```

is integral. Its numerator and denominator are positive. Direct recurrence subtraction gives

```text
3m_i+1=2^b_i m_(i+1).
```

If `m_i` were even, the left side would be odd while the right side is even, so every `m_i` for `i<p` is odd; `m_p=x` is already odd. Since `m_(i+1)` is odd, `v2(3m_i+1)=b_i` exactly. The identity `d x=B` is equivalent to `2^A x=3^p x+B`, so `m_p=x`.

If some represented state were `1`, exact valuation there would be `2` and the deterministic odd-only successor would again be `1`; propagating around the finite return forces `x=1`, contrary to `B>d`. Thus every represented state is an odd integer greater than `1`. No prefix predicate was omitted, and all quantifiers retain arbitrary unbounded `p`.

### P2 — `BL-PD-R01-02-BUDGET-REDUNDANCY`: `AUDIT_PASS`

For the reconstructed nontrivial positive exact cycle,

```text
2^b_i m_(i+1)=3m_i(1+1/(3m_i)).
```

Multiplication over the closed block cancels the same positive state product on both sides and yields

```text
2^A=3^p product_(i<p)(1+1/(3m_i)).
```

Every state is an odd integer greater than `1`, hence at least `3`; therefore each factor is at most `10/9` and

```text
3^p 2^A=9^p product_(i<p)(1+1/(3m_i))<=10^p.
```

Equality would require every state to equal `3`, but the exact odd-only successor of `3` is `5`. The inequality is in fact strict, although only the non-strict source budget is needed. This claim derives the budget after exact nonterminal return; it supplies no independent cycle exclusion.

### P3 — `BL-PD-R01-03-PRIMITIVE-MINIMUM-NORMALIZATION`: `AUDIT_PASS`

If `w=u^q`, let `u` have length `r`, exponent sum `C`, and one-block map `f(z)=alpha z+beta`, where `alpha=3^r/2^C>0`. Unique factorization gives `alpha!=1`. For either `0<alpha<1` or `alpha>1`, the exact affine iterate identity is

```text
f^q(z)-z=(alpha^q-1)(z-x_*),
```

where `x_*` is the unique fixed point of `f`. Thus `f^q(x)=x` and `alpha^q!=1` imply `x=x_*` and `f(x)=x`; no limiting argument is used. Exact valuations, positivity, nonterminality, and return on `u` are copied from the first source traversal. If the source block ratio is retained directly, `R(w)=R(u)^q<=1` implies `R(u)<=1`; alternatively P2 re-derives it. Repeated proper-power descent strictly reduces finite word length and terminates at a primitive root without a period bound.

For a primitive exact cycle, states are distinct. If `m_i=m_j` with `0<=i<j<p`, determinism gives a state shift period `r=j-i`. Exact return extends the state and valuation sequence with period `p`; shifting forward by multiples of `p` propagates the `r`-period to every index. Therefore the valuation word has period `gcd(p,r)<p`, making it a proper power, contradiction. A cyclic rotation of a primitive word is primitive because a power decomposition of a conjugate rotates back to a power decomposition of the original word.

The finite distinct state set has a unique minimum. Rotate index `i` to that minimum. Denominator `d` is invariant and the exact rotated offset is

```text
B^(i)=(3^iB+B_i d)/2^A_i=d m_i,
```

so the rotated start is `B^(i)/d=m_i`; no unchanged-`B` identification is made. At the minimum `m`, its successor is at least `m`, so

```text
2^b_0=(3m+1)/m_1 <= 3+1/m <4,
```

and positive integral `b_0` equals `1`. For every `1<=j<p`, uniqueness of the minimum gives `m_j>m_0`; substituting the exact state formulas and multiplying by positive denominators yields

```text
3^jB+B_jd>2^A_jB.
```

The deleted traversal multiplicity `q` and rotation index `i` are finite lift data. Repeating the primitive block and rotating back recovers the original ordered traversal and distinguished start exactly.

### P4 — `BL-PD-R01-04-CANONICAL-EQUIVALENCE`: `AUDIT_PASS`

Forward: a selected source counterexample already has exact return, hence `d x=B`; with `d>0` and integer `x>1`, this gives `d|B` and `B>d`. The `p=1` case is impossible as shown above. P3 descends any proper power and rotates the resulting primitive exact cycle to its unique minimum, preserving all predicates and producing every target inequality.

Reverse: a canonical core has precisely P1's arithmetic premises. P1 reconstructs positive odd exact nonterminal states and exact return; P2 derives the source block budget. Primitivity and minimum normalization are harmless extra target predicates, and `p>=2` is allowed by the source. Thus the canonical word itself is a source witness (`q=1`, rotation index `0`); no core-emptiness premise, no no-cycle theorem, and no reverse A2 decoder is used.

Therefore, at only the selected periodic scope,

```text
selected-obligation counterexample exists
iff canonical primitive minimum-normalized arithmetic core is nonempty.
```

### Exact candidate DAG edge: `AUDIT_PASS`

The exact implication is

```text
P1 AND P2 AND P3 AND OBL-PD-R01-CANONICAL-CORE-EMPTY
=> OBL-N8-R01-PERIODIC-DIVISIBILITY.
```

P4 is the proved equivalence assembled from P1–P3. The edge has AND semantics and does not prove its open emptiness premise.

## 3. Model-lifting and hostile-family assessment

- Coverage is exact only for the selected periodic tuple family. Every source witness maps to a primitive minimum rotation, and every core reconstructs a source witness.
- Transition soundness follows at every represented state from exact integrality, oddness, and `v2(3m_i+1)=b_i`; no residue representative stands for unverified lifts.
- Terminal semantics is explicit: `B>d` gives `x>1`, and deterministic exact return excludes state `1` anywhere.
- The quotient losses are only finite traversal multiplicity and cyclic rotation; `q` and `i` provide exact finite lifts. There is no finite-to-infinite period reduction.
- `w=(2)` gives `A=2,B=1,d=1,x=1` and is excluded by `B>d`/nonterminality.
- `w=(1,1,3)` gives `A=5,B=19,d=5,x=19/5`; positivity and favorable block ratio do not replace divisibility.
- Its rotations have `B=19,31,49`; `(3,1,1)` has prefix ratios `12/5,36/25,108/125`. Rotation must transform `B`, and the final block budget is not an every-prefix statement.
- All-ones has `d=-B<0,x=-1` despite divisibility. All-two words have `x=1`. Bare divisibility is insufficient.
- `(2,2)` descends to `(2)`; 1,020 exact proper-power regressions, including non-palindromic `(1,2,3)^3`, matched the root fixed point. The symbolic affine proof, not the scan, supplies universality.
- The `p=1` boundary is empty by exact arithmetic, not by bounded enumeration.
- Primitive distinctness and strict minimum inequalities are asserted only after the proper-power contradiction is established.
- The block budget is automatic and nonexclusionary after exact return.
- The exact `p<=12` predecessor scan and this audit's bounded checks have no universal force.
- For shortcut Collatz, starts `2^N-1` retain arbitrarily long all-odd increasing prefixes. Exact checks through `N=128` replayed the formula. P1–P4 impose no bounded state, correction, block length, or period reduction, so this family does not refute the narrow normalization; it forbids any stronger bounded-lifting interpretation.
- Candidate correctness, canonical-core emptiness, the periodic exclusion, the aperiodic sibling, N8, N4, N1, N2, N3, F1-X, F1, F0, R, and root release remain separate.

## 4. Computation and formalization assessment

All 33 fixed paths matched their exact SHA-256 values and all specified sizes. Both live registries parsed from raw bytes with exactly 34 and 25 complete JSON objects; their final events are the expected `t_27b29363` `GO` launch events. Preflight found no existing r01 audit run and no active same-lineage request.

An independent Python exact-integer/`Fraction` pass used no floating arithmetic. It checked 97,655 words (`1<=p<=7`, `1<=b_i<=5`), 756,835 endpoint-inclusive suffix/prefix identities, 659,180 rotations, 97,655 exact rational product cancellations, 1,020 proper-power identities, the `p=1` boundary through `b=64`, and 8,384 `2^N-1` formula states through `N=128`. No regression failure occurred. No word in that bounded scan met all three P1 premises, so P1's universal status rests on the displayed symbolic proof, not empirical hits or vacuity.

No LP, graph, SAT/SMT, exhaustive finite reduction, solver certificate, proof-assistant artifact, or formalization is present. Certificate verification is inapplicable. Package validation proves identity and completeness only.

## 5. Strongest surviving result

Under the positive ordered-word definitions and exact odd-only valuation semantics induced by the raw map, P1 reconstructs an exact nontrivial positive cycle from `d>0,d|B,B>d`; P2 derives the source budget; P3 validly removes proper-power traversals and selects a unique minimum rotation with exact lift data; and P4 gives a bidirectional existence equivalence with the primitive minimum-normalized arithmetic core for arbitrary unbounded period.

Evidence type: independent symbolic exact-arithmetic audit with bounded falsification regressions. This is a `valid-local-result`. It does not establish canonical-core emptiness.

It does not establish the selected periodic exclusion, the aperiodic sibling, N8, N4, checkpoint totality, F1-X, F1, F0, R, or the Collatz conjecture.

## 6. Verdict and confidence limits

Package outcome: `AUDIT_PASS_NARROW_PD_R01_NORMALIZATION`.

Calibrated proof-auditor verdict: `proof-candidate-no-gap-found-in-this-audit`, restricted to P1–P4 and the exact conditional edge. Strongest result class: `valid-local-result`.

Confidence is limited to this independent symbolic pass over fixed bytes. No proof assistant or second independent auditor checked the derivations. Exact bounded regressions, hash agreement, and package validation are not theorem proofs. The decisive open cut remains `OBL-PD-R01-CANONICAL-CORE-EMPTY` at arbitrary unbounded `p`.

## 7. Minimal next action

Return this immutable fixed audit pass to `collatzproof`. The controller may route only the fixed P1–P4 normalization result and its fixed evidence to readiness. Readiness must retain canonical-core emptiness, both N8 branch exclusions, N8, and every target-reaching node as open.

## Fixed boundary at end

```text
p3_admissible=false
p3_started=false
integration_started=false
OBL-PD-R01-CANONICAL-CORE-EMPTY=open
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
