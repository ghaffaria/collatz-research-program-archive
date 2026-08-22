# P1 discovery packet — E3P all-period obstruction-first tournament

## 1. Target lock

- Target: `E3P-ALL-UNBOUNDED-PERIODS-v1`.
- Map: `S(u)=(3u+1)/2^v2(3u+1)` on positive odd integers.
- Ordered quantifiers: exclude every positive nonterminal primitive minimum-normalized cycle for every finite minimal period `p>=1`, without a chosen upper cutoff on `p`.
- Out of scope: `E3A-FIXED-POSITIVE-APERIODIC-ESCAPE-v1`; it remains `OPEN`.
- Negation: there exists a positive nonterminal primitive S-cycle of some finite period.
- Acceptance: a genuine all-`p` theorem, a strictly easier intermediate lemma, or a scoped symbolic no-go for a meaningful live extension subclass.

## 2. Morphology and initial DAG

The burden is mixed universal/existential and nonuniform:

```text
forall p>=1,
  forall primitive minimum-normalized real period-p cores,
    contradiction.
```

Current Route D/E instead proves

```text
forall fixed p>=1,
  exists a finite set K_p,
  forall real period-p cores, minimum(core) in K_p.
```

The decisive quantifier exchange is invalid without a uniform theorem. Factorwise sorting discards transition order, exact closure divisibility, and correlations between survivor spacing and valuations. Synchronizing `L=p` keeps actual-integer survival but still produces an infinite family of separately finite sets.

```text
E3P
├── exact canonicalization and closure                         [imported local]
├── fixed-p Route-D/Route-E reductions                        [imported local]
└── one simultaneous all-p exclusion/finitization theorem     [OPEN]
```

## 3. Representation tournament

| ID | Candidate mechanism | Exact promised advantage | Cheapest decisive test | Decision |
|---|---|---|---|---|
| C1 | uniform positive lower bound on `alpha_p-p log_2 3` | uniform lower mass requirement on `sum 1/y_i` | irrational rotations make the ceiling gap arbitrarily small along integer `p`; no uniform positive bound follows | `REF` as stated |
| C2 | use only primitive/minimum/distinctness plus unordered closure product | force a cumulative deficit growing in `p` | ordering is absent from the product identity; the existing `E_p(3)>=2` for `p>=71` shows the magnitude-only relaxation remains permissive | `REF` for magnitude-only subclass |
| C3 | joint transition/permutation/divisibility invariant | retain exact order and make `d=2^A-3^p` incompatible with return | no derived invariant or strict easier obligation; current statement is a research direction, not a theorem | `REWORK/OBL` |
| C4 | adaptive/multiscale survival depth with factorwise sorting | strengthen fixed-depth Route E without fixing `L=p` | Mersenne progression yields a quantitative lower bound in terms of `2^L/log p` | one scoped no-go survivor |
| C5 | closure-aware survivor/valuation coupling | relate `A_s` to survivor spacing pointwise | no zero-exception or exact joint inequality beyond the closure identity; proposed bridge would restate cycle exclusion | `REWORK/OBL` |

At most one survivor is retained: a symbolic no-go for shallow adaptive/multiscale factorwise survival sieves.

## 4. Frozen candidate no-go

### Candidate ID

`LEM-C-ADAPTIVE-SHALLOW-SURVIVAL-NOGO-v1`

### Definitions

For integers `p>=1`, `L>=1`, let

```text
H=2^(L+1),
m=H-1,
alpha_p=min{a in Z:2^a>3^p}.
```

Let `C_{m,d}` and `Q_{m,d}(p)` be the actual-integer survival set and sorted product from the frozen Route-E definition. A finite multiscale factorwise test at depths `D` (a nonempty finite subset of `{0,...,L}` containing `L`) accepts `m` when

```text
m in C_{m,d} and 2^alpha_p<=Q_{m,d}(p)
```

for every `d in D`.

### Exact statement

For all integers `L>=1` and `p>=1` satisfying

```text
2^(L+1) <= log(p+1)/(4 log 2),
```

and every finite `D subset {0,...,L}` containing `L`, the explicit odd integer

```text
m=2^(L+1)-1 >=3
```

is accepted by every depth in the multiscale factorwise test. Therefore no Route-E extension whose only additional information is a finite collection of actual-integer survival predicates of maximum depth `L` plus the corresponding independently sorted factor products can obtain an all-period exclusion if the displayed inequality occurs for infinitely many `p`.

