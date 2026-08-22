# P7 independent symbolic audit — P1 N8 PD canonical-core r01 per-period envelope

Package outcome: `AUDIT_PASS_NARROW_PD_CORE_R01_ENVELOPE_LEMMAS`.

## Findings ordered by severity

No actionable P0, P1, P2, or P3 defect was found in C1, C2, C3, or the exact conditional edge within this audit. The empty-threshold branch is essential: `M_p` is used only when its defining set is nonempty; an empty set excludes that period directly by C1/C2.

| Severity | Location | Claim | Failure or evidence | Counterexample/test | Impact | Repair |
|---|---|---|---|---|---|---|
| None | C1, C2, C3, EDGE | Exact per-period envelope lemmas and typed conditional implication | The symbolic derivations below preserve positivity, full-core scope, arbitrary unbounded `p`, the empty/nonempty branch, and one-way projection semantics | terminal `(2)`, rational rotations, all-ones, `(2,2)`, `p=1`, `2^N-1`, `E_70(3)<2<=E_71(3)`, empty `M_p`, `(p,m)=(71,3)` projection witness, starts `7,23` | Supports only narrow necessary and per-fixed-period finite-reduction results; all target obligations remain open | None to the four fixed audit objects; a new uniform-family rejection theorem is still required |

## 1. Normalized theorem and map convention

The raw map is

```text
C(n)=n/2  if n is even,
C(n)=3n+1 if n is odd,
```

with state `1` terminal. On the imported exact nonterminal cycle domain the ordered word records the odd-only transitions

```text
2^b_i m_(i+1)=3m_i+1,
v2(3m_i+1)=b_i.
```

For arbitrary finite unbounded `p>=2`, a source core is a positive primitive ordered word with every `b_i>=1`, the displayed `A_i,B_i,A,B,d,m_i` recurrences, and all six separate canonical predicates in the launch prompt. The new claims are universal only over this already-assumed core domain.

C1 claims the rational sandwich

```text
rho_p <= 2^A/3^p
      = product_(i<p)(1+1/(3m_i))
      <= E_p(m).
```

C2 claims a finite exact candidate-minimum reduction for each separately fixed `p`, with an explicit empty/nonempty threshold-set case split. C3 is an initial valuation-one-run congruence. EDGE is conditional on the still-open all-period uniform rejection premise. None is an existence theorem for a core.

## 2. Claim and dependency ledger

### C1 — `LEM-PD-CORE-R01-01-DISTINCT-STATE-ENVELOPE`: `AUDIT_PASS`

Let `S={a in Z:2^a>3^p}`. It is nonempty because `d>0` gives `2^A>3^p`, and it is bounded below (indeed every member is positive), so `a_p=min S` exists. Since integer `A` belongs to `S`, `a_p<=A`; positivity of `3^p` preserves direction and gives `rho_p<=2^A/3^p`.

The equality is exactly the fixed imported product identity at the positive nonterminal exact-cycle scope:

```text
2^A=3^p product_(i<p)(1+1/(3m_i)).
```

The fixed imported primitive/minimum result gives `p` distinct positive odd states and a unique minimum. Sort them as `s_0=m<s_1<...<s_(p-1)`. Distinct odd integers differ by at least two, hence `s_r>=m+2r`. The function `f(x)=1+1/(3x)` is positive and strictly decreasing for `x>0`, so `f(s_r)<=f(m+2r)` termwise; multiplying positive factors preserves direction. Reindexing the cycle product by the sorted set gives the final inequality.

The augmentation is lossless because forgetting appended fields recovers the full word and every core predicate. Sorting discards order only in the optional necessary-condition projection. No reverse decoder or existence implication is used.

### C2 — `LEM-PD-CORE-R01-02-PER-PERIOD-FINITE-MINIMUM-BOUND`: `AUDIT_PASS`

Fix one arbitrary finite `p>=2` and define

```text
S_p={odd m>=3:E_p(m)>=rho_p}.
```

