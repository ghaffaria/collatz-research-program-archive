# Scope

Package outcome proposed to the controller: `P1_DISCOVERY_NO_SURVIVOR_PRIMITIVE_CHARGE_R02`. This is one governed upstream discovery/falsification transition on the unchanged node `OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION`. Novel material is tagged `OBS`, `ANA`, `HYP`, `DEF-C`, `LEM-C`, `OBL`, `OBSX`, or author-side `REF`. The fixed C1-C3 `AUDIT_PASS` labels are imported at exact narrow scope only. No independent audit, certificate replay, readiness promotion, or root-release authority is exercised.

## Target lock and negation

For every arbitrary finite unbounded `p>=2`, retain

```text
a_p=min{a in Z:2^a>3^p},
rho_p=2^a_p/3^p,
E_p(m)=product_(0<=r<p)(1+1/(3(m+2r))),
S_p={odd m>=3:m=3 mod 4 and E_p(m)>=rho_p}.
```

If `S_p` is empty, period `p` is excluded directly and `max(empty)` is forbidden. If `S_p` is nonempty, set `M_p=max S_p` and retain every `m in S_p`.

For the deterministic odd-only trajectory, write

```text
m_0=m,
b_j=v2(3m_j+1),
m_(j+1)=(3m_j+1)/2^b_j,
A_0=0, A_(j+1)=A_j+b_j,
B_0=0, B_(j+1)=3B_j+2^A_j,
A=A_p, B=B_p, d=2^A-3^p,
D=B-dm=2^A(m_p-m).
```

The full canonical-core predicates remain separate: exact return `m_p=m`; `d>0`; `d|B`; `B>d`; primitive valuation word; `b_0=1`; and `m_j>m` for every `1<=j<p`. The target is uniform rejection of every full candidate for every arbitrary finite unbounded period. Its negation is one exact finite `(p,m)` satisfying the nonempty threshold branch and every full deterministic predicate. A bounded zero-hit scan is not the negation.

The r02 sibling hypothesis was `HYP-UFR-R02-PRIMITIVE-CHARGE-DECOMPOSITION`. For a candidate charge family it asks for a finite index set and total terms `chi_i` such that

```text
D=B-dm=sum_i chi_i,
```

followed separately by nonnegativity of every charge and one strict charge on every primitive nonterminal prompt candidate. Only the conjunction could feed candidate bridge `BR-UFR-R02-03-CHARGE-TO-UNIFORM-REJECTION`.

## Morphology and initial obligation DAG

The quantifier is universal over an unbounded union of exactly decidable finite slices. Per-period finiteness does not provide a uniform theorem. A finite local-charge identity is easy to manufacture because `D` is a finite affine defect; the decisive burden is a non-circular sign theorem that preserves word order, strict prefixes, variable modulus, primitivity, rotation, terminal semantics, and the C2 branch split.

```text
OBL-UFR-R02-01 exact total charge decomposition [open at live-route scope]
AND OBL-UFR-R02-02 strict charge positivity [open]
=> BR-UFR-R02-03 [candidate bridge only]
=> OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION [open]
AND C1/C2 [imported fixed AUDIT_PASS, exact conditional scope]
=> OBL-PD-R01-CANONICAL-CORE-EMPTY [open]
=> OBL-N8-R01-PERIODIC-DIVISIBILITY [open]
AND OBL-N8-R01-APERIODIC-IMAGE [open]
=> N8/N4/N1/F1-X/F1/F0/R [open].
```

The bridge deficit is an independently attackable sign mechanism, not another exact expansion of `D`. The cheapest obstruction is therefore to freeze an explicit formula first, then test its sign on primitive nonterminal prompt candidates and compare its positivity obligation with `D>0`, strict prefixes, and exact return.

# Representations

## Duplicate-family test

Four nonduplicate families were admitted after comparing `(source object, index set, charge formula, promised sign theorem, bridge, falsifier)`.

