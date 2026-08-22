# ADVERSARIAL FALSIFIER REPORT

## Run metadata

- Run: `20260821T140811Z__P01__E_failure_modes__e3p-all-periods__r01`
- Role: independent adversarial falsifier; author-side REF/PASS observations only, not a proof-audit verdict
- Candidate: `LEM-C-ADAPTIVE-SHALLOW-SURVIVAL-NOGO-v1`
- Brief: `CB-E3P-ALL-P-v2-20260821T140811Z`
- Target: `E3P-ALL-UNBOUNDED-PERIODS-v1`, periodic branch only
- `peer_reports_seen:false`
- Network search: none
- Exact microcheck result: `PASS`, 6,757 assertions; regression/falsification only

## Inputs seen

Only these four inputs were read:

1. `04_multidisciplinary/runs/20260821T140811Z__P02__E_failure_modes__e3p-all-periods__r01/01_contract/COMMON_BRIEF-v2.md`
2. `04_multidisciplinary/runs/20260821T140811Z__P02__E_failure_modes__e3p-all-periods__r01/01_contract/COMMON_INPUT_MANIFEST-v2.json`
3. `03_discovery/runs/20260821T140811Z__P01__E_failure_modes__e3p-all-periods__r01/03_output/DISCOVERY_PACKET.md`
4. `03_discovery/runs/20260821T140811Z__P01__E_failure_modes__e3p-all-periods__r01/05_tests/adaptive_shallow_survival_microcheck.py`

No raw path listed inside the manifest, specialist memo, desired verdict, P1 material beyond the named discovery packet and microcheck, or unhashed scratch output was inspected.

## Exact formulation attacked

Taking `log` as the natural logarithm and defining `C_{m,0}` by the vacuous zero-step survival predicate, the ordered claim is

```text
for every integer L>=1,
for every integer p>=1 with 2^(L+1)<=log(p+1)/(4 log 2),
for every nonempty D subset {0,...,L} with L in D,
the single integer m=2^(L+1)-1 satisfies, for every d in D,
  m in C_{m,d} and 2^alpha_p <= Q_{m,d}(p).
```

The architectural conclusion is valid only for a procedure whose exclusion decision is exhausted by these survival memberships and independently sorted products (possibly atop the displayed Route-D envelope). It is not a no-go for procedures also enforcing exact closure, transition order, divisibility, primitive return, or other joint constraints.

## Attacks and observations

### Types, constants, and exact trajectory — PASS

Put `H=2^(L+1)>=4` and `z_r=H(r+1)-1`. If

```text
y_i=3^i 2^(L+1-i)(r+1)-1,  0<=i<L,
```

then `3y_i+1=2(3^(i+1)2^(L-i)(r+1)-1)` and the parenthesized factor is odd. Thus the valuation is exactly one and `S(y_i)=y_{i+1}`. Moreover `y_i>=z_r` because `3^i>=2^i`. Hence each actual integer `z_r` survives every depth through `L`, including the common witness `m=z_0`. The supplied exact microcheck confirms these identities for `1<=L<=12`, `0<=r<64`; that finite success is not evidence for universality.

`C_{m,0}` is used although the frozen brief introduces `C_{m,L}` after discussing finite `L` without explicitly spelling out the empty-depth convention. This is a minor type-completion requirement, not a counterexample.

### Order statistics, multiscale nesting, and product — PASS

There are at least `r+1` survivors `z_0,...,z_r` no larger than `z_r`, so `c_{m,d}(r)<=z_r<H(r+1)`. Therefore

```text
log(Q_{m,d}(p)/3^p)
 > sum_{k=1}^p log(1+1/(3Hk))
 >= sum_{k=1}^p 1/(4Hk)
 >= log(p+1)/(4H)
 >= log 2.
```

The middle inequality follows from `log(1+x)>=3x/4` on the stated interval; here actually `x<=1/12`. All strict/non-strict directions are correct. Also `C_{m,L} subset C_{m,d}` for `d<=L`, so the same `m` works across scales and the shallower order statistics can only improve the product. Finite `D` adds no loophole; `{0,...,L}` itself is finite.

### `alpha_p` comparison — PASS

Because `3^p` is not a power of two, `p log_2 3` is nonintegral and

```text
2^alpha_p < 2*3^p < Q_{m,d}(p).
```