Each factor of `E_p(m)` strictly decreases with `m>0`; a finite product of positive factors therefore strictly decreases, including on odd `m`. Every factor tends to one, so the finite product tends to one. Minimality of `a_p` gives

```text
2^(a_p-1)<3^p<2^a_p,
```

where equality on the left is impossible by unique prime factorization; hence `1<rho_p<2`.

If `S_p` is empty, C1 immediately excludes a core at period `p`; no maximum is formed. If `S_p` is nonempty, convergence to `1<rho_p` makes `S_p` finite, so

```text
M_p=max S_p
```

exists. Exact computability uses only integer powers and rational products: scan odd `m` until the first exact comparison `E_p(m)<rho_p`; strict monotonicity and the limit prove termination. Every core minimum belongs to `S_p` by C1 and therefore satisfies `3<=m<=M_p`.

The imported minimum normalization supplies `b_0=1`. Exact transition gives `2m_1=3m+1` with odd `m_1`, hence `3m+1=2 mod 4` and `m=3 mod 4`. This is additional pruning inside a fixed period. It gives neither a bound on `p` nor one finite set across all periods.

### C3 — `LEM-PD-CORE-R01-03-INITIAL-ONE-RUN-CONGRUENCE`: `AUDIT_PASS`

Interpret “the first `ell` valuations are one” exactly as `b_0=...=b_(ell-1)=1`, with `ell>=0`. Iterating

```text
m_(j+1)=(3m_j+1)/2
```

gives, by induction for every `0<=j<=ell`,

```text
m_j+1=3^j(m+1)/2^j.
```

At `j=ell`, `m_ell` is odd, so `m_ell+1` is divisible by two. Thus `2^(ell+1)` divides `3^ell(m+1)`; since `3^ell` is odd,

```text
m=-1 mod 2^(ell+1).
```

The `ell=0` base is just oddness of `m`. For `ell>=1` the result is a per-period pruning congruence. It neither bounds `ell` nor creates well-founded descent; `m=2^N-1` realizes arbitrarily long prefixes.

### EDGE — exact conditional AND implication: `AUDIT_PASS`

The exact typed premise is read with C2's explicit branch semantics:

```text
C1
AND C2 (empty S_p excludes p; otherwise M_p=max S_p)
AND OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION [open,
    quantified over every p with nonempty S_p and every odd m=3 mod 4, m<=M_p]
=> OBL-PD-R01-CANONICAL-CORE-EMPTY [open].
```

Assume a core exists. Its period has nonempty `S_p` by C1, so C2 defines `M_p`; its minimum is odd, `3 mod 4`, and at most `M_p`. Exact odd-only dynamics from `m` determines the valuation word. The open uniform premise says this exact candidate fails at least one of return at `p`, every strict-prefix-minimum predicate, primitivity, or another full core predicate, contradicting the assumed full core. If `S_p` is empty, C1 already contradicts core existence and the open premise is not invoked. This covers every arbitrary unbounded `p` without assigning an undefined maximum to an empty set.

The implication is valid only conditionally. This audit neither proves nor assumes the uniform premise.

## 3. Model lifting, hostile families, and proof boundary

