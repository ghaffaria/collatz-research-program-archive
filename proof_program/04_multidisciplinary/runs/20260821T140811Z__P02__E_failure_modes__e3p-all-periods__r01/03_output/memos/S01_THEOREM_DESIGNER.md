# S01 — Theorem Designer

## Run metadata

- `brief_id: CB-E3P-ALL-P-v2-20260821T140811Z`
- `role: theorem_designer`
- `peer_reports_seen: false`
- scope: positive nonterminal primitive minimum-normalized cycles of `S_ODD`; periodic branch only
- evidence boundary: `COMMON_BRIEF-v2.md` and `COMMON_INPUT_MANIFEST-v2.json`; no network search

## Role-specific formulation

Find exact statements whose quantifiers remain meaningful when `p` is unbounded. A useful statement must either (i) replace an uncontrolled integer parameter by an explicit function of `p`, (ii) give an effective `P0`, or (iii) prove a no-go for a genuinely live extension. Necessary envelopes are not cycle-existence criteria.

## Exact intermediate theorems / targets

### TD-1 — Long valuation-one survival prefixes (proved no-go)

**Statement.** For every `L>=1`, every `N>=L+1`, and every odd `q>=1`, set `y=2^N q-1`. Then, for `0<=i<=L`,

`S_ODD^i(y)=3^i 2^(N-i)q-1`;

for `0<=i<L`, the exact valuation is `a_i=1`; and for `1<=i<=L`, `S_ODD^i(y)>y`.

**Derivation.** Substitution gives
`3S_ODD^i(y)+1=2(3^(i+1)2^(N-i-1)q-1)`, whose parenthesis is odd for `i<L`; the growth difference is `q2^(N-i)(3^i-2^i)>0`.

**Conclusion/advantage.** No fixed-depth survival test, fixed bound on valuation-one prefixes, or fixed local residue catalogue can exclude all positive starts. This is an exact no-go for that Route-E extension subclass. It does **not** produce one infinite orbit: the starting integer changes with `L`.

**Cheapest falsifier:** direct symbolic check at arbitrary `L,N,q`; one counterexample to the displayed iterate or valuation formula refutes it.

### TD-2 — Effective gap-to-minimum bridge (conditional theorem)

**Assumption, with ordered quantifiers.** Suppose effectively given `c>0`, `kappa>=0`, and `P*` satisfy, for every `p>=P*`,

`alpha_p log 2-p log 3 >= c p^(-kappa)`.

**Conclusion.** For every real positive minimum-normalized period-`p` cycle with minimum `m` and `p>=P*`,

`m <= p^(kappa+1)/(3c)`.

**Proof.** The frozen envelope and `log(1+x)<=x` give
`c p^(-kappa)<=log rho_p<=log E_p(m)<=sum_{r<p}1/(3(m+2r))<=p/(3m)`.

**Strict advantage.** This replaces the unbounded minimum quantifier by an explicit polynomial window uniformly in `p`; it is stronger than separate fixed-`p` finiteness. It neither bounds `p` nor proves existence. The Diophantine premise and effective constants are not established from the authorized inputs and must be independently sourced/audited before use.

**Cheapest falsifier:** find `p>=P*` violating the assumed lower bound; arithmetic testing can reject proposed constants but cannot certify the universal premise.

### TD-3 — Joint survivor-deficit theorem (priority target)

**Statement to prove.** There is an effectively specified integer `P0` such that, for every `p>P0` and every odd `m>=1`,

`m in C_{m,p}  =>  sum_{r=0}^{p-1} log(1+1/(3c_{m,p}(r))) < alpha_p log 2-p log 3`.

Equivalently, `Q_{m,p}(p)<2^alpha_p` for every such pair.

**Conclusion/advantage.** `K_p` is empty for every `p>P0`; hence every real cycle has period at most `P0`, leaving one finite certificate-producing reduction. This uses actual survivor order rather than the factorwise relaxation `c(r)>=m+2r`.

**Hardest obstruction.** The right side can approach zero with `p`; a constant-density or harmonic estimate is insufficient. Any proof must couple survival spacing to that exact `p`-dependent gap, without independent survivor-point substitution.

**Cheapest falsifier:** one exact pair `(p,m)` with `m in C_{m,p}` and `Q_{m,p}(p)>=2^alpha_p` for `p>P0`.