Equivalent asymptotic corollary: such an architecture can have a chance at all-period elimination only if eventually

```text
2^L > log(p+1)/(8 log 2),
```

so `L >= log_2 log p-O(1)`. This is necessary for this architecture, never sufficient.

### Symbolic derivation

For `r>=0`, put `z_r=H(r+1)-1`. The exact Mersenne-prefix identity gives

```text
S^i(z_r)=3^i 2^(L+1-i)(r+1)-1 >= z_r >=m
```

for `0<=i<=L`. Hence every `z_r` belongs to `C_{m,L}`, and therefore also to `C_{m,d}` for `d<=L`. If `c_{m,d}(r)` is the `r`-th increasing survivor, then

```text
c_{m,d}(r)<=z_r<H(r+1).
```

Thus, for every `d<=L`,

```text
Q_{m,d}(p)/3^p
 = product_{r<p}(1+1/(3c_{m,d}(r)))
 > product_{r<p}(1+1/(3H(r+1))).
```

For `0<=x<=1/3`, `log(1+x)>=3x/4`. Consequently

```text
log(Q_{m,d}(p)/3^p)
 > sum_{r<p} 1/(4H(r+1))
 >= log(p+1)/(4H)
 >= log 2.
```

Therefore `Q_{m,d}(p)>2*3^p`. Since `3^p` is never a power of two,

```text
2^alpha_p < 2*3^p < Q_{m,d}(p).
```

Also `m=z_0` belongs to every required survival set. All multiscale inequalities accept `m`.

### Strict theorem advantage

The frozen ledger already blocks constant `L`. This candidate quantifies a larger class: any single-depth or finite-multiscale factorwise survival sieve whose maximum depth is at most `log_2 log p-O(1)` along infinitely many periods. It supplies an explicit adversarial minimum and a necessary growth rate for adaptive depth.

It does not touch the existing synchronized choice `L=p`, does not exclude any real cycle, and does not close E3P.

## 5. Mandatory obstruction results

| Test | Result |
|---|---|
| Mersenne/landing families | `PASS as no-go witness`; proof uses the exact Mersenne progression. Landing families are not needed and no claim about F1 is made. |
| Fixed-depth survival | `PASS/strict extension`; constant `L` is a special case for all sufficiently large `p`. |
| Unbounded fixed-period bounds | `PASS`; statement is uniform in `p` and shows an explicit nonuniform-depth barrier, not a uniform minimum bound. |
| All lifts/minimum representative | `PASS`; every `z_r` is an actual integer and exact transitions are replayed; no residue representative substitutes for lifts. |
| FSM scope | `NOT USED`; no claim about ranks, schedulers, or all finite-state systems. |
| Totalized/terminalized | `PASS`; `m>=3` and every displayed finite state is at least `m`; no transition through `1`. |
| One start/one real cycle | `SCOPED`; each witness is one fixed positive integer for the chosen `(p,L)`. It is deliberately not called a cycle; the theorem attacks a necessary-condition relaxation. |
| Necessary vs sufficient | `PASS`; acceptance is explicitly a false-positive of the envelope, not existence of a cycle. |

Primitive/power normalization and return permutation are outside the attacked relaxation because it discarded them. This is part of the scope boundary, not evidence that the full Route E fails.

## 6. Proof-obligation fragment

```text
LEM-C-ADAPTIVE-SHALLOW-SURVIVAL-NOGO-v1          [candidate-complete]
├── exact Mersenne progression                    [symbolic/imported]
├── order-statistic upper bound                    [candidate-complete]
├── logarithmic product lower bound                [candidate-complete]
└── alpha_p threshold comparison                   [candidate-complete]

=> KILL-SUBCLASS:
   finite-multiscale factorwise survival sieves with shallow max depth

E3P-ALL-UNBOUNDED-PERIODS-v1                      [OPEN]
├── transition-order/closure-aware mechanism       [OPEN]
└── synchronized L=p architecture                  [OPEN]
```

## 7. Calibrated discovery verdict

Author-side verdict: `candidate-complete no-go; route to independent P7 audit`.

No positive all-period theorem survived. No machine certificate is material; bounded tests are regression/falsification only. If the independent audit accepts the exact scope, the appropriate mission-level result is `KILL-SUBCLASS`, not `PROMOTE`.

