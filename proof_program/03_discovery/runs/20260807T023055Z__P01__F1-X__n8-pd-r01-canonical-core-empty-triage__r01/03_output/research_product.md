# Scope

Package outcome from the candidate bytes: `P1_DISCOVERY_SEPARATOR_SURVIVOR`. This is upstream discovery and falsification only. New mathematics is tagged `OBS`, `ANA`, `HYP`, `DEF-C`, `LEM-C`, `CERT-C`, `OBL`, `OBSX`, or author-side `REF`. The fixed P7 labels are imported at exact scope and are not re-audited.

## Target lock and negation

For a positive primitive ordered word `w=(b_0,...,b_(p-1))` with arbitrary finite unbounded `p>=2`, every `b_i>=1`, define

```text
A_0=0, A_i=sum_(h<i)b_h, A=A_p,
B_0=0, B_(i+1)=3B_i+2^A_i, B=B_p,
d=2^A-3^p.
```

The target `OBL-PD-R01-CANONICAL-CORE-EMPTY` says that no such word satisfies, separately,

```text
d>0; d|B; B>d; b_0=1;
3^j B+B_j d > 2^A_j B for every 1<=j<p.
```

The strict inequalities are exactly `m_j>m_0` under the fixed audited reconstruction. Primitivity remains the exact non-proper-power predicate with imported descent/lift data. The negation is one complete word at one finite period satisfying every predicate. One witness would be an author-side candidate requiring fresh independent replay; absence through any finite horizon does not establish emptiness.

The raw map remains `C(n)=n/2` for even `n`, `C(n)=3n+1` for odd `n`, with state `1` terminal. The exact target is open.

## Morphology and initial obligation DAG

This is universal emptiness over an unbounded disjoint union of finite ordered-word spaces. Each fixed word is exactly decidable, but there is no period bound. The local arithmetic is deterministic and lossy only when representations discard order or Archimedean sign. The bridge deficit is finite-per-period to uniform-all-period closure.

```text
fixed audited BL-PD-R01-01..03
AND OBL-PD-R01-CANONICAL-CORE-EMPTY [open]
=> OBL-N8-R01-PERIODIC-DIVISIBILITY [open]

A2 forward only
AND periodic exclusion [open]
AND aperiodic exclusion [open]
=> N8 [open]
```

The candidate route adds:

```text
LEM-R01-01 envelope
AND LEM-R01-02 per-period finite minimum bound
AND OBL-R01-UNIFORM-FAMILY-REJECTION [open]
=> canonical-core emptiness [open].
```

The last open premise still quantifies over arbitrary unbounded `p`; no numeric completion score is assigned.

# Representations

## Duplicate-family test

Candidates were compared after removing terminology by `(full source object, augmented target, transition relation, observable, promised lemma, bridge, falsifier)`. The excursion and prefix-record cards are exact coordinate rewrites of the same core and are not counted as support for the survivor. Run compression contributes one auxiliary congruence to R01 but does not survive independently. The variable-modulus walk has a genuinely different zero-sum observable and is rejected for lost order/sign.

`ANA-PD-CORE-R01`: distinct-state packing resembles an extremal rearrangement: sort a finite primitive orbit and replace it by the smallest possible odd state set. Anti-analogy: there is no compactness theorem or uniform period bound; the envelope grows with `p` and cannot close the infinite family.

## Tournament table

| Representation | Semantic gate | Obstruction gate | Exact advantage | Decisive deficit | Decision |
|---|---|---|---|---|---|
| `R01-PER-PERIOD-DISTINCT-STATE-ENVELOPE` | Retains the entire core and appends exact states, sorting, product, `rho_p`, `E_p`, and `M_p`; arbitrary `p` stays explicit. | Passes all eight slots at candidate scope; finite scans are explicitly non-universal. | New exact inequality `rho_p<=2^A/3^p<=E_p(m)` and a finite deterministic-start reduction for every fixed `p`. | No uniform theorem rejects the infinitely many finite start sets; envelope alone admits every `p>=71`. | `DEF-C/LEM-C` survivor for independent symbolic audit, not target closure. |
| `R02-MINIMUM-EXCURSION-CARRY` | Exact invertible augmentation by `h_j=m_j-m`. | Long positive excursions and unbounded memory remain; `m=3 mod 4` is too weak. | Local recurrence only. | “No positive excursion” is definitionally the original core. | Author-side `REF` at strict-advantage gate. |
| `R03-PREFIX-FIXED-POINT-RECORD` | Exact when all original data are retained. | Initial `b=1` runs have `2^A_j-3^j<0`, so every record inequality is automatic. | Divides the existing strict prefix inequality by positive quantities. | No new record theorem; restates minimum normalization. | Author-side `REF`. |
| `R04-VARIABLE-MODULUS-ZERO-SUM-WALK` | Divisibility becomes exact zero-sum modulo `|d|`. | Terminal all-two and negative all-one families are zero-sum; sign and minimum order vanish. | Exact congruence identity. | Modulus varies with unbounded `(A,p)` and no ordered positivity lift excludes all words. | Author-side `REF`. |
| `R05-RUN-DROP-NECKLACE` | Exact run/drop formulas retain finite words. | `2^N-1` has arbitrary initial run length; starts `7` and `23` share run length but different drops. | Congruence `m=-1 mod 2^(ell+1)`. | Drop count/run length unbounded and no well-founded reduction. | Author-side `REF` as a standalone route; congruence retained as R01 auxiliary. |