- A rotation-average formula was dropped before admission: affine conjugacy makes every normalized rotated defect a copy of `D`, so it duplicates the primitive-factor single-defect card.
- A maximal-run renewal formula was dropped before admission: it only groups consecutive terms of the weighted valuation-step card and supplies no new identity. The grouped-sign idea remains recorded under `RUN-DROP-DIVERGENCE` and the r03 sibling.
- A prefix-area-plus-balancing-term formula was dropped before admission: summation by parts turns it into the prefix-coboundary card with a renamed final negative balance.

Thus terminology, pictures, rotations, and fixed regroupings were not counted as independent support.

## Card PC-R02-A — weighted valuation-step defect

Status: `DEF-C` plus candidate-complete algebraic identity; route `REF` author-side.

Source is `(p,m,b_0,...,b_(p-1))` with positive integer valuations, prefix exponents `A_j`, and the deterministic decoder. Codomain is `Z`. The finite index set is `I={0,...,p-1}` and

```text
w_j=3^(p-1-j)2^A_j,
chi_j=w_j[1-m(2^b_j-3)].
```

Candidate decomposition derivation:

```text
B=sum_j w_j,
2^A-3^p=sum_j w_j(2^b_j-3),
D=B-dm=sum_j chi_j.
```

The formula is total, contains no division, and uses only the frozen finite start and word. It preserves arbitrary `p`, but its sign mechanism fails structurally: `d>0` implies `A>p log_2(3)>p`, so some integer `b_j>=2`; for `m>=3`, that term has `1-m(2^b_j-3)<=1-m<0`. Hence any `d>0` prompt card contains a negative charge. The formula has no route to OBL-UFR-R02-02.

Primitive, terminal, proper-power, and rotation annotations do not repair this termwise sign. The exact theorem advantage is only decomposition, not positivity. First failed predicate: `STRICT_CHARGE_POSITIVITY`.

## Card PC-R02-B — Euclidean residue plus Archimedean budget

Status: `DEF-C` plus candidate-complete algebraic identity; route `REF` author-side.

On the canonical `d>0` branch, use the same positive contributions `w_j=3^(p-1-j)2^A_j` and the total Euclidean divisions

```text
w_j=dq_j+r_j, 0<=r_j<d.
```

The index set is `I={0,...,p-1,*}` and

```text
chi_j=r_j,
chi_*=d(sum_j q_j-m).
```

Then

```text
D=B-dm=sum_j r_j+d(sum_j q_j-m)=sum_i chi_i.
```

For total semantics, if `d<=0` the canonical predicate already fails and the definition uses the singleton index `I={*}`, `chi_*=D`; no modulus, maximum, or denominator is formed. Empty `S_p` is still a direct period exclusion.

The residue terms are nonnegative, but the only global budget term is `D-R` where `R=sum r_j`. Proving `chi_*>=0` and `R>0` is exactly the strengthened endpoint claim `D>=R>0`; no sign advantage has been gained from modular data. Under `D=0`, either `R>0` forces the budget term negative or `R=0` leaves every residue and budget term zero, so strictness is not supplied by the decomposition itself.

The exact primitive nonterminal prompt candidate `(p,m)=(34,47)` below has `d>0`, all strict prefixes, `B>d`, and a primitive word, yet `chi_*=-909525920006977753`. First failed predicates: `STRICT_CHARGE_POSITIVITY` and `STRICT_THEOREM_ADVANTAGE`.

## Card PC-R02-C — least-period primitive-factor defect

Status: `DEF-C` plus candidate-complete factor identity; route `REF` author-side.

Let the finite word have least word period `r`, write `p=kr`, let `u` be its first block, `C=2^A_r`, `G=3^r`, and

```text
Q_k=sum_(0<=t<k) C^t G^(k-1-t).
```

The index set is the singleton `{0}` and

```text
chi_0=Q_k[B_r-(C-G)m].
```

Repeated affine composition gives the candidate identities

