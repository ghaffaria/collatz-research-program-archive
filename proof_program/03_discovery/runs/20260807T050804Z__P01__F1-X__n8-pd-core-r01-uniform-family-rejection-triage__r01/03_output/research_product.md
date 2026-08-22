# Scope

Package outcome from the candidate bytes: `P1_DISCOVERY_NO_SURVIVOR_UNIFORM_FAMILY_R01`. This is one governed upstream discovery/falsification transition on `OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION`. Novel material is tagged `OBS`, `ANA`, `HYP`, `DEF-C`, `LEM-C`, `OBL`, `OBSX`, or author-side `REF`. The fixed P7 `AUDIT_PASS` labels are imported at exact scope only. No audit, verification, readiness promotion, or root-release authority is exercised.

## Target lock and negation

For every arbitrary finite unbounded `p>=2`, define

```text
a_p=min{a in Z:2^a>3^p},
rho_p=2^a_p/3^p,
E_p(m)=product_(0<=r<p)(1+1/(3(m+2r))).
```

The prompt-locked target family is

```text
S_p={m>=3: m odd, m=3 mod 4, E_p(m)>=rho_p}.
```

If `S_p` is empty, that period is excluded directly and `max(empty)` is forbidden. If it is nonempty, write `M_p=max S_p` and check every candidate `m in S_p`. The fixed P7 derivation also uses the more permissive all-odd threshold set `S~_p={odd m>=3:E_p(m)>=rho_p}` before applying `m=3 mod 4`; this packet keeps the symbols distinct. `S_p` is a subset of `S~_p`. In the fresh bounded replay, `M_200=12623` for the prompt family and the fixed all-odd threshold is `12625`; the checked `m=3 mod 4` starts are identical. This is a typing clarification, not a re-audit or theorem strengthening.

For a candidate start `m`, run the full deterministic odd-only map, recording `b_i=v2(3m_i+1)`, `A_i=sum_(h<i)b_h`, `B_0=0`, `B_(i+1)=3B_i+2^A_i`, `A=A_p`, `B=B_p`, and `d=2^A-3^p`. The target requires, separately: exact return at p; `d>0`; `d|B`; `B>d`; primitivity; `b_0=1`; and every strict minimum-prefix inequality. Equivalently, under the fixed exact reconstruction, `m_i>m` for `1<=i<p` and `m_p=m`.

The negation/counterexample schema is one exact finite pair `(p,m)` in the nonempty branch whose deterministic word satisfies every full predicate. Such a witness would remain author-side until independent replay and implication audit. A finite zero-hit scan is not the negation.

## Morphology and initial obligation DAG

The quantifier is universal over an unbounded union of exactly decidable finite slices. The bridge deficit is not per-period decidability but a single theorem rejecting all periods while preserving branch semantics, word order, sign, divisibility, primitivity, and strict prefixes. The dynamics is deterministic, but quotient and concatenation views become lossy. The target has no supplied compactness theorem, finite reduction, or well-founded order.

```text
C1 [fixed AUDIT_PASS]
AND C2 [fixed AUDIT_PASS, empty/nonempty]
AND OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION [open]
=> OBL-PD-R01-CANONICAL-CORE-EMPTY [open]
=> OBL-N8-R01-PERIODIC-DIVISIBILITY [open]
AND OBL-N8-R01-APERIODIC-IMAGE [open]
=> N8 [open]
=> N1/F1-X/F1/F0/R [open].
```

The dominant obstructions are hidden period caps, projection nondecoding, period-changing induction without a complete lift, variable modulus plus Archimedean order, unbounded symbolic memory, and a candidate invariant that simply renames the strict-prefix predicates.

# Representations

## Duplicate-family test and historical operators

The six cards were compared by `(source object,target object,transition,observable,promised theorem,bridge,falsifier)`. The first-surplus/slack card and a weighted excursion picture collapse to one lossless coordinate family. A Fourier rendering of the variable-modulus carry would be the same mechanism and was not counted separately. A grammar drawing of complete valuation words without a new rank collapses to the unbounded-memory card.

