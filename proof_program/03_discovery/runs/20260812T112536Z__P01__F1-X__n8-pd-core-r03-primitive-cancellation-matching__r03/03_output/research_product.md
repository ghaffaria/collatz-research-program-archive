# Scope

Target lock: for every arbitrary finite unbounded `p>=2`, retain `a_p=min{a:2^a>3^p}`, `rho_p=2^a_p/3^p`, `E_p(m)=product_(0<=r<p)(1+1/(3(m+2r)))`, and the prompt-congruent `S_p`. If `S_p` is empty, only that period is excluded. For `m in S_p`, retain the complete deterministic odd-only word `m_0=m`, `b_j=v_2(3m_j+1)`, `m_(j+1)=(3m_j+1)/2^b_j`, `A_j=sum_(i<j)b_i`, `B_(j+1)=3B_j+2^A_j`, `d=2^A-3^p`, and `D=B-dm=2^A(m_p-m)`. The target candidate separately requires `d>0`, `d|B`, `B>d`, primitive valuation word, `b_0=1`, `m_j>m` for every `1<=j<p`, and `m_p=m`. Its negation is existence of one arbitrary-period card satisfying all these predicates.

Morphology: universal unbounded finite-word rejection; ordered local dynamics must bridge to a global exact return and divisibility condition. Matching may grow with `p`, but finite computation has no universal force. Initial DAG is `(exact matching AND independent primitive surplus) -> uniform rejection -> canonical-core emptiness -> periodic branch`, with the aperiodic branch separately open.

Status: `P1_DISCOVERY_NO_SURVIVOR_PRIMITIVE_CANCELLATION_MATCHING_R03`. `proof_candidate=none`; `root_release_gate=FAIL`.

# Representations

Signed atoms are
`chi_j=3^(p-1-j)2^A_j[1-m(2^b_j-3)]`.
With `Delta_j=B_j-(2^A_j-3^j)m`, author-side algebra gives
`chi_j=3^(p-1-j)(Delta_(j+1)-3Delta_j)` and
`sum_(j<k)chi_j=3^(p-k)Delta_k`; the total is `D`.

| ID | Matching contract | First failed predicate | Decision |
|---|---|---|---|
| PCM-R03-A | Lexicographic fractional global transport; full ordered-word decoder retained | independent unmatched surplus; residual is exactly `D` | author-side REF |
| PCM-R03-B | Causal LIFO fractional stack using the ordered prefix inventory | independent unmatched surplus; exact return empties stack and prefix inventory is source `Delta` | author-side REF |
| PCM-R03-C | Immediate preceding `b=1` run pays the next drop | exact cancellation; consecutive drops and old-capacity loss | author-side REF |
| PCM-R03-D | Indivisible whole-atom subset-sum assignment | exact cancellation/coverage | author-side REF |
| PCM-R03-E | Rotation-orbit averaged flow with least-rotation tie-break | distinguished decoder and surplus invariance | author-side REF |

Duplicate-family test: allowing fractional splits in D collapses it to A/B; retaining all old queue capacity in C collapses it to B; retaining a rotation tag in E collapses it to A. None counts as a new survivor.

# Falsifiers

All ten inherited primary slots and four r02 charge slots were preserved. Exact inherited identities remain: `E_70(3)<2<=E_71(3)`; `(71,3)` has deterministic tail `3->5->1`; bounded scans are non-universal; empty `S_p` creates no matcher; terminal `(2)`, all-ones, rotations `(1,1,3)`, and proper power `(2,2)` require separate typing; `2^N-1` creates arbitrarily long one-runs; 7 and 23 share `1,1` then demand drops 2 and 5; modular projection loses order; downstream nodes stay open.

New exact obstruction: `(p,m)=(34,47)` is primitive, nonterminal, lies in `S_34`, has `d=19351615319297399>0`, `B=44834791551842521>d`, `b_0=1`, and all 33 strict pre-endpoint states above 47, but endpoint 23. Its atom masses satisfy
`P=1382104959665180976`, `N=2246796088120316208`, and `P-N=D=-864691128455135232`. The first 33 weighted prefixes are positive; the final atom sends the total negative. Immediate-run matching has seven negative local slacks. Therefore every prompt-wide pre-return claim that positives cover negatives or leave surplus fails unless it uses an allowed additional predicate.