```text
B_p=Q_k B_r,
d_p=C^k-G^k=Q_k(C-G),
D_p=Q_k[B_r-(C-G)m]=chi_0.
```

Everything is total and computable from the finite word; least period is not a target oracle. The card correctly handles a proper power such as `(2,2)=(2)^2`, where `Q_2=7`, but at primitive scope `k=1`, `Q_1=1`, so `chi_0=D`. Its positivity statement is exactly `D>0`, while exact return gives `D=0`; no intermediate theorem has become easier. On `(34,47)`, the primitive word has least period 34 and `chi_0=D=-864691128455135232`.

Terminal and proper-power descent therefore do not reject primitive words, and rotation requires the distinguished minimum and transformed `B`. First failed predicate: `STRICT_THEOREM_ADVANTAGE`.

## Card PC-R02-D — prefix-gap coboundary charges

Status: `DEF-C` plus candidate-complete telescoping identity; route `REF` author-side.

For `0<=j<=p`, define the exact prefix defect

```text
Delta_j=B_j-(2^A_j-3^j)m=2^A_j(m_j-m).
```

The index set is `I={0,...,p-1}` and

```text
chi_j=Delta_(j+1)-Delta_j.
```

Because `Delta_0=0` and `Delta_p=D`, the exact total identity is

```text
sum_j chi_j=Delta_p-Delta_0=D.
```

The formula is total and lossless. It is also a pure coboundary. For an assumed strict-minimum exact-return core, `Delta_j>0` for `1<=j<p` and `Delta_p=0`; consequently the last term is

```text
chi_(p-1)=-Delta_(p-1)<0.
```

Thus the advertised positivity is the source excursion/return contradiction written as a discrete derivative, not a new sign mechanism. Terminal cycles and proper powers telescope to zero and do not force a strict term. On `(34,47)`, the minimum coboundary term is `-927741523238322176` and the total is `D=-864691128455135232`. First failed predicates: `CHARGE-TELESCOPING-ZERO` and `STRICT_CHARGE_POSITIVITY`.

## Representation tournament table

| Charge family | Semantic/decomposition gate | Obstruction/sign gate | Exact advantage | First failed predicate | Decision |
|---|---|---|---|---|---|
| `PC-R02-A-WEIGHTED-VALUATION-DEFECT` | total exact integer decomposition | every `d>0` word has a negative `b_j>=2` term | exposes valuation atoms | strict positivity | `REF` |
| `PC-R02-B-EUCLIDEAN-RESIDUE-BUDGET` | total piecewise exact decomposition | global budget is negative on `(34,47)`; sign is `D>=R` | local residues nonnegative | positivity/strict advantage | `REF` |
| `PC-R02-C-PRIMITIVE-FACTOR-DEFECT` | total exact least-period factorization | primitive case is the singleton `D` | strips proper powers | strict advantage | `REF` |
| `PC-R02-D-PREFIX-COBOUNDARY` | total lossless telescoping identity | final term is negative under strict-prefix return | exact prefix translation | telescoping zero/positivity | `REF` |

No card passes all semantic, obstruction, measurable-advantage, and bridge gates. Survivor count is zero.

## Translation contracts

All four source objects use the prompt-locked deterministic odd-only word. No card changes direct to inverse dynamics.

1. `PC-R02-A`: encoding sends the word to suffix-weighted valuation atoms. Summation decodes only `D`; individual orbit states and strict prefixes are lost unless the complete source is retained. Forward identity is exact. Reverse lifting from nonnegative atoms fails because a `d>0` word necessarily has a negative drop atom.
2. `PC-R02-B`: encoding sends each positive contribution to quotient/remainder modulo the word-dependent `d` and retains one Archimedean budget. Coverage and exact recombination are total on `d>0`; `d<=0` is separately totalized. The modular part loses sign/order, while the budget restores exactly the endpoint defect whose sign is open.
3. `PC-R02-C`: encoding sends a word to its least primitive block, repetition count, and affine factor `Q_k`. Proper-power decoding is exact. On primitive words the encoding is the identity and supplies no reduction.
4. `PC-R02-D`: encoding sends each prefix state to `Delta_j` and each edge to its coboundary. It is lossless with the full prefix sequence. Terminal semantics are exact, but strict return forces a negative final edge rather than positivity.