## Translation contract for survivor R01

Source domain: full primitive minimum-normalized arithmetic cores at arbitrary `p>=2`.

Target domain: the same full core card, augmented with reconstructed states `m_i`, minimum `m=m_0=B/d`, the sorted state set `s_0<...<s_(p-1)`, and

```text
a_p=min{a in Z: 2^a>3^p},
rho_p=2^a_p/3^p,
E_p(m)=product_(0<=r<p)(1+1/(3(m+2r))).
```

Encoding: use imported audited P1 to reconstruct states and imported P3 to obtain distinctness and the unique minimum; sort the exact finite set and append the rational observables. Decoder: forget the appended fields, recovering the entire original core. Thus `d>0`, `d|B`, `B>d`, `b_0=1`, all prefix inequalities, order, primitivity, and arbitrary unbounded `p` are retained separately. The optional projection to `(p,m,E_p)` is one-way and may be used only for exclusion.

Forward bridge candidate:

```text
rho_p <= 2^A/3^p
       = product_i(1+1/(3m_i))
       <= product_r(1+1/(3(m+2r))) = E_p(m).
```

The first inequality uses integer `A` and `d>0`. The equality is the imported exact cycle-product identity. For the last inequality, primitive distinct positive odd states sort as `s_r>=m+2r`, and the factor decreases with its state.

Per-period bridge candidate: `E_p(m)` strictly decreases to `1` as odd `m` grows, while `rho_p>1`. Therefore

```text
M_p=max{odd m>=3: E_p(m)>=rho_p}
```

exists when the set is nonempty; otherwise that period is excluded by the envelope alone. Also `b_0=1` and exact odd successor semantics give `m=3 mod 4`. Every fixed `p` therefore has only finitely many candidate minima `3<=m<=M_p`, `m=3 mod 4`, and the deterministic odd-only orbit decides the remaining word.

Information loss: none in the augmented target; sorting loses order only in the optional necessary-condition projection and has no decoder. This projection cannot support an existence claim. TCB: exact integer/rational definitions and the fixed audited P1-P3 dependencies. Bounded Python output is non-TCB for universal emptiness.

Exact theorem advantage: an explicit finite-start reduction for each fixed period, rather than enumeration of all compositions, and a finite exact period sieve. Exact target connection still requires a uniform rejection theorem over every arbitrary unbounded `p`.

## Candidate objects and two-theorem barrier

`DEF-PD-CORE-R01-ENVELOPE-PACKET`: the augmented full-core card above. It contains no period cap, future-time oracle, no-cycle premise, or chosen successful branch.

Tool-correctness candidates:

1. `LEM-PD-CORE-R01-01-DISTINCT-STATE-ENVELOPE`: the displayed rational sandwich for every core.
2. `LEM-PD-CORE-R01-02-PER-PERIOD-FINITE-MINIMUM-BOUND`: exact existence and computability of `M_p` for each fixed `p`, including `m=3 mod 4`.
3. `LEM-PD-CORE-R01-03-INITIAL-ONE-RUN-CONGRUENCE`: if the first `ell` valuations equal one then `m=-1 mod 2^(ell+1)`; this may prune each finite start set.

Target-connection candidate:

```text
For every p>=2, every odd m=3 mod 4 with m<=M_p fails, under its exact deterministic valuation word, at least one of return-at-p, strict-prefix-minimum, primitivity, or the full core predicates.
```

Together with LEM-R01-01/02 this would imply core emptiness. It is `OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION`, remains open, and may be equivalent in difficulty to the target absent new uniform ordered/divisibility structure. Correctness and connection are not merged.

# Falsifiers

## Eight mandatory primary slots

