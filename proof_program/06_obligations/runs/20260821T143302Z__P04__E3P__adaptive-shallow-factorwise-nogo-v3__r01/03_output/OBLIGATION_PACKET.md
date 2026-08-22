# Frozen symbolic obligation packet v3

This fresh version repairs only the dependency/self-description finding in P7-v2. The mathematical scope is unchanged.

## Definitions and ordered statement

On positive odd integers use the terminalized odd-only map

```text
S_ODD(u)=(3u+1)/2^v2(3u+1),
```

with `1` excluded from every nonterminal cycle.

For odd `m>=1` and integer `d>=0`, define

```text
C_{m,0}={odd y>=m},
C_{m,d}={odd y>=m:S_ODD^i(y)>=m for 1<=i<=d}  (d>=1).
```

Enumerate `C_{m,d}` increasingly as `c_{m,d}(r)` and put

```text
Q_{m,d}(p)=product_{0<=r<p}(3+1/c_{m,d}(r)).
```

For each `p>=1`, define

```text
alpha_p=min{a in Z:2^a>3^p},
rho_p=2^alpha_p/3^p,
E_p(m)=product_{0<=r<p}(1+1/(3(m+2r))).
```

**Theorem candidate.** For every integer `L>=1`, every integer `p>=1` satisfying

```text
H=2^(L+1)<=ln(p+1)/(4 ln2),
```

and every nonempty finite `D subset {0,...,L}` with `L in D`, set `m=H-1`. Then, for every `d in D`,

```text
m in C_{m,d},
2^alpha_p<Q_{m,d}(p),
rho_p<E_p(m).
```

Consequently, any exclusion decision exhausted by the displayed Route-D envelope and finitely many independently sorted actual-integer survival products of maximum depth `L` has an explicit non-exclusion witness minimum at every qualifying `(p,L)`. This does not assert that the witness is a non-cycle.

The conclusion applies to an adaptive schedule `L=L(p)` on every infinite subsequence satisfying the depth inequality. Avoiding this obstruction requires, for this subclass only,

```text
2^L>ln(p+1)/(8 ln2),
```

hence `L>=log_2 log p-O(1)`. This is necessary, not sufficient.

## Symbolic proof candidate

Let `z_r=H(r+1)-1`. For `0<=i<=L`, exact induction gives

```text
S_ODD^i(z_r)=3^i 2^(L+1-i)(r+1)-1>=z_r.
```

For `i<L`, the next valuation is exactly one. Hence `z_r in C_{m,d}` for every `d<=L`. There are `r+1` such survivors no larger than `z_r`, so

```text
c_{m,d}(r)<=z_r<H(r+1).
```

For `0<=x<=1/3`, `ln(1+x)>=3x/4`. Therefore

```text
ln(Q_{m,d}(p)/3^p)
 > sum_{r<p}ln(1+1/(3H(r+1)))
 >= (1/(4H))sum_{k=1}^p 1/k
 >= ln(p+1)/(4H)
 >= ln2.
```

Thus `Q_{m,d}(p)>2*3^p`. Unique factorization implies `3^p` is not a power of two, so

```text
2^alpha_p<2*3^p<Q_{m,d}(p).
```

Moreover

```text
H(r+1)-(m+2r)=r(H-2)+1>0.
```

The same logarithmic comparison yields `E_p(m)>2`, while `rho_p<2`, hence `rho_p<E_p(m)`.

## Scope and forbidden implications

This is a method-class no-go only. The independently sorted factors need not be states of one orbit, and the witness is not a cycle. The theorem excludes no decision rule that also retains any joint predicate such as exact closure `2^A-3^p`, `d|B`, transition order, positive reconstruction, exact valuations, distinctness, primitive return, synchronized `L=p`, or deeper/unbounded state.

It does not establish `E3P-ALL-UNBOUNDED-PERIODS-v1`, address `E3A`, prove first descent, or change the raw Collatz root.

## Acceptance and routing

- acceptance predicate: every quantified identity/inequality and the exhaustion assumption on the decision rule are valid exactly as stated;
- evidence type: symbolic; bounded computation is regression only;
- machine verifier: not required;
- next owner: fresh P7 identity/scope auditor;
- requested verdict: none.