No orbit-dependent valuation sum is substituted for `alpha_p`. At fixed `L`, the hypothesis is equivalently `p+1>=2^(4H)`, so it holds for infinitely many integer periods. The asymptotic avoidance condition `2^L>log(p+1)/(8 log 2)`, hence `L>=log_2 log p-O(1)`, has the correct direction and is necessary only for this architecture.

### Scope attack — REF as currently phrased; locally repairable

Acceptance is a false positive of a necessary-condition relaxation, not a cycle. The derivation does not supply distinct period-`p` orbit states, a return permutation, exact closure `2^A-3^p`, divisibility, or primitive/minimum-normalized cycle data. Consequently “no Route-E extension” is too broad unless “only additional information” explicitly means that the complete decision rule contains no such joint information.

There is, however, an omitted strengthening available from the same algebra. Since

```text
m+2r=H-1+2r < H(r+1),
```

the identical product argument gives `E_p(m)>2`, while `rho_p<2`. Thus the witness also passes the displayed Route-D envelope. This supports a no-go for “displayed Route-D envelope plus shallow factorwise survival tests,” but still not for any stronger Route-D candidate predicate left unspecified in the inputs.

## Mandatory obstruction suite

1. **Mersenne/landing families — PASS in scope.** The witness is an exact `2^(L+1)`-prefix family, not a residue surrogate. Modulo 16 it visits `7,11,15` when the relevant small depths permit and is always `15` for `L>=3`. No F1 or universal landing-family claim is needed.
2. **Fixed-depth survival — PASS.** Every fixed `L` meets the hypothesis for all `p>=2^(4H)-1`, strictly recovering the fixed-depth obstruction.
3. **Unbounded fixed-period bounds — PASS.** No bounded `V_p`, `M_p`, or `K_p` is inferred; the witness and allowed depth vary with parameters.
4. **Minimum residue representatives/all lifts — PASS.** All witnesses are explicit positive integers and all claimed transitions are exact. Nothing is promoted from one residue representative to all lifts.
5. **Finite-configuration/FSM — NOT USED.** The conclusion must not be generalized to schedulers, ranks, or arbitrary finite-state mechanisms.
6. **Terminal semantics — PASS.** `m>=3`, and every displayed state is at least its start; no continuation through `1` occurs.
7. **One start/one real cycle — PASS/SCOPED.** For a fixed `(p,L)`, the same `m` survives all requested depths. The independently sorted factors may come from other integers, and no witness is called a real cycle. Changing `(p,L)` may change `m`, as allowed by the no-go's quantifiers.
8. **Necessary versus sufficient — PASS/SCOPED.** Envelope acceptance is not existence. The result obstructs emptiness proofs based only on the attacked relaxation and says nothing against synchronized `L=p`.

Primitive/power normalization, unique minimum rotation, distinctness, exact return, and closure are absent by design and therefore delimit the result rather than support it. The harmonic obstruction belongs to shallow independently factorized Route-E relaxation; it is not a failure of exact joint orbit dynamics or Route E at `L=p`.

## Claim ledger and disposition

| Claim | Observation |
|---|---|
| Exact Mersenne-prefix survival | `PASS` |
| Survivor order-statistic bound | `PASS` |
| Log-product and `alpha_p` inequalities | `PASS` |
| Simultaneous finite-multiscale acceptance | `PASS`, with explicit `C_{m,0}` convention |
| Displayed Route-D envelope acceptance | `PASS`, derivable but omitted |
| No-go for pure shallow factorwise architecture | `PASS` |
| No-go for unspecified combined Route-D/E extensions | `REF` as overbroad |
| Any real-cycle exclusion or progress on E3P | `REF`; none follows |

Strict theorem advantage after repair: an explicit all-parameter obstruction extending constant-depth failure to adaptive finite-multiscale independently sorted survival sieves along every subsequence with `2^L<=log(p+1)/(8 log 2)`. It removes no E3P quantifier.

Cheapest future falsifier: search exact boundary pairs beginning at `(L,p,m)=(1,65535,3)` for a failure of membership, order statistics, or threshold comparison; separately test any proposed widened scope by adding its exact joint predicate. Absence of a bounded counterexample is not proof.

Author-side verdict: `pursue`, conditional on narrowing the architecture sentence and adding the explicit Route-D-envelope line. This is not an independent proof-audit acceptance.

## Independence declaration

I inspected only the four inputs listed above, saw no peer report or desired verdict, performed no network search, and communicated with no specialist. Operational separation does not remove correlated base-model or training errors and is not human-independent verification.
