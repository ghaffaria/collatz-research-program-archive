## Obstruction-first symbolic report

Write `n=16q+r`, with `q>=0`. Direct raw expansion gives guaranteed non-descending prefixes:

```text
r=7:
16q+7 -> 48q+22 -> 24q+11 -> 72q+34 -> 36q+17
       -> 108q+52 -> 54q+26 -> 27q+13.

r=11:
16q+11 -> 48q+34 -> 24q+17 -> 72q+52 -> 36q+26
        -> 18q+13 -> 54q+40 -> 27q+20.

r=15:
16q+15 -> 48q+46 -> 24q+23 -> 72q+70 -> 36q+35
        -> 108q+106 -> 54q+53 -> 162q+160 -> 81q+80.
```

Every displayed post-start value exceeds the corresponding original start. Thus the three residual classes already defeat any attempt to extend the imported four-step pattern mechanically.

The mandatory class-15 family is exact. For `n_N=2^N-1` and `0<=j<=N`,

```text
T^j(n_N)=3^j*2^(N-j)-1.
```

For `j<N`, the next value exceeds the current value by `3^j*2^(N-j-1)`. In raw time,

```text
C^(2j)(n_N)=3^j*2^(N-j)-1,
C^(2j+1)(n_N)=3^(j+1)*2^(N-j)-2.
```

Hence no raw descent occurs during the first `2N` steps. For every `N>=4`, `n_N` is `15 mod 16`. This is a symbolic counterfamily, not a bounded experiment. It kills uniform bounded horizons, reapplicable globally bounded blocks, and bounded finite-state corrections; it does not kill eventual first descent.

Representative semantics also fail exactly. Under `T`, `15` and `31` are the same residue modulo 16, but `T(15)=23` and `T(31)=47`, with different successor residues. More generally the first successor sets are `7->{3,11}`, `11->{1,9}`, and `15->{7,15}` modulo 16, according to the parity of the lift parameter. Any residue graph must retain both successors and their realizability constraints.
