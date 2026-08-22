# S03 — Obstruction Specialist

## Run metadata

- run: `20260821T140811Z__P02__E_failure_modes__e3p-all-periods__r01`
- brief_id: `CB-E3P-ALL-P-v2-20260821T140811Z`
- role: Obstruction Specialist
- peer_reports_seen: false
- scope: positive nonterminal primitive minimum-normalized `S_ODD` cycles, arbitrary finite minimal period `p`; periodic branch only
- inputs used: `COMMON_BRIEF-v2.md`, `COMMON_INPUT_MANIFEST-v2.json`

## Role-specific formulation and ordered quantifiers

The live question is whether Route E has a mechanism proving either `(exists P0)(forall p>P0)` no cycle, or an equivalent single finite certificate reduction. I attack the narrower, previously live subclass consisting of: a fixed depth `L`; finitely many residue/landing states represented by a least lift; and the factorwise envelope `E_p(m)`, possibly combined with separately obtained fixed-`p` bounds.

### Lemma 1 — exact all-lift, fixed-depth obstruction

For every `k>=1`, every `r in {7,11,15} (mod 16)`, and infinitely many positive integers `t`, put

```text
m=2^(k+1)t-1,
y_j=2^(k+1-j)3^j t-1       (0<=j<=k).
```

Choose `t` modulo `8` so that

```text
2*3^k*t-1 = r (mod 16).
```

Solutions exist: `t=4 (mod 8)` for `r=7`; `t=6 (mod 8)` if `k` is even and `t=2 (mod 8)` if `k` is odd for `r=11`; and `t=0 (mod 8)` for `r=15`. Directly,

```text
3y_j+1=2y_(j+1),
```

and every `y_(j+1)` is odd. Hence the first `k` valuations are exactly one. Also `y_j>m` for `1<=j<=k`, and `y_k=r (mod 16)`. Thus

```text
(forall k)(forall r in {7,11,15})(exists infinitely many m)
  [m in C_(m,k) and S_ODD^k(m)=r (mod 16)].
```

The Mersenne specialization is complementary: for `m_N=2^N-1`,

```text
S_ODD^j(m_N)=2^(N-j)3^j-1       (0<=j<N),
```

so there are `N-1` exact valuation-one steps above `m_N`, followed by the exact landing `oddpart(3^N-1)`. Therefore arbitrarily long Mersenne prefixes also defeat every fixed-depth claim.

**Conclusion.** No proof whose contradiction is merely absence of an `L`-step above-minimum path, or absence of landings in `7,11,15 mod 16`, can work for one fixed `L`. The quantifiers are `(forall L)(exists m_L)`, not `(exists m)(forall L)`. The constructed starts change with depth and do not exhibit one infinite orbit or one cycle.

The same formulas refute minimum-residue-representative promotion. All `m=2^(k+1)t-1` lie in the residue `-1 mod 2^(k+1)`, yet their higher lift parameter selects different depth-`k` landings. In particular, the least positive representative is not a sound proxy for all lifts. A larger fixed modulus only moves this free lift parameter upward.

### Lemma 2 — harmonic obstruction is to the factorwise relaxation

For every fixed positive odd `m`,

```text
E_p(m)=product_(0<=j<p)(1+1/(3(m+2j))) -> infinity.
```

Indeed `log(1+x)>=x/(1+x)` gives a divergent lower sum

```text
log E_p(m) >= sum_(0<=j<p) 1/(3(m+2j)+1).
```

Since `1<rho_p<2`, for each fixed `m` there is `P(m)` such that `(forall p>=P(m)) rho_p<E_p(m)`. Consequently the relaxed necessary inequality `rho_p<=E_p(m)` cannot itself yield an upper period bound; eventually it becomes automatic even at a fixed nonterminal candidate value such as `m=3`.

This is not a no-go for the exact survival product `Q_(m,p)(p)`: survivor thinning, ordering, and correlations with `A_s` may defeat harmonic growth. It is a precise no-go only for replacing those joint constraints by the independent factorwise majorant.

