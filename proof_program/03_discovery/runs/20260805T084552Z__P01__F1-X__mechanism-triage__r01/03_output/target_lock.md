## Target lock

The inherited common brief is unchanged. On positive integers, the authoritative map is

```text
C(n)=n/2 if n is even; C(n)=3n+1 if n is odd.
C^0(n)=n; C^(k+1)(n)=C(C^k(n)).
```

The root target remains `R: for every n>0 there exists k>=0 with C^k(n)=1`; its exact negation is `there exists n>0 such that C^k(n) != 1 for every k>=0`.

This cycle is locked to the narrower raw-map residual

```text
F1-X: for every n>1 with n mod 16 in {7,11,15},
      there exists k>=1 such that C^k(n)<n.
```

Its negation is one positive lift `n` of those residues for which `C^k(n)>=n` for every `k>=1`. The domain contains every lift, not the three least representatives. Descent is measured against the original start. The shortcut map `T(n)=n/2` for even `n` and `T(n)=(3n+1)/2` for odd `n` is used only with exact step expansion: an odd `T` step is two raw steps and an even `T` step is one raw step. No shortcut, odd-only, residue, or symbolic statement is silently substituted for `F1-X`.
