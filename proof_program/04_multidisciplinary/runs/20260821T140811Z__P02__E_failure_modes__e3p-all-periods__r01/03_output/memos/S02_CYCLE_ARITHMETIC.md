# S02 — Cycle arithmetic specialist memo

## Run metadata and scope

- `brief_id: CB-E3P-ALL-P-v2-20260821T140811Z`
- `run: 20260821T140811Z__P02__E_failure_modes__e3p-all-periods__r01`
- `role: Cycle Arithmetic Specialist`
- `peer_reports_seen:false`
- Map: `S_ODD(y)=(3y+1)/2^v2(3y+1)` on positive odd integers; `1` is terminal.
- Assigned readable inputs were only `COMMON_BRIEF-v2.md` and `COMMON_INPUT_MANIFEST-v2.json`; the manifest-listed raw artifacts and hashes were not replayed in this pass.

## Role-specific formulation

Let a putative minimal period-`p` cycle have ordered states `y_0,...,y_{p-1}`, valuations `a_i=v2(3y_i+1)>=1`, `A_j=sum_{i<j}a_i`, and `A=A_p`. Exact iteration gives

```text
2^A y_p = 3^p y_0 + B(a),
B(a)=sum_{j=0}^{p-1} 3^(p-1-j) 2^A_j.
```

Thus return is equivalent to

```text
d y_0=B(a),  d=2^A-3^p>0.
```

Here `gcd(d,6)=1`. Every cyclic rotation has its own numerator `B_i` and must satisfy `d y_i=B_i`. Divisibility for one rotation is not enough: reconstructed states must be positive odd integers, each edge must have the declared *exact* valuation, and `y_p=y_0` must hold.

**CA-1 (exact word certificate).** For every `p>=1` and every word `a in Z_{>=1}^p`, there is at most one rational starting value, namely `B(a)/d` when `d>0`. The word realizes a positive nonterminal minimal `p`-cycle iff that value and every recurrence state are positive odd integers, all exact-valuation predicates hold, the states are distinct, `1` is absent, and return holds. These are ordered quantifiers: `for every p`, `for every word`, test one forced candidate; they do not make the set of words finite uniformly in `p`.

**CA-2 (primitive/minimum/permutation form).** Sort the states as `m=x_0<x_1<...<x_{p-1}`. A real cycle requires a permutation `pi` that is one `p`-cycle and integers `b_j>=1` satisfying

```text
2^b_j x_pi(j)=3x_j+1,  b_j=v2(3x_j+1).
```

A bag of survivors or independently selected product factors does not supply this permutation. Distinctness makes the minimum unique, hence its rotation is unique. At that rotation, `(3m+1)/2^a_0>m` forces `a_0=1` and therefore `m=3 (mod 4)`. If a valuation word is a proper power `u^r`, the affine block map for `u` has the same fixed point as its `r`th iterate (its slope is not `1`); therefore it represents the shorter return and cannot be a minimal period-`p` word.

**CA-3 (valuation-one runs).** Exactly

```text
a_0=...=a_(k-1)=1  iff  y_0=-1 (mod 2^(k+1)),
```

and the run stops with `a_k>=2` iff `y_0=2^(k+1)-1 (mod 2^(k+2))`. During such a run

```text
y_j=(3^j(y_0+1)-2^j)/2^j,
```

so every nonterminal state strictly increases.

## Cheapest falsifiers and mandatory obstructions

1. **Mersenne/landing families — survives obstruction.** For every `L>=1`, take the single start `z=2^(L+1)-1`. Its first `L` valuations are `1` and `z_j=2^(L+1-j)3^j-1`, so no fixed-depth descent theorem is possible. Exact residue landings are
   `16q+7 -> 24q+11 -> 36q+17`,
   `16q+11 -> 24q+17 -> 18q+13` (valuations `1,2`), and
   `16q+15 -> 24q+23 -> 36q+35 -> 54q+53` (first three valuations `1`).
2. **Fixed-depth survival no-go — fails as an all-period mechanism.** The preceding family defeats every fixed `L`. It does not produce one infinite orbit: changing `L` changes the start.
3. **Unbounded fixed-period bounds — unresolved.** Separate finite `V_p`, `M_p`, or `K_p` do not imply a finite union. From the factorwise envelope only,
   `log(rho_p) <= log(E_p(m)) <= p/(3m)`, hence `m<=p/(3 log rho_p)`. Because `rho_p` can approach `1`, this bound is not uniform.
4. **Minimum representatives/lifts — fails.** For any `k>=5`, `5` and `5+2^k` have the same residue modulo `2^k` and both have valuation `4`, but `S_ODD(5)=1` while `S_ODD(5+2^k)=1+3*2^(k-4)>1`. A minimum residue representative cannot stand for all lifts.
5. **Finite-configuration/FSM — fails only in exact scope.** A fixed finite residue/depth state that uses representative transitions cannot preserve exact landing, terminal status, arbitrary valuation-one runs, and return. This does not exclude adaptive precision, unbounded counters, or a separately checkable finite certificate.
6. **Terminalized semantics — mandatory.** Totalizing `S_ODD(1)=1` creates a fixed loop outside the domain. Any candidate reaching `1` is terminal, not a nonterminal cycle.
7. **One start/one real cycle — not supplied by envelopes.** Mersenne starts may vary only to falsify a universal fixed-depth claim. They cannot be spliced into one orbit. Likewise, the first `p` sorted survivors must not be treated as the ordered states of a cycle without CA-2.
8. **Necessary versus sufficient — fails sufficiency cheaply.** At `(p,m)=(3,3)`, `rho_3=32/27 <= E_3(3)=704/567`, yet the actual orbit is `3->5->1`; there is no nonterminal 3-cycle. Envelope admission is only necessary evidence.

## Harmonic relaxation and all-period consequence

The estimate

```text
log E_p(m) <= (1/3) sum_{r<p} 1/(m+2r)
```

has harmonic growth when `m` is fixed. This failure belongs to the distinctness-only, factorwise relaxation `E_p`, not to exact Route E: the survival-sorted `Q_{m,L}` may be smaller, but an all-`p` spacing/correlation theorem has not been supplied. Adaptive or multiscale `L` is therefore not refuted; it still must preserve one starting integer, endpoint completeness, exact valuations, and the return permutation.

## Claim ledger, gaps, and verdict

| ID | Assumptions | Conclusion | Status / advantage |
|---|---|---|---|
| CA-1 | fixed `p`, fixed valuation word | at most one exact rational return candidate | proved algebraically; finite per word only |
| CA-2 | distinct ordered states and exact edge equations | exact primitive minimum-normalized cycle characterization | proved; exposes missing joint-order bridge |
| CA-3 | consecutive valuation-one edges | exact congruence and landing formula | proved; supplies arbitrary-depth obstruction |
| CA-4 | envelope or fixed-depth data alone | all-period exclusion | falsified / unsupported |

No strict theorem advantage reducing `E3P-ALL-UNBOUNDED-PERIODS-v1` was obtained. The remaining gap is a uniform theorem coupling `A,p,m`, survivor spacing, and a single return permutation, or an explicit global period cutoff. The raw frozen artifacts were not independently checked under this pass's read boundary. **Verdict: monitor**; a bounded pilot may test exact word/permutation pruning, but it cannot be promoted to all periods.

## Independence declaration

I did not inspect or communicate with peer specialists and used no peer memo or desired verdict. This memo is an independent arithmetic pass over the assigned sealed contract inputs. Operational separation does not remove correlated base-model/training errors and is not human-independent verification.