Every contract preserves the C2 empty/nonempty split: charges are never formed for an empty threshold set. Every nonempty card retains `p,m`, the full deterministic word, `d>0`, `d|B`, `B>d`, primitivity, `b_0=1`, and strict-prefix predicates as distinct fields. None supplies a reverse sign bridge.

## Candidate objects and two-obligation barrier

The exact finite decompositions above are author-side candidate identities only:

- `LEM-C-UFR-R02-A-WEIGHTED-DEFECT-IDENTITY`;
- `LEM-C-UFR-R02-B-EUCLIDEAN-BUDGET-IDENTITY`;
- `LEM-C-UFR-R02-C-PRIMITIVE-FACTOR-IDENTITY`;
- `LEM-C-UFR-R02-D-COBOUNDARY-IDENTITY`.

Their internal formulas are total under the stated branches and are independently attackable. However, each associated strict-positivity statement is either exactly false on an in-scope primitive nonterminal prompt candidate or collapses to the endpoint/return claim. Thus no candidate object crosses the two-obligation barrier. `OBL-UFR-R02-01` remains open at live-route scope because no surviving charge object is eligible for audit; `OBL-UFR-R02-02` remains open universally and is author-side `REF` for each of the four exact definitions.

# Falsifiers

## Exact charge witness `(p,m)=(34,47)`

Exact arithmetic gives

```text
E_34(47)=133614768794174152698107499485593600/
         114901032711746057310342736350789339,
rho_34=18014398509481984/16677181699666569,
E_34(47)-rho_34=
9500693065071654442479851872976896/
114901032711746057310342736350789339 > 0.
```

The deterministic states are

```text
47,71,107,161,121,91,137,103,155,233,175,263,395,593,445,167,251,
377,283,425,319,479,719,1079,1619,2429,911,1367,2051,3077,577,433,
325,61,23.
```

The valuation word is

```text
(1,1,1,2,2,1,2,1,1,2,1,1,1,2,3,1,1,2,1,2,1,1,1,1,1,3,1,1,1,4,2,2,4,3).
```

It has least period 34, never reaches 1 in the displayed prefix, has `b_0=1`, and every intermediate state through index 33 is strictly greater than 47. Also

```text
A=55,
d=19351615319297399>0,
B=44834791551842521>d,
B=2d+6131560913247723,
D=B-dm=-864691128455135232,
m_34=23.
```

It is therefore an exact primitive nonterminal prompt candidate that passes the envelope, `d>0`, `B>d`, `b_0=1`, and every strict prefix but fails divisibility and return. It triggers the prompt-wide positivity requirement before any target conclusion. Recorded exact charge failures are:

```text
PC-R02-A minimum step charge = -1053842312804696064;
PC-R02-B residue sum = 44834791551842521,
           global budget charge = -909525920006977753;
PC-R02-C singleton charge = D = -864691128455135232;
PC-R02-D minimum coboundary charge = -927741523238322176.
```

These exact computations are author-side falsification evidence for the four proposed sign theorems, not evidence about the universal target.

## Fourteen mandatory hostile slots