`ANA-UFR-R01-RENORMALIZATION`: cross-period identities resemble renormalization. Anti-analogy: there is no invariant cone or monotone transfer theorem preserving the full core predicates. `ANA-UFR-R01-BALLOT`: the slack sequence resembles a positive excursion returning to zero. Anti-analogy: its increments depend on `m` and the valuation word, and positivity/return are exactly the source predicates. `ANA-UFR-R01-LINEAR-FORM`: exact logarithmic identities resemble Diophantine gap arguments. Anti-analogy: no frozen explicit bound plus pointwise state bridge is available.

## Tournament table

| Representation | Semantic gate | Hostile gate | Exact advantage | First failed predicate | Decision |
|---|---|---|---|---|---|
| `UFR-R01-CROSS-PERIOD-THRESHOLD-COCYCLE` | Full source retained only before one-way projection | Tail and `(71,3)` trigger | Exact carry and E concatenation | strict uniform theorem advantage / bridge viability | `REF` |
| `UFR-R02-FIRST-SURPLUS-ORDERED-SLACK` | Lossless | Fixtures do not falsify identities | Exact slack identity and recurrence | strict advantage: positivity/zero restate source | `REF` |
| `UFR-R03-VARIABLE-MODULUS-ORDERED-CARRY` | Divisibility exact; order/sign lost | Terminal, all-ones, variable d trigger | Exact local zero-sum/carry | model-to-object lift | `REF` |
| `UFR-R04-PRIMITIVE-NECKLACE-PERIOD-INDUCTION` | Quotient needs rotation/minimum annotations | Proper power and rotations trigger | Exact concatenation/rotation formulas | quantified period-changing step | `REF` |
| `UFR-R05-UNBOUNDED-MEMORY-WORD-RANK` | Exact only with unbounded history | long runs and 7/23 trigger | faithful symbolic execution | total well-founded decrease | `REF` |
| `UFR-R06-LINEAR-FORM-AND-ENVELOPE-GAP` | Analytic projection loses order/divisibility | tail and bounded-scan limits trigger | exact logarithmic/rational gap | frozen dependency and pointwise bridge | `REF` |

No representation passes all four gates. Survivor count is zero.

## Translation contracts and losses

1. `R01`: source is `(p,m,word,all predicates)`; target is the same card plus threshold data. The augmented map is lossless, but the projected cross-period threshold has no decoder. Both exponent-carry values occur: `delta=1` at `(2,2)` and `delta=0` at `(2,5)`. No rejection or core concatenation bridge follows.
2. `R02`: encode by `q_j=2^A_j-3^j` and `Delta_j=B_j-q_jm`. Decoder is algebraic and total. The exact bridge `Delta_j=2^A_j(m_j-m)` shows that the promised positive-excursion theorem is the existing strict-minimum theorem; no leverage is gained.
3. `R03`: encode divisibility in `Z/dZ` with suffix carries. Coverage of words is exact, but terminal/property semantics and Archimedean lifting fail after projection. Keeping d sign, B>d, order, starts, and all prefixes removes the simplification.
4. `R04`: encode words as primitive necklaces. The quotient forgets the distinguished minimum and changes B under rotation. Proper-power descent covers `(2,2)->(2)` but supplies no descent for primitive words.
5. `R05`: encode the entire valuation/run/drop history in a rewrite state. Coverage and transitions can be exact; the absent object is a well-founded rank. A rank defined by eventual return would be a forbidden future oracle.
6. `R06`: encode by the exact product/logarithmic relation. The map preserves an aggregate only and loses the full pointwise predicates. No reverse/lifting theorem or imported lower-bound dependency closes the target.

## Candidate identities and tool-invention result

`LEM-C-UFR-R01-01-CROSS-PERIOD-CARRY`:

```text
a_(p+q)=a_p+a_q-delta, delta in {0,1},
rho_(p+q)=rho_p rho_q/2^delta,
E_(p+q)(m)=E_p(m)E_q(m+2p).
```

These are exact author-side identities. They do not imply monotonic rejection because the carry changes and the second factor is shifted; complete deterministic words and predicates do not compose from threshold membership.

`LEM-C-UFR-R01-02-ORDERED-SLACK-IDENTITY`:

```text
q_j=2^A_j-3^j,
Delta_j=B_j-q_jm=2^A_j(m_j-m),
Delta_(j+1)=3Delta_j+2^A_j(1-(2^b_j-3)m).
```

A full candidate requires `Delta_j>0` for `j<p` and `Delta_p=0`. Thus using Delta itself as the missing invariant is circular: its promised theorem is the target's strict-prefix/return conjunction.

No mathematical tool survives the two-theorem barrier. The sibling requirement specification is versioned as `HYP-UFR-R02-PRIMITIVE-CHARGE-DECOMPOSITION`: construct an exact, non-circular decomposition of `B-dm` into local charges whose correctness is proved independently and whose terms are nonnegative with at least one strict term on every primitive nonterminal prompt candidate. If both obligations held, exact return `B-dm=0` would contradict strict total charge. No such charge was constructed here; the hypothesis is not a survivor.

# Falsifiers

## Ten mandatory hostile slots

1. `ENVELOPE-TAIL` — `TRIGGERED`: exact Fraction arithmetic gives `E_70(3)<2<=E_71(3)`. Since `1<rho_p<2`, envelope-only rejection fails for every `p>=71`.
2. `PROJECTION-NONDECODER` — `TRIGGERED`: `(71,3)` passes the envelope but follows `3->5->1`, valuations `1,4`, so it cannot be a p=71 core.
3. `BOUNDED-SCANS` — `TRIGGERED` against promotion. Fixed predecessor evidence records 1,573,199 words through p=14, 1,275,587 with d>0, 1,275,239 additionally primitive, and zero divisibility hits. Fresh exact p<=200 replay found 11,974 prompt candidates and zero returns. Neither is universal.
4. `EMPTY-THRESHOLD` — `TRIGGERED` against branch erasure. Through p=200 the prompt family is empty exactly at `2,4,6,7,9,12,14,19,24,26,31,36,48,53`; those periods are directly excluded and no maximum is formed.
5. `TERMINAL-RATIONAL-NEGATIVE` — `TRIGGERED`: `(2)` has `B=d=1`; `(1,1,3)` rotations have B `19,31,49` with d=5; all-ones p=5 has `B=211,d=-211`.
6. `PROPER-POWER-PRIMITIVITY` — `TRIGGERED`: `(2,2)` has `B=d=7` and quotient 1; it descends to terminal `(2)` but says nothing about primitive words.
7. `UNBOUNDED-RUN` — `TRIGGERED`: for arbitrary N, `2^N-1` realizes N-1 valuation-one transitions with state formula `3^j2^(N-j)-1`; replay through N=256 matched.
8. `RUN-DROP-DIVERGENCE` — `TRIGGERED`: `7` has valuations `1,1,2,3,4`, while `23` has `1,1,5,4`; equal initial run does not determine the next valley.
9. `VARIABLE-MODULUS-ORDER` — `TRIGGERED`: modular divisibility loses sign, B>d, and minimum order, while d is unbounded and word-dependent.
10. `TARGET-BOUNDARY` — `TRIGGERED` against promotion: all downstream obligations and gates remain open.

## Fresh bounded computation, discovery-only

The exact p<=200 replay distinguished the prompt-congruent threshold from the fixed all-odd threshold:

```text
candidate starts m=3 mod 4: 11,974
strict/terminal failure before p: 11,948
no return at p after surviving strict prefixes: 26
return at p: 0
M_200 prompt family: 12,623
M~_200 all-odd fixed C2 threshold: 12,625
```

This is bounded exploration/falsification, not a certificate or theorem. The p<=14 word counts were imported from the frozen source packet and not presented as a new replay.

## Route stop decisions

All six current cards stop at the first predicate recorded in the tournament. All inherited bare-divisibility, fixed-modulus/cyclotomic, unnamed-linear-form, unproved primitive-reduction, unchanged-B rotation, bounded-period, probabilistic, and bounded-finite-state-plus-bounded-correction-plus-globally-bounded-block routes remain killed because no new exact hypothesis defeats their witnesses. No killed branch is silently revised.

# Survivors

Survivor count: zero.