### Lemma 3 — fixed-`p` valuation bounds do not become uniform

Exact closure gives `2^A>3^p`, hence

```text
A>=alpha_p=ceil(p log_2 3) -> infinity.
```

Therefore a period-independent cap `A<=V` would already imply the universal period bound `p<V/log_2 3`. Separate bounds `V_p` supply no such `V`; taking their supremum is unjustified and, absent an independent period theorem, must accommodate an unbounded lower threshold. This isolates rather than solves the open quantifier.

## Mandatory obstruction outcomes

1. **Mersenne/landings:** Lemma 1 supplies arbitrary Mersenne prefixes and infinite exact lift families landing in each of `7,11,15 mod 16`.
2. **Fixed depth:** FAILS as a universal exclusion: `(forall L)(exists m_L in C_(m_L,L))`.
3. **Unbounded `p`:** fixed-`p` bounds, including `V_p`, have no licensed uniform supremum; `A>=alpha_p` grows linearly.
4. **All lifts:** least residue representatives do not preserve endpoint, return, or terminal behavior across higher lifts.
5. **Finite configuration/FSM:** the no-go applies to fixed-depth/fixed-modulus local state only. An FSM with an exact unbounded counter or a proved certificate-producing accepting-cycle theorem is not excluded. Compatible states realized by changing lifts cannot be promoted to one integer.
6. **Terminal semantics:** `1` is excluded. A trajectory reaching `1` stops for this contract; totalizing `S_ODD(1)=1` creates no admissible nonterminal cycle and cannot pad a window or return word.
7. **One object:** neither changing `m_L` with `L` nor changing a lift with a residue test preserves one starting integer, much less one real cycle.
8. **Necessity/sufficiency:** `rho_p<=E_p(m)`, survival, residue landings, and valuation words are necessary/local data only. None supplies divisibility, positive integer `m=B/(2^A-3^p)`, exact return, or a cycle.

Primitive/power normalization remains mandatory: a repeated valuation/state word must be reduced to its primitive period. A real minimal-period core must have distinct states and one unique minimum rotation. The lift families above are paths, not cores. Valuation-one congruences are fully realized, but exact closure, return order/permutation, and `d=2^A-3^p>0` are not; this is why they are obstruction witnesses rather than counterexamples.

## Strict theorem advantage, falsifier, and gaps

**Strict advantage:** Lemmas 1–3 close a meaningful Route-E extension subclass: fixed `L` plus finite residue/least-lift coverage plus factorwise harmonic relaxation cannot furnish an all-`p` reduction. This removes a method quantifier, not the cycle quantifier.

**Cheapest falsifier for any proposed fixed-depth/residue cap:** substitute the displayed `m=2^(L+1)t-1` with the relevant residue class for `t`, and verify the `L` identities `3y_j+1=2y_(j+1)`. For a proposed factorwise large-`p` contradiction, multiply exact rational factors at fixed `m` until `E_p(m)>2`.

**Gaps:** No obstruction here rules out a genuinely joint invariant linking `A,p,m`, survivor spacing, order, and exact return; adaptive `L`; cumulative deficit; or a finite certificate that proves its own uniform termination. No actual cycle is constructed or excluded.

## Claim ledger and verdict

- `S03-C1` — all-lift landing lemma: **PROVED**, exact symbolic.
- `S03-C2` — fixed-depth/least-representative no-go in stated local scope: **PROVED**.
- `S03-C3` — `E_p(m)` harmonic divergence and failure of factorwise period exclusion: **PROVED**.
- `S03-C4` — no uniform theorem from existing `V_p`: **OPEN** beyond the quantified obstruction.
- `S03-C5` — E3P all-period cycle elimination: **OPEN**.

**Verdict: stop** this extension subclass. Monitor joint closure/correlation or certificate-producing routes; do not enlarge bounded scans.

## Independence declaration

I inspected no peer specialist memo, P1 output, desired verdict, or peer message. `peer_reports_seen:false`. This memo was produced from only the two authorized v2 contract inputs. Operational separation does not remove correlated base-model or training errors and is not human-independent verification.