1. `ENVELOPE-TAIL` — `TRIGGERED`: exact rational arithmetic gives `E_70(3)<2<=E_71(3)`; since `1<rho_p<2`, an envelope-only tail rejection fails.
2. `PROJECTION-NONDECODER` — `TRIGGERED`: `(71,3)` passes the envelope but follows `3->5->1`, so the projection does not decode a period-71 core.
3. `BOUNDED-SCANS` — `TRIGGERED` against promotion: the frozen `p<=14` scan and revalidated r01 `p<=200` scan with 11,974 starts and zero returns are non-universal.
4. `EMPTY-THRESHOLD` — `TRIGGERED` against branch erasure: an empty `S_p` excludes only that period; no maximum or charge is formed.
5. `TERMINAL-RATIONAL-NEGATIVE` — `TRIGGERED`: `(2)`, rotations of `(1,1,3)`, and all-ones preserve the terminal, rotation, and sign failures.
6. `PROPER-POWER-PRIMITIVITY` — `TRIGGERED`: `(2,2)->(2)` gives `Q_2=7` but no descent for primitive words.
7. `UNBOUNDED-RUN` — `TRIGGERED`: `2^N-1` retains arbitrary valuation-one prefixes, defeating bounded charge memory.
8. `RUN-DROP-DIVERGENCE` — `TRIGGERED`: starts 7 and 23 share an initial run and then have different drops; fixed run templates do not control block signs.
9. `VARIABLE-MODULUS-ORDER` — `TRIGGERED`: residue charges lose sign and order; the restored budget is the open Archimedean defect.
10. `TARGET-BOUNDARY` — `TRIGGERED` against promotion: every downstream node and release gate remains open.
11. `CHARGE-CIRCULARITY` — `TRIGGERED`: primitive-factor positivity is `D>0`; coboundary positivity rewrites strict-prefix/return; neither is a new theorem.
12. `CHARGE-TELESCOPING-ZERO` — `TRIGGERED`: a strict-return path gives a negative final coboundary, while terminal/proper-power cycles telescope to zero.
13. `CHARGE-TOTALITY` — `NOT_TRIGGERED` at definition level: all four definitions are total, and the Euclidean family branches explicitly at `d<=0`; totality does not rescue positivity.
14. `CHARGE-LOCALITY-ORACLE` — `NOT_TRIGGERED` at definition level: all terms use only the finite start, word, prefixes, least period, or Euclidean data. No future-return oracle is hidden; the routes fail openly at sign/advantage.

## Route stop decisions

All four r02 definitions stop at their recorded first failed predicates. Every r01 route and first failed predicate remains active: cross-period threshold induction, first-surplus slack, variable-modulus carry, primitive-necklace induction, unbounded-memory rank, unnamed linear-form gap, bare divisibility, fixed cyclotomic/modulus, unproved primitive reduction, unchanged-`B` rotation, bounded period, probabilistic/average drift, bounded finite-state plus bounded correction plus globally bounded block, and envelope-as-universal-sieve. No inherited branch is revived by naming a summand a charge.

# Survivors

Survivor count: zero.

No symbolic survivor is handed directly to P7 and no machine-ready obligation is handed to Compiler. The four exact decompositions are route-stopped author-side identities. The `(34,47)` arithmetic is a bounded exact witness against these sign formulations only.

`ZERO_SURVIVOR_BRANCH:` preserve the r01 package, all inherited first failed predicates, the four r02 charge definitions, all fourteen hostile slots, and the exact `(34,47)` charge witness. Return the unchanged decisive cut to `collatzproof`. The proposed versioned sibling is `HYP-UFR-R03-PRIMITIVE-CANCELLATION-MATCHING`: allow signed valuation-defect atoms, construct an explicit finite sign-reversing matching that covers every negative atom using permitted order data, and separately prove a primitive boundary-surplus atom remains unmatched under all canonical pre-return predicates. It must retain unbounded matching state, defeat `(34,47)`, terminal/proper-power/rotation witnesses, and supply a theorem advantage not equivalent to `D>0`. This is a hypothesis specification, not a survivor.

# Bridge Status

## Frozen candidate proof-obligation DAG

