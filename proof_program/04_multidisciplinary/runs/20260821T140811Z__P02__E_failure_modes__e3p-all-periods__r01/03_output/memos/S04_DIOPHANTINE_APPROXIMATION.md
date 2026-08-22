# S04 — Diophantine approximation / linear forms

## Run metadata

```text
specialist_id: S04
brief_id: CB-E3P-ALL-P-v2-20260821T140811Z
role: Diophantine approximation and linear forms
peer_reports_seen: false
network_search: false
```

## Role-specific formulation

Put

\[
\delta_p=\alpha_p-p\log_2 3\in(0,1),\qquad
\Lambda_p=\delta_p\log 2=\alpha_p\log2-p\log3.
\]

The question is whether an effective lower bound for this nonzero linear form, alone or with exact cycle closure, changes

\[
\forall p\ge1\;\forall\hbox{ primitive period-}p\hbox{ cores}
\]

into one finite verification. The answer is: it can give a uniform *growing* bound on a cycle minimum, but it does not bound `p`; exact divisibility does not change that without a new uniform theorem about the closure numerator.

## Exact candidate and attack statements

**LF hypothesis (ordered quantifiers).** Suppose there are explicit constants `C>0`, `kappa>0`, and `p0` such that

\[
\forall p\ge p_0,\quad \Lambda_p\ge C p^{-\kappa}. \tag{LF}
\]

This is the relevant shape of an effective irrationality/linear-form estimate. Mere irrationality gives only `Lambda_p>0`, already elementary here because no positive power of 2 equals a positive power of 3.

For every actual primitive minimum-normalized period-`p` cycle, the frozen envelope and `log(1+x)<=x` give

\[
\Lambda_p\le\log E_p(m)
 \le {1\over3}\sum_{r=0}^{p-1}{1\over m+2r}
 \le {p\over3m}.
\]

Hence (LF) yields the rigorous conditional consequence

\[
\forall p\ge p_0\;\forall\hbox{ such cycles},qquad
m\le {p^{\kappa+1}\over3C}. \tag{1}
\]

This is a genuine uniform-in-`p` formula and can make the separately fixed candidate searches quantitatively effective. It is not a uniform bound on their union and does not remove the `p` quantifier.

For the actual sum `A`, write `A=alpha_p+j`, `j>=0`. If `j>=1`, then

\[
A\log2-p\log3\ge\log2,
\]

so the same envelope gives `m<=p/(3 log 2)`. Only the threshold case `A=alpha_p` needs the small linear form. Thus linear forms control the near-resonant branch; they do not force `A=alpha_p` or exclude the other branches.

**Attack/no-go subclass.** Any argument whose orbit-dependent content ends at the factorwise inequality `rho_p<=E_p(m)` cannot produce an all-large-`p` exclusion from a lower bound on `Lambda_p`. Indeed `0<Lambda_p<log 2`, whereas, for every fixed odd `m`, `E_p(m)` increases without bound (its logarithm has harmonic growth). Therefore for each fixed `m`, `rho_p<=E_p(m)` is automatically true for all sufficiently large `p`. The relaxation becomes permissive, not contradictory.

There is also no positive constant lower bound for `delta_p`: continued-fraction approximants to the irrational `log_2 3` occur infinitely often from above, giving infinitely many `p` with `0<delta_p<1/p`. Consequently even an optimal Diophantine lower bound must coexist with arbitrarily close threshold approaches; (1) can naturally grow at least quadratically along such near-resonant periods when inferred through the displayed envelope.

## Closure and divisibility

For a real cycle,

\[
d=2^A-3^p=3^p\bigl(e^{A\log2-p\log3}-1\bigr),\qquad m=B/d.
\]

When `A=alpha_p`, (LF) gives an effective lower bound of order `3^p p^{-kappa}` for `d` (up to an explicit elementary conversion from `e^x-1`). This can upper-bound `m` once an independent upper bound for `B` is supplied. But `B` depends on the ordered valuation word/lift data. The linear form contains only `(A,p)` and supplies neither `d|B` nor a uniform upper bound on admissible `B` strong enough to make `B<d` for all large `p`.

The combination is **noncircular but insufficient** if used as follows: assume one real cycle, derive (1), enumerate/check exact closure, divisibility, valuations, positivity, distinctness, and return for that same `(p,m,word)`, then reject candidates. It becomes circular or invalid if absence in finitely many `p`, or bounds computed after fixing `p`, are used to assert a bound on `p`. To eliminate the all-`p` quantifier one still needs an independent theorem such as `p<=P0`, or a uniform divisibility/ordering obstruction valid for every `p>P0`. No such implication follows from (LF).