### TD-4 — Primitive valuation-word filter (proved, but already absorbed)

**Statement.** For every positive minimal-period-`p` cycle, its cyclic valuation word `(a_0,...,a_{p-1})` is not a proper power.

**Proof.** If the word has period `q|p`, `q<p`, the `q`-step map is an affine map `F(x)=(3^q x+B)/2^b` with positive slope unequal to `1`. From `F^(p/q)(y)=y`, uniqueness of the fixed point of this affine iterate implies `F(y)=y`, contradicting minimal period `p`.

**Advantage and limit.** It uniformly deletes powered words and validates primitive normalization, but the frozen canonical core already enforces this filter; it does not reduce the remaining all-`p` quantifier.

**Cheapest falsifier:** an exact minimal cycle whose valuation word is a proper power.

## Obstruction-first tournament

| Rank | Candidate | Obstruction result | Verdict |
|---|---|---|---|
| 1 | TD-3 joint deficit | Only candidate yielding an effective period cutoff. Mersenne prefixes prevent any fixed-depth surrogate; the exact gap defeats constant harmonic savings; closure/order coupling remains missing. | `bounded-pilot` |
| 2 | TD-2 gap bridge | Handles unbounded `V_p`/minimum growth only conditionally and still leaves infinitely many `p`. It is insensitive to lift representatives because it quantifies the one real minimum. | `pursue` |
| 3 | TD-1 prefix no-go | Directly kills fixed-depth/local-residue promotion; it is a negative theorem, not an exclusion of cycles. | `pursue` |
| 4 | TD-4 primitive filter | Correct uniform filter, but already present and too weak to move E3P. | `stop` |

### Mandatory suite outcomes

1. **Mersenne / `7,11,15 mod 16`:** TD-1 contains arbitrarily long Mersenne prefixes (and directly hits `15 mod 16` for `N>=4`). Each of `7,11,15 mod 16` has first valuation `1` and an increasing first step. Thus local survival is not closure. No stronger landing-family claim is available from the frozen input.
2. **Fixed depth:** failed decisively by TD-1; adaptive depth must grow with the same starting object.
3. **Unbounded fixed-period bounds (`V_p`):** TD-2 changes an uncontrolled minimum to a conditional polynomial bound; TD-3 alone would bound `p`.
4. **Minimum residue representatives/lifts:** no representative substitution is used. TD-1 explicitly discloses changing starts across depths; TD-2/TD-3 quantify the actual minimum.
5. **Finite configuration/FSM:** TD-1 rules out only fixed local-depth catalogues. It does not assert a no-go for machines carrying unbounded arithmetic state.
6. **Terminal semantics:** all cycle conclusions require positive nonterminal cycles; finite TD-1 prefixes are not totalized through `1`.
7. **One integer/one cycle:** TD-2/TD-3 preserve one real cycle. TD-1 cannot be promoted because `y` depends on `L`.
8. **Necessary versus sufficient:** TD-2 is necessary-only. TD-3 excludes cycles by violating a necessary inequality; membership in `K_p` is never called sufficient.

Additional checks: TD-4 handles primitive/power normalization; minimum rotation and distinct states remain required in TD-2/TD-3; exact closure uses positive `2^A-3^p`; TD-1 proves the valuation-one congruence mechanism; TD-3 targets actual survival sorting, so any remaining harmonic failure belongs to the joint survivor bound, not merely to `m+2r` relaxation.

## Gaps and claim ledger

| ID | Type | Evidence grade | Status |
|---|---|---|---|
| TD-1 | exact symbolic no-go | derivation from frozen map | proved in memo |
| TD-2 | conditional theorem | exact implication; premise unverified | not admissible as established |
| TD-3 | universal target | no proof | open |
| TD-4 | exact structural lemma | affine derivation | proved; already absorbed |

Overall verdict: `bounded-pilot` on TD-3, paired with verification of an effective TD-2 premise. No root claim and no all-period exclusion is established.

## Independence declaration

I did not inspect or communicate with peer specialists and saw no peer report. This sealed pass used only the assigned v2 brief and manifest. Operational separation does not eliminate correlated errors from a shared base model or training corpus and is not human-independent verification.
