# Independent statement, domain, and quantifier audit

Audit time: `2026-08-13T08:40:36Z`  
Auditor role: independent statement/domain/quantifier pass  
Mode: read-only on the canonical project; this memo is scratch-only  
Protocol: `collatz-proof-auditor` (`audit-checklist.md` and `verdicts.md` applied)

## Frozen inputs and scope

| Artifact | SHA-256 | Scope used |
|---|---|---|
| `[LOCAL_USER_HOME]/Downloads/2603.11066v6.pdf` | `d53cdec3aa8d744b51d5893ce21be0096fb4619218fb27a8ba8dba7bdaa4c215` | Chang v6, 233 pages |
| `/private/tmp/collatz-literature-refresh.tC8558/chang-v6.txt` | `743bf3b48a3f5f551f0146f8497f6ef7636017859742f8ec190e7d27abe2f9c9` | line-addressable extraction of the PDF |
| `[LOCAL_USER_HOME]/.codex/attachments/ca801ada-71a0-4042-8f76-de4ad8560dfd/pasted-text.txt` | `f7fc549961da8b48df1109cf4dec6a870f226ef1884bc154160078daf9520bd6` | user-supplied literature report, kept separate from paper claims |

Live bibliographic checks were limited to the official [arXiv v6 record](https://arxiv.org/abs/2603.11066v6), [Collatz Challenge index](https://ccchallenge.org/), and [its method page](https://ccchallenge.org/method). The paper is an arXiv preprint; this audit found no proof-assistant artifact in the supplied PDF and did not treat the phrase “formal results” as “machine-checked theorems.” No paper code or large computation was replayed in this role.

## Executive verdict

**Verdict: `incomplete`.** The paper explicitly and correctly says that it does not prove Collatz, and several finite-cylinder statements and its Mersenne bypass survive this pass. However, multiple advertised intermediate theorems have decisive statement/quantifier failures. In particular:

1. The Haar Borel–Cantelli Theorem C.52 is **refuted by the paper's own ergodicity premise**: a positive-measure cylinder is visited infinitely often almost surely, so a typical orbit visits every fixed `B_k`, the opposite of the stated conclusion.
2. Theorem 9.143 reasons about one deterministic orbit using `Pr`, expectations, and a law of large numbers without an orbit-level probability space. Its hypothesis does not imply the fixed orbit's convergence. Theorem 9.144 and the claimed unconditional density-1 convergence inherit this broken edge.
3. The Sturmian Route B does not cover arbitrary counterexample orbits. Exiting the alphabet `v in {1,2}` through a valuation `v >= 3` is not convergence. Therefore `CIC => Collatz` does not follow.
4. The advertised main-reduction condition and Conjecture 12.2 are algebraically non-equivalent: `R_r < 1` is not equivalent to `c'=-log2(R_r)<c0`.
5. The claimed `(3/4)^D` word count is false as stated: at `D=2` there are four binary valuation words, not six. It conflates valuation words, lift residues, cylinders of unequal modulus, and measure.
6. “Paradigm Exhaustion” is not a mathematical theorem with a defined universe or falsifiable quantifiers. Its assertion that all 29 entries “each produce density-1 convergence” is contradicted by many entries' own descriptions.

These defects invalidate the paper's strongest density-1, Route B, Haar, and exhaustion claims as written. They do **not** refute its explicit modest claim that Collatz remains open.

## Findings ordered by severity

| Severity | Location | Claim | Failure or evidence | Counterexample/test | Impact | Repair |
|---|---|---|---|---|---|---|
| P0 | p.183, Thm. C.52; extract 10958–10976 | `mu{n: K(n) is infinite}=0` | For each fixed `k`, `mu(B_k)>0`; under the asserted measure-preserving ergodic map, Birkhoff gives positive visit frequency to `B_k` a.e. Hence a.e. point visits every `B_k` (countable intersection), so `K(n)` is infinite a.e. The proof incorrectly replaces `A_k=union_j T^{-j}B_k` by `B_k`; in fact `mu(A_k)=1`. | Exact counterargument under the theorem's own assumptions; conclusion is reversed. | Refutes C.52 and all “non-restartability Haar half” claims depending on it. | `architecture-invalid` for this theorem; redefine events with a bounded time window and prove a summable bound, or withdraw it. |
| P0 | p.93, Thm. 9.143; extract 5785–5818 | Summable exceptional probabilities along one fixed orbit imply that orbit reaches 1 | A fixed deterministic orbit is not supplied a probability space. `Pr(E_R(i))`, `E[L]`, `E[Delta]`, and LLN are ensemble objects. Negative expected drift does not force the selected orbit's realized drift. | A deterministic sequence can select exceptional/high-growth outcomes even when an ensemble has summable or negative-mean behavior; no sample-path coupling is stated. | Theorem 9.143 is unsupported; 9.144 and Appendix C's claimed density-1 convergence use it. | `new-bridge-required`: replace expectations with deterministic inequalities, or define a probability space and prove the actual seed is in an a.s. set with the required density transfer. |
| P0 | p.107, Thm. 10.15; extract 6660–6668 | `CIC => C_infty cap N={1} => Collatz` | `C_infty` covers only orbits whose every valuation is in `{1,2}`. A hypothetical divergent orbit or nontrivial cycle may contain `v>=3`; leaving the restricted grammar is not reaching 1. The finite Barina bound does not cover such an orbit universally. | Logical countermodel: a hypothetical nonconvergent orbit with one or more `v>=3` satisfies CIC but remains nonconvergent. | Route B is not a reduction of full Collatz. | `architecture-invalid`: prove coverage of every nonconvergent orbit by the restricted grammar, which is false as stated, or scope Route B to exclusion of all-`{1,2}` orbits. |
| P0 | p.140, Thm. 12.1 / Conj. 12.2 / Rem. 12.3; extract 8437–8481 | Conjecture 12.2 is the precise/equivalent condition needed by the main reduction | Thm. 12.1 asks for `R_r<1`. Conj. 12.2 states `c'=-log2 R_r<c0` (`c0≈2.989`). These are not equivalent. | `R_r=2` gives `c'=-1<c0` but violates `R_r<1`; `R_r=1/16` gives `R_r<1` but `c'=4>c0`. | The named “sole open input” does not imply the theorem's stated hypothesis. | `local-fix` only if the intended inequality and information semantics can be rederived consistently; all downstream constants must then be rechecked. |
| P0 | p.106–107, Thm. 10.9; extract 6603–6615 | Any nontrivial natural point of `C_infty` yields a divergent orbit | The proof rules out eventual periodicity only by citing absence of cycles below a finite bound. A point of `C_infty cap N` can lie above that bound; a hypothetical nontrivial cycle is an unexcluded third case. | The conjecturally possible nontrivial cycle defeats the dichotomy “trivial or divergent.” | The dichotomy and Route B dependency chain are incomplete even before the grammar-coverage failure. | `new-bridge-required`: universal cycle exclusion, or include “nontrivial periodic orbit” as a third branch. |
| P1 | p.106, Cor. 10.5; extract 6527–6576 | Number of compatible valuation words is `2*3^(D-1)`; equivalently survival `(3/4)^D` | A word lies in `{1,2}^D`, so at most `2^D` words exist. At `D=2`, all and only `(1,1),(1,2),(2,1),(2,2)` occur: four, while the formula gives six. `C_D(w)` is an infinite residue class, so `|C_D|` is not a finite word count either. The proof counts three safe lift residues as three distinct word children although two give the same next symbol `v=1`. | Exact enumeration over odd `n<256` gives four words; witnesses include `7,11,9,1`. | Invalidates the stated count and any dimension/grammar argument using that combinatorial object without correction. The Haar measure identity may be separately recoverable as `sum_w 2^{-sum w}=(3/4)^D`. | `scope-reduction`: distinguish (a) `2^D` words, (b) unequal-modulus valuation cylinders, (c) common-depth lift residues, and (d) Haar mass. |
| P1 | p.166–167, Thm. C.24; extract 9945–9972 | A Haar-a.e. stopping-time bound on `B_k`, then on `B_k cap N` | `N` is Haar-null, which the paper admits at 9994–9997. “For mu-a.e. n in B_k cap N” is vacuous. For general `2`-adic `n`, real `log2 n`, order-based halting, and a real size cocycle are not defined as used. Birkhoff a.e. on `Z_2` cannot be restricted to obtain a claim on positive integers. | Null-slice test: every property is true `mu`-a.e. on `B_k cap N` because it has measure zero. | No positive-integer stopping bound follows. | `new-bridge-required`: formulate a valid 2-adic observable and separately prove a counting-density/effective transfer to `N`. |
| P1 | pp.159–167 and p.182; extract 9489–9518, 10018–10037, 10862–10918 | Cylinder-averaged spectral results give unconditional density-1 convergence/halting | The only displayed bridge is Theorem 9.144, which depends on invalid 9.143. Finite-state/lift-averaged expectations do not determine a fixed orbit, and “outside density `n^-15` every integer halts” also mixes a scale-dependent proportion with a set-density statement. | Mandatory ensemble-to-fixed-orbit test fails; the paper itself says fixed orbits may deviate (10018–10028). | Advertised abstract result (v) is unsupported by the presented implication chain. | `new-bridge-required`; retain only the exact finite/cylinder-averaged operator statement until an integer-lifting theorem is proved. |
| P1 | pp.141–143, Thms. 13.1–13.2; extract 8510–8574, 8643–8652 | Every known framework is exhausted; no simpler reduction exists | “Known framework,” “irreducible,” and “simpler” are undefined and time-dependent. A finite list cannot quantify over every framework. The sentence “each produce density-1 convergence” contradicts entries explicitly labeled inapplicable, tautological, empirical, or only finitely tested. Thm. 13.2 is a naming tautology if the “gap” is defined as the missing no-divergence implication. | Internal contradiction: entries 2–4, 6–8, 15–16, 21–24, 27–29 are not density-1 convergence theorems by their own descriptions. | The exhaustion claim is `not-a-formal-claim`, not a theorem or no-go certificate. | `scope-reduction`: “the authors explored these 29 named approaches and report the following obstacles.” |
| P1 | p.107, Thm. 10.12; extract 6634–6651 | Every fixed safe orbit returns to class 3 infinitely often, “each with survival probability 1/2” | Part (1) is stated for all `L` but its proof says verified only for `L=1,...,7`; the `n0<2^K` bound is not automatically reusable after iterates grow. “Probability 1/2” applies to lifts, not a fixed deterministic visit. | Mersenne starts `2^N-1` remain in class 7 for `N-O(1)` steps, so no fixed recurrence gap exists. | The deterministic recurrence/probabilistic survival hybrid is unsupported. | `new-bridge-required` and separate ensemble from orbit statements. |
| P2 | pp.96–97, Thm. 9.154; extract 5962–6027 | Exact exponential natural-density bound for noncrossers | The proof discards a countable union of finite exception sets one valuation block at a time. A truncation/tail argument may repair this, but it is not written; the stronger uniform `n*/M<1` is only computationally tested. | Countable union of zero-density sets need not have density zero. | Proof as written is incomplete, though the scoped almost-all first-descent statement may survive with a uniform tail argument and is related to classical work. | `local-fix`: work with upper densities, truncate total valuation, bound tail mass, then pass limits in the correct order. |
| P2 | abstract and p.143; extract 42–51, 8610–8622 | Natural-density-zero divergent starts and Hausdorff dimension about 0.68 are rigorous | The body alternates between a heuristic dimension whose rigorous computation is “not pursued” (6591–6601) and a later transfer-matrix calculation (7090–7108) built on the misidentified safe grammar. `C_div` is not kept distinct from the all-`{1,2}` survivor set. | Domain/definition trace does not establish that every divergent integer belongs to the analyzed 2-adic set. | These claims cannot be imported into the project as established theorems from this audit. | `new-bridge-required`: freeze the exact set, prove coverage, then prove its measure/dimension independently. |
| P2 | throughout; e.g. abstract 33–51, lines 315–317, 8655–8660 | 630 “formal results”; all mathematical claims verified; external peer review | No Lean/Isabelle/Rocq/Agda or other proof-assistant artifact is identified in the supplied paper. Many items are explicitly computational observations or sketches. “External peer review” is self-reported and is not journal peer review. | Text search finds no proof-assistant artifact; arXiv record has no journal reference. | Terminology/provenance blocks treating the corpus as machine-checked or peer-reviewed. | `scope-reduction`: use “numbered claims/results,” label proof/sketch/computation/conjecture per item, and attach review provenance. |

## Normalized theorem and map convention

The paper correctly separates these maps at the definition level:

- Raw Collatz map `C:N->N`: `C(n)=n/2` for even `n`, `C(n)=3n+1` for odd `n` (p.11; extract 642–647).
- Odd-only Syracuse map on positive odd integers: `T(n)=(3n+1)/2^{v2(3n+1)}` (p.11; extract 648–650).
- Several “transfer operators” are stochastic operators formed by averaging lifts or cylinder masses. They are not the deterministic Syracuse orbit map.
- The 2-adic extension lives on `Z_2` or its odd units and uses Haar measure. Positive integers form a Haar-null subset, so an a.e. theorem there does not cover any specified positive integer.

The universal target is:

`forall n in N_{>0}, exists t>=0: C^t(n)=1`.

The paper establishes neither that statement nor either required universal failure-mode exclusion:

- no nontrivial positive cycle; and
- no unbounded aperiodic positive orbit.

## Claim and dependency ledger

| ID | Exact normalized claim | Domain / quantifiers | Evidence type | Audit status |
|---|---|---|---|---|
| Q0 | Every positive integer reaches 1 | `forall n in N+` | conjecture | Open; paper says so. |
| Q1 | Every finite valuation block has one dyadic cylinder and product density | fixed finite word, varying odd starts | algebraic finite-cylinder theorem | Strong local survivor, with minor notation/limit care. It means finite-dimensional iid, not a probability law along a selected orbit. |
| Q2 | Noncrossers after `k` cycles have exponentially small natural density | fixed `k`, ensemble of starts | Q1 + Cramer + affine blocks | `incomplete` as written due countable-union limit; potentially repairable. |
| Q3 | Summable exceptions force one fixed orbit to converge | one fixed integer/orbit | ensemble probabilities + LLN | Invalid model-to-orbit edge (P0). |
| Q4 | Averaged summability gives density-1 convergence | ensemble of starts | Borel–Cantelli + Q3 | Blocked by Q3 and an underspecified density probability space. |
| Q5 | Cylinder-averaged finite Markov kernel contracts | averaged lifts at fixed modulus | rational matrix/computation | At most a finite/cylinder-averaged claim in this pass; code not replayed. |
| Q6 | Q5 implies unconditional density-1 integer convergence | natural-density starts | Q5 -> Q4 | Unsupported lifting edge. |
| Q7 | For a fixed finite `{1,2}` word, high-bit lifts equidistribute mod 8 | one word, lift parameter modulo 4 | affine arithmetic | `valid-local-result` assuming the displayed affine formula; directly rederivable. |
| Q8 | There are `2*3^(D-1)` compatible words | all `{1,2}` words at depth D | counting | `refuted` at D=2. Haar mass `(3/4)^D` is a different statement. |
| Q9 | CIC excludes every nonconvergent orbit | universal positive integers | restricted grammar | Coverage failure: a nonconvergent orbit can use `v>=3`. |
| Q10 | `R_r<1` / `c'<c0` supplies the main reduction | each orbit and depth | return-frequency model | Stated inequalities are non-equivalent. |
| Q11 | Haar-a.e. BF stopping and finite `K(n)` | `Z_2`, Haar | ergodic theorem / Borel–Cantelli | C.24 vacuous on `N`; C.52 refuted and reversed. |
| Q12 | All 29 paradigms are exhausted | undefined universe of frameworks | survey/meta-claim | `not-a-formal-claim`; no completeness theorem. |
| Q13 | `D>2^F` and discrete-log corollaries for all cycle lengths | all `L>=3`, hypothetical cycles | finite computation + imported Laurent bound | Not adjudicated in this role; requires certificate/source verification. It cannot establish absence of all cycles or divergence by itself. |

## Audit of all 29 “paradigm exhaustion” entries

All locations below are Theorem 13.1, pp.141–142, extract 8515–8569. “Honest scope” records the strongest kind of statement the entry itself alleges, not an independent verification of its arithmetic.

| # | Paradigm | Honest scope in the paper | Quantifier verdict |
|---:|---|---|---|
| 1 | Transfer-operator spectral analysis | lift/cylinder distribution and finite-modulus mixing | Ensemble, not a selected orbit; no universal lift. |
| 2 | Affine Fractional Identity | exact identity holding on every finite orbit prefix | Tautology, not density-1 convergence and not an exclusion. |
| 3 | 2-adic Mahler series | automatic identity/convergence in `Z_2` | Wrong domain for real termination; not density-1 convergence. |
| 4 | Measure rigidity | declared inapplicable | No result, so it cannot be one of 29 density-1 convergence theorems. |
| 5 | Carry propagation / bit mixing | near-independence/averaging | Distributional and partly empirical; fixed orbit uncontrolled. |
| 6 | Automata complexity | consequence assigned to nonconvergence | A reformulation/complexity observation, not an exclusion or density theorem. |
| 7 | S-unit/Subspace theorem | hypotheses fail because support is not finite | Inapplicability, not a theorem about Collatz starts. |
| 8 | Baker/irrationality measure | bounds cycle parameters | Per-cycle conditional constraint; neither density nor divergence exclusion. |
| 9 | Renewal theory | random/ensemble gap law | Finite-dimensional distribution, not orbitwise renewal. |
| 10 | Martingale | almost-sure random-model behavior | Almost sure is not every integer; probability space/lifting required. |
| 11 | Modular sieve | exponentially small finite-prefix survivors | Mersenne `2^L-1` makes every finite depth nonempty; cannot yield finite extinction. |
| 12 | Boolean Fourier | ensemble decay | No deterministic bit-string bound. |
| 13 | Tao amplification | logarithmic-density almost-all values below `f(n)` | Not natural-density convergence to 1 and not universal. |
| 14 | Borel–Cantelli | measure-zero exception claim | Measure zero is not empty; C.52 later misapplies it to time-unions. |
| 15 | Compactness in `Z_2` | coherent nested 2-adic survivors | A 2-adic limit need not be a positive integer; finite-level nonemptiness varies with depth. |
| 16 | 2-adic potential | reports no useful potential | Negative search observation, not a complete no-go theorem. |
| 17 | Orbit coalescence | empirical median | Finite empirical distribution; divergent orbit is not covered. |
| 18 | Digit sum/Hamming weight | negative expectation | Expected descent is not pointwise descent. |
| 19 | Ising/spin-chain entropy | analogy/distributional entropy | `not-a-formal-claim` as a Collatz implication. |
| 20 | Expander sieve rigidity | candidate gap fails on nested sets | Failed route, not density-1 convergence. |
| 21 | Fractional-part cancellation | AFI restated; variable is determined | Tautology/no discriminating constraint. |
| 22 | p-adic interpolation/Strassman | claimed nonanalyticity/circularity blocks route | Inapplicability to selected functions; not exhaustion of all p-adic methods. |
| 23 | Iwasawa/cyclotomic tower | distinguishes classes | Classification without exclusion; no universal bridge. |
| 24 | Height descent | no uniform one-step potential | Mersenne prefixes rule out bounded microstep descent, not all well-founded/ranking methods. |
| 25 | Coalescence/orbit merging | empirical merging; counterexample orbit isolated by definition | Does not exclude an isolated exceptional orbit. |
| 26 | Cascade/BF staircase | exact/empirical structure on a special family | Does not cover arbitrary integer orbit; pointwise carry control open. |
| 27 | CRT hierarchy/exponential sum | finite/computational saturation claims | No all-length, all-word theorem supplied here. |
| 28 | Lattice reduction/LLL | short vectors found do not solve equations | Computational failure of chosen encodings, not a no-go theorem for lattices. |
| 29 | Discrete logarithm obstruction | finite tested blockage; all-`L` closure open | `verified-finite-computation` only after independent replay; explicitly not universal. |

The defensible replacement for Theorem 13.1 is: **the authors report having explored these 29 named formulations, with the per-entry limitations above.** No mathematical claim of exhaustive coverage or impossibility follows.

## Mandatory Mersenne stress test

For the odd-only Syracuse map and `n_N=2^N-1`, for `0<=j<N`:

`T^j(n_N)=3^j*2^(N-j)-1`, and `v2(3*T^j(n_N)+1)=1` for `j<N-1`.

Thus the first `N-1` odd-only steps are strictly increasing. I independently checked the identity and all-one valuation prefixes for `2<=N<=12`; the displayed induction proves all `N`. The paper's Proposition 13.4 (p.142; extract 8583–8590) correctly uses this family to refute finite extinction. Consequences:

- no bounded finite-state correction can force uniform decrease on every microstep;
- no fixed maximum block length covers all positive integers;
- finite residue refinement only postpones the obstruction;
- at each depth the witness is a different finite integer, so finite-level nonemptiness does **not** produce one fixed positive integer in the infinite intersection; a projective-limit point may instead live only in `Z_2`.

This is one of the paper's strongest surviving negative/local results.

## Model-to-integers and quantifier assessment

1. **Lift averaging versus a fixed orbit.** A stochastic transition kernel made by uniformly averaging all lifts describes a distribution of starts. A deterministic orbit selects one lift through its carries. Spectral contraction of the former is not a pointwise theorem about the latter.
2. **Finite cylinders versus an infinite natural seed.** Every finite word being realized and survivor mass tending to zero are compatible with a nonempty nested 2-adic limit. To obtain a positive integer, the nested residues must stabilize in ordinary bit-length; no such theorem is supplied.
3. **`Z_2` versus `N`.** `N` is Haar-null. Haar-a.e. properties can fail on every positive integer. Conversely, ergodicity makes positive-measure targets recurrent a.e.; it does not make an orbit visit only finitely many such targets.
4. **Density/measure versus universal.** Natural density zero, logarithmic density zero, and Haar measure zero do not imply empty. Expected negative drift does not imply realized descent for each seed.
5. **Cycle exclusion versus Collatz.** Even a complete nontrivial-cycle exclusion would leave unbounded aperiodic orbits. A finite cycle bound cannot eliminate all periodic branches in a purported dichotomy.

## Paper claims versus user-report claims

The report is a discovery memo, not mathematical evidence. Its high-level treatment of Chang is mostly appropriately cautious:

- Lines 12–35 accurately attribute the `~1014`, `630`, and `29` counts to Chang and note that the paper says it does not prove Collatz. The official arXiv record repeats those author claims.
- Lines 64–69 correctly warn that arXiv is not journal peer review, “formal results” need not be Lean/Isabelle formalization, and independent mathematical audit is required.
- Lines 54–58 summarize the distributional-to-pointwise theme fairly, but should not be read as validating Chang's claimed theorems; this audit finds several of those bridges invalid.
- Lines 77–90 describe the Collatz Challenge workflow at a high level. Counts are live/time-sensitive and should always carry retrieval time; the method page, not the report, is authoritative.
- Lines 103–140 make repository and finite-verification claims that require the separate code/certificate audit. They are not established by this statement audit.
- Lines 157–164 and 178–205 compare projects and assert search uniqueness/relative maturity. Those are bounded search judgments, not mathematical theorems; the report itself appropriately says absence from public search is not proof (line 6).
- Lines 205–212 recommend a crosswalk. That is a governance recommendation, not evidence that the two bottlenecks are equivalent.

The report should therefore be admitted as a **source-discovery and crosswalk prompt**, with each mathematical or reproducibility claim re-sourced to a pinned paper/repository and independently audited.

## Strongest surviving result

Under the odd-only Syracuse map on positive odd integers, for every fixed finite valuation word the corresponding starting values form an exact dyadic cylinder with the expected finite-dimensional product density; and the Mersenne family `2^N-1` realizes arbitrarily long all-`v=1`, strictly increasing prefixes. These are algebraic finite-prefix results. They establish useful ensemble laws and a no-go result for fixed-depth extinction/uniform bounded-block descent. They do **not** establish convergence of any unspecified fixed orbit, density-1 convergence to 1, emptiness of a Haar-null survivor set, or the exhaustion of proof paradigms.

## Dissent and confidence limits

- This pass intentionally did not replay the claimed rational matrices, the `D>2^F` finite computation, Laurent-bound arithmetic, the triple filter, or source code. Those must be handled by the independent certificate/code roles.
- Some scoped local algebraic results may survive even though a downstream theorem fails. This memo does not classify the entire 630-item corpus as false.
- The strongest findings (C.52 reversal, the `D=2` word-count contradiction, the main-reduction inequality mismatch, and the restricted-grammar coverage failure) are high-confidence statement-level defects requiring no large computation.
- Theorem 9.154's issue may be repairable by a careful truncation argument; it is not classified as refuted.

## Minimal next action

Do not import Chang's “density-1 convergence,” Route B reduction, Haar non-restartability, or Paradigm Exhaustion as proved knowledge. Preserve the finite block law and Mersenne bypass as scoped candidates. Require the consolidator to place P0 cuts at Theorems 9.143/9.144, 10.15, 12.1–12.3, and C.52, and to have any machine-dependent local result replayed independently before admission.