## Mandatory obstruction outcomes

1. **Mersenne prefixes / landing families:** not defeated. A `p`-only phase bound does not constrain arbitrarily long exact prefixes or changing lifts in `7,11,15 mod 16`.
2. **Fixed-depth survival:** not defeated. Fixed `L` still cannot control all periods; choosing `L=p` leaves infinitely many finite problems.
3. **Unbounded fixed-period bounds:** not defeated. Equation (1) is explicit but diverges with `p`, just as an unbounded `V_p` does.
4. **Minimum residue representatives:** not defeated. `(A,p)` does not select one compatible minimum representative across all lifts.
5. **Finite-configuration/FSM scope:** not contradicted or evaded. The arithmetic estimate is external to a fixed FSM, but supplies no finite-state compression of unbounded `p`.
6. **Terminal semantics:** neutral. The estimate cannot distinguish a real nonterminal cycle from a totalized path through 1; terminal exclusion remains mandatory.
7. **One integer / one cycle:** mandatory. Approximants at different `p`, or survivor points chosen separately by depth, cannot be spliced into one orbit.
8. **Necessary versus sufficient:** the envelope only rejects. Passing it, even with a favorable linear form, does not establish closure, valuations, divisibility, distinctness, or return.

Primitive/power normalization is essential: repeated words rescale `(A,p)` and must not masquerade as new minimal periods. The linear form does not encode unique minimum rotation or distinct states. It also does not encode valuation-one run congruences or survivor order. Those constraints could support a genuinely new joint lemma, but no such lemma is supplied by Diophantine approximation alone. Harmonic failure is specifically a defect of the factorwise `E_p` relaxation; it does not prove that the full Route-E survival/order information must fail.

## Strict theorem advantage, cheapest falsifier, and gaps

**Strict advantage:** an explicit verified (LF) would turn “finite after separately fixing `p`” into the uniform conditional bound (1), and it sharply isolates `A=alpha_p` as the only small-gap branch. This is useful quantitative compression, not E3P reduction by period elimination.

**Cheapest falsifier:** for any proposed constants `(C,kappa,p0)`, compute continued-fraction convergents of `log_2 3` with directed exact interval arithmetic and test `Lambda_p>=Cp^{-kappa}` at upper convergents. Separately, test any claimed large-`p` envelope contradiction at fixed `m=3`; because `E_p(3)` grows while `rho_p<2`, such a claim must fail eventually.

**Gaps:** no source-pinned explicit constants were among the two authorized contract inputs; (LF) is therefore assessed as a theorem schema, not certified here. More importantly, there is no uniform lemma connecting the phase gap to survivor spacing, valuation order, `B mod d`, or a bound on `p`.

## Claim ledger

| ID | Claim | Type | Evidence grade |
|---|---|---|---|
| D1 | (LF) implies `m<=p^(kappa+1)/(3C)` for every real cycle | conditional theorem, derived | exact symbolic derivation from frozen envelope |
| D2 | `A>alpha_p` gives the stronger `m<=p/(3 log 2)` | theorem, derived | exact symbolic derivation |
| D3 | `delta_p` has no positive uniform lower bound and is `<1/p` infinitely often | classical Diophantine fact | standard continued-fraction consequence; not source-pinned here |
| D4 | Factorwise `E_p` plus a phase lower bound cannot exclude all large `p` | symbolic no-go for stated subclass | exact monotonic/harmonic argument |
| D5 | Linear forms plus closure do not by themselves imply a period bound or `d` nondivisibility | limitation | dependency analysis; no stronger claim |
| D6 | Full survivor/order/divisibility correlations might add power | research possibility | unproved, no promotion |

## Verdict

**monitor.** Preserve an explicit source-verified linear-form bound as a quantitative auxiliary lemma, but do not launch it as an all-period route. Promotion to `bounded-pilot` requires a new, independently stated uniform bridge from `(A,p)` to ordered survivor/valuation data or `B mod d` that yields `p<=P0` (or an equivalent finite certificate reduction).

## Independence declaration

I read no peer report, sent no peer message, and used no P1 output. This sealed model run is operationally separated but is not human-independent; correlated base-model or training-data errors remain possible.