| Node | Status | Dependencies / edge semantics |
|---|---|---|
| C1, C2, C3 | imported fixed `AUDIT_PASS` | exact narrow scopes only; C2 branch preserved |
| four `LEM-C-UFR-R02-*` decomposition identities | candidate-complete author-side | all corresponding routes stopped; no target edge |
| `OBSX-UFR-R02-P34-M47-CHARGE-SIGN` | author-side exact witness | rejects the four prompt-wide sign claims; no universal target implication |
| `OBL-UFR-R02-01-PRIMITIVE-CHARGE-DECOMPOSITION` | open live-route obligation | no surviving charge definition eligible for downstream audit |
| `OBL-UFR-R02-02-STRICT-CHARGE-POSITIVITY` | open universally; `REF` for four definitions | exact sign witness and restatement obstructions |
| `BR-UFR-R02-03-CHARGE-TO-UNIFORM-REJECTION` | candidate bridge statement only | AND edge; premises remain open, no survivor |
| `HYP-UFR-R03-PRIMITIVE-CANCELLATION-MATCHING` | hypothesis sibling only | new obligations not yet instantiated |
| `OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION` | open decisive cut | arbitrary finite unbounded `p`; no status change |
| canonical emptiness, both N8 branches, N8 | open | distinct downstream obligations |
| N4,N2,N3,N1,F1-X,F1,F0,R | open | fixed downstream DAG; no promotion |

The decisive target-reaching cut is unchanged. The r03 sibling would require two versioned obligations:

```text
OBL-UFR-R03-01-EXACT-CANCELLATION-MATCHING:
  total finite matching, exact mass preservation, no target oracle, full decoder.
OBL-UFR-R03-02-PRIMITIVE-UNMATCHED-SURPLUS:
  one positive unmatched boundary atom under the exact retained candidate assumptions,
  with proper-power, rotation, terminal, and (34,47) exceptions typed.
```

No edge from these hypotheses enters the live DAG.

## Computation, certificate, and TCB plan

Computation role: exact exploration and falsification only. Python integer and `Fraction` arithmetic reproduced the r01 package validator result and generated the exact `(5,19)` and `(34,47)` charge witnesses. No finite-reduction theorem, checker schema, solver proof object, Lean source, certificate, or independent replay report exists for the universal node. Therefore no machine-ready obligation exists.

Mathematical candidate dependencies are only the prompt-locked recurrences, finite sums, Euclidean division, least word period, and exact integer/rational arithmetic. Package-identity TCB is UTF-8/JSON parsing, SHA-256, filesystem regularity/modes, and the qualified validator identified in the visibility ledger. Non-TCB for universal mathematics includes bounded zero hits, package validation, hash agreement, author-side computations, and agent agreement.

## Calibrated handoff

Proposed controller classification: ordinary `NO_GO_MATHEMATICAL` at the four-family primitive-charge tournament scope. It neither refutes the sibling hypothesis class in full nor changes any mathematical node. Next owner is `collatzproof` under `collatz-autonomous-proof-loop`, which may preserve the negative result and decide whether to version the cancellation-matching sibling. No desired controller or auditor verdict is assigned.

# Limitations and Nonclaims

Imported: C1-C3 and their exact conditional edge remain fixed narrow local results. Observed: four exact finite decomposition identities, four first failed predicates, all fourteen hostile slots, and exact charge arithmetic on bounded candidates. Author-side `REF`: the four r02 charge definitions as routes to the strict-positivity obligation. Hypothesis only: a future signed cancellation matching. Established by no new independent evidence: uniform-family rejection or any downstream target.

The zero-survivor result means only that these four explicit charge mechanisms do not satisfy semantic, obstruction, strict-advantage, and bridge gates. It is not a claim that no successful charge, matching, representation, or theorem exists.

Fixed boundary:

```text
p3_admissible=false
p3_started=false
integration_started=false
OBL-UFR-R02-01-PRIMITIVE-CHARGE-DECOMPOSITION=open
OBL-UFR-R02-02-STRICT-CHARGE-POSITIVITY=open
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

`NO_MATHEMATICAL_CORRECTNESS_CLAIM`: this discovery packet, its candidate identities, exact witnesses, bounded computations, zero-survivor selection, package validation, and hashes do not establish or refute the uniform-family node, canonical-core emptiness, either N8 branch, N8, checkpoint totality, F1-X, F1, F0, R, or the Collatz conjecture.