Exact formal-word obstruction: primitive rational return word `(1,2,2)` has `d=5`, `B=23`, `m=23/5`, atoms `252/5,-108/5,-144/5`, prefixes `252/5,144/5,0`. It defeats indivisible matching but is only an anti-generalization outside integer target scope.

Rotation obstruction: words `(1,1,3)`, `(1,3,1)`, `(3,1,1)` have the same `d=5` but `B=19,31,49`; their signed atoms change sign and magnitude. An unmatched labeled atom can disappear under rotation. A preserved rotation tag restores the original problem rather than a quotient advantage.

# Survivors

`survivor_count=0`.

The global and prefix matchers construct exact flows only where total-zero/prefix premises already guarantee them. Mass preservation always gives
`unmatched_positive - unmatched_negative = D`.
On exact return, `D=0`; if all negative mass is covered, positive surplus is zero. Thus any positive surplus must be separately derived. None of the five definitions does so without endpoint circularity, exact-return denial, strict-prefix relabeling, decoder loss, or failed matching.

ZERO_SURVIVOR_BRANCH: valid; return an ordinary `NO_GO_MATHEMATICAL` to `collatzproof`, preserve every killed branch, and classify sibling `HYP-UFR-R04-PRIMITIVE-LATTICE-EXCURSION`.

# Bridge Status

Candidate translation contracts:

1. Source ordered odd-only word -> signed rational atom list. Coverage is total on explicit terminal/d<=0/nonterminal branches; full word is retained, so decoder is exact and no target predicate is hidden.
2. Atom list -> flow matrix/stack/queue/assignment/orbit. Mass and lost order are representation-specific. A bridge is admitted only with exact mass preservation, complete distinguished-start decoding, and arbitrary finite unbounded `p`.
3. `LEM-C-UFR-R03-01`: prefix identity above; candidate-complete author-side algebra.
4. `LEM-C-UFR-R03-02`: finite zero-sum rational lists admit lexicographic fractional transport; candidate-complete author-side construction, theorem-neutral.
5. `LEM-C-UFR-R03-03`: nonnegative ordered prefixes and zero total admit causal LIFO fractional matching; candidate-complete author-side construction, theorem-neutral.
6. `BR-UFR-R03-03`: exact negative coverage AND independently derived positive unmatched surplus would contradict exact return. This bridge remains candidate-only because its second premise is open.

Candidate object for sibling r04: the integer lattice excursion
`S_k=sum_(j<k)chi_j=3^(p-k)Delta_k`, with `S_0=S_p=0` and `S_k>0` for strict prefixes. `HYP-UFR-R04-PRIMITIVE-LATTICE-EXCURSION` asks whether integrality plus primitive valuation typing forces a nontrivial cyclic decomposition or terminal exception. The rational word `(1,2,2)` is the cheapest falsifier of any version where integrality does no work. Separate obligations are (i) correctness/total typing of a lattice factorization and (ii) a non-circular implication to proper-power or terminal status.

# Limitations and Nonclaims

Computation/certificate plan: exact Python integer/Fraction calculations were discovery-only and non-TCB. They close no universal node and are not a certificate. No finite machine question plus separate reduction theorem exists, so compiler/verifier routing is unauthorized.

TCB ledger: prompt-locked definitions; exact imported identities and statuses at their frozen scopes; ordinary integer/rational algebra. Non-TCB: bounded searches, scripts, package validator, hashes, author classifications, and Kanban/controller execution.

Frozen decisive cut: `OBL-UFR-R03-02-PRIMITIVE-UNMATCHED-SURPLUS`. `OBL-UFR-R03-01` is only tautologically available for two fractional matchers at exact-return scope and remains open for an advantageous primitive representation. Uniform rejection and all downstream nodes are open.

NO_MATHEMATICAL_CORRECTNESS_CLAIM. Nothing here establishes or refutes uniform rejection, canonical-core emptiness, N8, F1-X, F1, F0, R, or the Collatz conjecture. Zero survivors concerns only five explicit definitions. `(34,47)` is not a full core, and rational formal words are not integer target witnesses. The next independent role is `collatzproof` acting only as governed classifier/router, not as an auditor of these novel claims.