- Coverage is exact only from a full canonical core to its lossless augmentation. The optional `(p,m,E_p)` projection is one-way and cannot establish core existence.
- Transition semantics and the product identity are imported only at their fixed positive nonterminal exact-cycle scope. The terminal `(2)` has `B=d` and remains excluded.
- `(1,1,3)` has `B/d=19/5`; rotations have `B=19,31,49`. No positivity-only or unchanged-`B` rotation argument is used.
- All-ones has `d=-B<0` and `x=-1`; sign is not dropped. `(2,2)` is a proper power of terminal `(2)` and is excluded through the fixed descent/lifts.
- `p=1` supplies no induction or period bound for `p>=2`.
- `2^N-1` has `N-1` valuation-one transitions with states `3^j 2^(N-j)-1`, strictly increasing for `0<=j<N-1`. It satisfies C3's congruence and refutes any bounded-run interpretation, not C3 itself.
- Starts `7` and `23` share initial valuations `1,1` but have different later drops. C3 predicts neither valley behavior nor descent.
- Exact products give `E_70(3)<2<=E_71(3)`. Since `1<rho_p<2`, `m=3` passes the envelope for every `p>=71`; the envelope cannot be a universal period sieve.
- `(p,m)=(71,3)` passes the envelope while its deterministic orbit is `3->5->1`; this is an explicit projection nondecoder witness.
- Empty threshold sets are handled by direct exclusion; no undefined `max(empty)` is used.
- The p<=14 and p<=200 author outputs remain bounded and uncertified. No finite-to-infinite lifting theorem, period cap, compactness, or induction over `p` is present.
- Uniform-family rejection, canonical-core emptiness, both N8 exclusions, N8, N4, N1, N2, N3, F1-X, F1, F0, and R remain open.

## 4. Computation and formalization assessment

All 40 prompt-bound paths matched exact size and SHA-256. Both raw JSONL registries parsed as 37 and 28 complete objects and ended in the expected `t_5e9a253a` `GO` events. Preflight found no existing same-lineage r01 audit run and no active same-lineage outcome request.

An independent arbitrary-precision integer/`Fraction` regression had zero failures. It checked exact `rho_p` and threshold boundaries through `p=200`; reproduced the 14 empty threshold periods, `M_200=12625`, and 11,974 envelope-admissible `m=3 mod 4` starts; checked C3 for every odd `3<=m<100000`; checked 8,255 hostile-family states through `N=128`; and scanned 335,916 words with `2<=p<=7`, `1<=b_i<=6`. The word scan found no arithmetic-source or full-core hit, so it supplies no positive universal evidence. The symbolic derivations, not the bounded regressions, support the audit statuses. The 11,974 count checks only the envelope threshold construction; it does not independently certify the author's deterministic p<=200 rejection scan.

No LP, graph, SAT/SMT, exhaustive finite reduction, solver certificate, proof-assistant artifact, or formalization is present. Certificate verification is inapplicable. Manifest validation is identity/completeness evidence only.

## 5. Strongest surviving result

Under the fixed positive primitive minimum-normalized exact-cycle assumptions, every core satisfies the distinct-state rational envelope C1. For each separately fixed arbitrary finite `p`, C2 gives an exactly computable finite candidate-minimum set (or excludes that period when the set is empty), and C3 gives an exact auxiliary initial-run congruence. Together with the still-open uniform-family rejection premise, C1/C2 imply canonical-core emptiness.

Evidence type: independent symbolic exact-arithmetic audit with bounded falsification regressions. This is a `valid-local-result`. It does not establish the open uniform premise or canonical-core emptiness.

## 6. Verdict and confidence limits

Package outcome: `AUDIT_PASS_NARROW_PD_CORE_R01_ENVELOPE_LEMMAS`.

Calibrated proof-auditor verdict: `proof-candidate-no-gap-found-in-this-audit`, restricted to C1, C2, C3, and the exact conditional edge. Strongest result class: `valid-local-result`.

Confidence is limited to this independent symbolic pass over fixed bytes. No proof assistant or second independent auditor checked the derivations. Exact bounded regression, matching author-side bounded counts, hash agreement, and package validation are not theorem proofs. The decisive open cut remains `OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION` for arbitrary unbounded `p`.

## 7. Minimal next action

Return this immutable audit pass to `collatzproof`. The controller may route only the fixed C1/C2/C3 statements and conditional edge, with this fixed evidence, to readiness. Readiness must retain uniform-family rejection, canonical-core emptiness, both N8 branch exclusions, N8, and every target-reaching theorem as open.

## Fixed boundary at end

```text
p3_admissible=false
p3_started=false
integration_started=false
OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION=open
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