1. `TERMINAL-CORE` — `TRIGGERED`: `(2)` gives `A=2,B=1,d=1,B=d,x=1`. It defeats bare divisibility and terminal return.
2. `RATIONAL-ROTATIONS` — `TRIGGERED`: `(1,1,3)` gives `A=5,B=19,d=5,x=19/5`; rotations yield `B=19,31,49`. Exact prefix differences for those rotations change sign, so unchanged-`B` and real-only arguments fail.
3. `NEGATIVE-DENOMINATOR` — `TRIGGERED`: all ones gives `d=-B<0,x=-1` and even satisfies the modular zero-sum identity.
4. `PROPER-POWER-PRIMITIVITY` — `NOT_TRIGGERED` against R01 because imported audited P3 supplies exact descent/lifts; `(2,2)` to `(2)` still kills every unbridged primitive restriction.
5. `P-EQUALS-ONE` — `TRIGGERED`: the empty `p=1` source boundary supplies no induction step or bound for `p>=2`.
6. `UNBOUNDED-P` — `TRIGGERED`: exact bounded scans stop at `p=14` and `p=200`. R01 survives only because its definitions quantify over arbitrary `p`; the universal bridge remains open.
7. `MINIMUM-AND-LIFTS` — `NOT_TRIGGERED` against R01: minimum uniqueness and `b_0=1` are imported only after primitive distinctness, all original data remain in the augmented target, and no representative is substituted for its lifts. Starts `7` and `23` remain hostile fixtures.
8. `TARGET-BOUNDARY` — `TRIGGERED` against promotion: no downstream node changes status.

## Exact bounded regressions, discovery-only

`OBS-PD-CORE-R01-P14-WORD-SCAN`: using the imported derived budget only to make each fixed period finite, exact enumeration of first-normalized words for `2<=p<=14` examined `1,573,199` words. `1,275,587` had `d>0`, `1,275,239` were additionally primitive, and none had `d|B`. This has no force for `p>14`.

`OBS-PD-CORE-R01-P200-START-SCAN`: exact rational evaluation of `M_p` and deterministic odd-only transitions for `2<=p<=200` left `11,974` starts with `m=3 mod 4` to inspect. `11,948` first returned to/below `m` before step `p`, and `26` did not return at step `p`; zero core candidates remained. The largest bound in this horizon was `M_200=12625`. This is `CERT-C` author-side output with no included checker artifact or independent replay and no universal force.

The envelope alone excludes the exact finite period list

```text
2,4,6,7,9,12,14,19,24,26,31,36,48,53
```

inside the checked range. The finite rational comparisons are exploration evidence only here.

`OBSX-PD-CORE-R01-ENVELOPE-TAIL`: exact rational products give `E_70(3)<2` and `E_71(3)>=2`. Since always `1<rho_p<2`, the envelope's maximum test cannot exclude any period `p>=71`. This is a structural obstruction to R01 as a stand-alone universal period sieve.

`OBSX-PD-CORE-R01-LONG-RUNS`: for `n_N=2^N-1`, the first `N-1` valuation-one states are exactly `3^j 2^(N-j)-1` and strictly increase. Exact checks for `2<=N<=128` matched the formula. Symbolically, the formula holds for arbitrary `N`; no bounded run-memory closure is admissible. Starts `7` and `23` replay as

```text
7 -> 11 -> 17 -> 13 -> 5 -> 1, valuations 1,1,2,3,4
23 -> 35 -> 53 -> 5 -> 1, valuations 1,1,5,4.
```

The common initial run does not determine whether the next valley remains above the start.

## Route stop decisions

- R02 stops because its no-positive-excursion claim is an invertible restatement.
- R03 stops because negative prefix denominators make long-growth prefix constraints automatic.
- R04 stops because terminal and negative divisibility families satisfy its defining zero-sum mechanism and no ordered positivity lift exists.
- R05 stops as a universal route because run lengths and drop data are unbounded; only its congruence is retained.
- R01 continues only as a narrow candidate per-period reduction. The structural tail obstruction forbids claiming that its envelope alone solves the open cut.

No killed branch is silently revised.

# Survivors

Survivor count: one.

`R01-PER-PERIOD-DISTINCT-STATE-ENVELOPE` has status `DEF-C/LEM-C`, candidate-complete author-side derivations only. Its strict advantage is the exact state-packing envelope and finite candidate-minimum set for each fixed period. It does not produce a finite set across all periods and does not establish the target.

The cheapest remaining falsifier is an exact core word violating the envelope (which would kill LEM-R01-01), or a fixed period for which the claimed `M_p` construction misses a deterministic core start (which would kill LEM-R01-02). No such witness was found in the bounded regressions; that absence is not an audit verdict.

`ZERO_SURVIVOR_BRANCH:` if independent audit finds either candidate lemma false or quantifier-misaligned, preserve every obstruction and rejected route, issue a new version with zero survivors, and return the unchanged arbitrary-period core node to a sibling discovery route. Do not repair frozen r01.

# Bridge Status

## Frozen candidate proof-obligation DAG