No symbolic claim is handed to P7 audit and no machine-ready obligation is handed to Compiler. The exact identities are retained as route-stopped candidate lemmas only. The bounded computation is not a certificate package.

`ZERO_SURVIVOR_BRANCH:` preserve this r01 package, every first failed predicate, and all hostile witnesses. Return the unchanged decisive cut to `collatzproof`. A sibling r02 may test `HYP-UFR-R02-PRIMITIVE-CHARGE-DECOMPOSITION` only after defining an actual charge with total semantics, correctness, strict positivity, and a non-circular target bridge. It must rerun every hostile slot and may again return zero survivors.

# Bridge Status

## Frozen proof-obligation DAG

| Node | Status | Dependencies / edge semantics |
|---|---|---|
| C1, C2, C3 | imported fixed `AUDIT_PASS` | exact narrow scopes only; C2 branch preserved |
| `LEM-C-UFR-R01-01-CROSS-PERIOD-CARRY` | candidate-complete author-side identity | route-stopped; no target edge |
| `LEM-C-UFR-R01-02-ORDERED-SLACK-IDENTITY` | candidate-complete author-side identity | route-stopped as restatement |
| `OBL-UFR-R02-01-PRIMITIVE-CHARGE-DECOMPOSITION` | open sibling obligation | correctness/totality; no future oracle |
| `OBL-UFR-R02-02-STRICT-CHARGE-POSITIVITY` | open sibling obligation | nonnegative terms and one strict term; hostile exceptions explicit |
| `BR-UFR-R02-03-CHARGE-TO-UNIFORM-REJECTION` | candidate bridge statement only | AND of the two open sibling obligations would contradict B-dm=0 |
| `OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION` | open decisive cut | arbitrary finite unbounded p; no status change |
| canonical emptiness / both N8 branches / N8 | open | distinct downstream obligations |
| N4,N2,N3,N1,F1-X,F1,F0,R | open | fixed downstream DAG; no promotion |

The decisive open cut is unchanged. The sibling charge requirements do not enter the live DAG as established nodes.

## Computation, certificate, and TCB plan

Computation role: exact exploration and falsification only. The Python integer/Fraction runtime, threshold search, and deterministic p<=200 scan are not proof-producing artifacts. There is no finite-reduction theorem, checker source, certificate schema, proof log, solver, Lean source, or replay report for the universal node. Therefore no machine-ready obligation exists in this package.

Mathematical TCB for candidate identities: prompt-locked recurrences, exact integer/rational arithmetic, and the fixed imported C1-C3 scope. Package-identity TCB: UTF-8/JSON parsers, SHA-256, filesystem modes/regularity, and qualified validator SHA-256 `744de3631667de69ba004f3fed3bc327e510837318ae4e827cf48b0fddf9d357`. Non-TCB for universal mathematics: bounded zero hits, hash agreement, package validation, author judgment, and agent agreement.

## Calibrated handoff

Outcome classification proposed to the controller: ordinary `NO_GO_MATHEMATICAL` at route-tournament scope, specifically zero survivors. This does not refute the open node. Next owner is `collatzproof` under `collatz-autonomous-proof-loop`, which may dispatch a sibling r02 discovery route. No desired downstream verdict is assigned.

# Limitations and Nonclaims

## Calibrated conclusion

Imported: C1-C3 and their exact conditional edge remain fixed narrow local results. Observed: all ten hostile slots, two exact route-stopped identities, and the bounded p<=200 replay. Author-side `REF`: six new representations and all preserved inherited mechanisms. Hypothesis only: a future primitive charge decomposition requirement. Established by no new independent evidence: uniform rejection or any downstream target.

The zero-survivor result means only that this tournament found no representation satisfying semantic, obstruction, strict-advantage, and bridge gates. It is not a proof that no successful representation or theorem exists.

Fixed boundary:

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

`NO_MATHEMATICAL_CORRECTNESS_CLAIM`: this discovery packet, its exact identities, bounded computations, zero-survivor selection, package validation, and hashes do not establish or refute the uniform-family node, canonical-core emptiness, either N8 branch, N8, checkpoint totality, F1-X, F1, F0, R, or the Collatz conjecture.