| Node | Status | Dependencies | Edge semantics / excluded scope |
|---|---|---|---|
| `BL-PD-R01-01..04` | imported fixed `AUDIT_PASS` | fixed P7 report hashes | exact normalization/equivalence only; no emptiness |
| `LEM-PD-CORE-R01-01` | `LEM-C candidate-complete` | P1/P2/P3 exact scope | rational necessary envelope; no independent audit |
| `LEM-PD-CORE-R01-02` | `LEM-C candidate-complete` | LEM-01, exact monotonicity | finite for each fixed p, not globally finite |
| `LEM-PD-CORE-R01-03` | `LEM-C candidate-complete` | exact valuation-one recurrence | auxiliary pruning only |
| `CERT-C-PD-CORE-R01-P200-START-SCAN` | `CERT-C` | bounded exact Python run | no checker package/replay; p<=200 only |
| `OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION` | open decisive route cut | arbitrary unbounded p | cannot be replaced by infinitely many finite scans |
| `OBL-PD-R01-CANONICAL-CORE-EMPTY` | open | candidate AND edge above | no status change |
| periodic and aperiodic exclusions | open | distinct branch obligations | both needed for N8 |
| `N8,N4,N1,N2,N3,F1-X,F1,F0,R` | open | fixed downstream DAG | not attacked |

Every new edge has AND semantics. The candidate source-to-envelope map is total only on the full canonical-core domain and is one-way after projection. The augmented representation is lossless; the projected necessary condition has no existence decoder. The decisive open cut is `OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION`, and the target itself remains open.

## Computation, certificate, and TCB plan

Computation role in this run: exact exploration and falsification. The two bounded scans are not proof-producing artifacts because the exact 12-file contract contains no checker source, certificate schema, or replay report for them. A downstream compiler may, only after symbolic audit of LEM-R01-01/02, define a bounded certificate for a fixed horizon; such a certificate would still require a separately stated scope and could not close arbitrary `p`.

Mathematical dependency ledger: fixed ordered recurrence; imported audited P1 exact reconstruction, P2 product identity, and P3 distinctness/minimum; monotonicity of `1+1/(3x)`; finite sorting of distinct odd integers; exact deterministic odd-only valuation; elementary integer congruence.

Package-identity TCB: UTF-8/JSON parsers, SHA-256, filesystem regularity/modes, qualified validator SHA-256 `744de3631667de69ba004f3fed3bc327e510837318ae4e827cf48b0fddf9d357`.

Non-TCB for universal mathematics: bounded scan outcomes, absence of a witness, package validation, hash agreement, author judgment, and agent agreement.

## Handoff packet

Next owner: controller `collatzproof` using `collatz-autonomous-proof-loop`. Recommended controller question: route the frozen symbolic envelope lemmas to a fresh independent auditor, or return the explicit uniform-family-rejection deficit to sibling discovery. The discovery author proposes no audit verdict. Compilation is not requested as a universal route; the p<=200 computation is not a certificate package.

Frozen candidate IDs:

```text
R01-PER-PERIOD-DISTINCT-STATE-ENVELOPE
LEM-PD-CORE-R01-01-DISTINCT-STATE-ENVELOPE
LEM-PD-CORE-R01-02-PER-PERIOD-FINITE-MINIMUM-BOUND
LEM-PD-CORE-R01-03-INITIAL-ONE-RUN-CONGRUENCE
CERT-C-PD-CORE-R01-P200-START-SCAN
OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION
```

Re-import only an independent exact report with claim scope, assumptions, raw report bytes, and digest.

# Limitations and Nonclaims

## Calibrated conclusion

Imported and fixed: P1-P4 remain narrow audited local normalization/equivalence results. Observation: exact hostile fixtures, the envelope tail obstruction, and bounded scan outputs. Candidate: one per-period envelope representation and three candidate lemmas. Author-side `REF`: four representation routes and all inherited killed mechanisms without a new exact hypothesis.

Established by no new independent evidence here: canonical-core emptiness. The survivor only converts each fixed-period slice into a finite start set and exposes why this does not become a finite all-period theorem.

Open: the uniform family rejection, canonical-core emptiness, periodic exclusion, aperiodic sibling, N8, N4, N1, N2, N3, F1-X, F1, F0, R, all downstream gates, and release.

Fixed boundary:

```text
p3_admissible=false
p3_started=false
integration_started=false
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

`NO_MATHEMATICAL_CORRECTNESS_CLAIM`: this discovery packet, its candidate derivations, exact bounded computations, package validation, hashes, and survivor do not establish or refute canonical-core emptiness, the selected periodic exclusion, N8, checkpoint totality, F1-X, F1, F0, R, or the Collatz conjecture.
