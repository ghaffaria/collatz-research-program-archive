# P7 independent symbolic audit report — PIIS r01

## Findings ordered by severity

| Severity | Location | Claim | Failure or evidence | Counterexample/test | Impact | Repair |
|---|---|---|---|---|---|---|
| P1 | `research_product.md:44-63`; C1 `BL-PIIS-R01-01` | One congruence class modulo `2^(A_j+1)` is precisely the set of terminalized starts with the length-`j` exact valuation prefix. | The congruence correctly enforces the algebraically totalized valuation word, including the odd quotient bit, but it does not exclude a start that reached terminal state `1` before `j`. | Word `(4,2)` has `A_2=6`, `B_2=19`, `M_2=128`, `r_2=5`. It is terminal-valid for `n=133`: `133 -> 25 -> 19`, valuations `(4,2)`. Yet `n=5` is in the same class and reaches `1` after the first valuation, so it has no length-2 prefix under the frozen terminal convention. | The affine identity survives, but the claimed set equality and pure congruence-cylinder terminal semantics do not. | Scope-correct the set to the congruence class with every earlier terminal shadow `m_k=1` (`0<=k<j`) removed, or explicitly switch to a totalized map and do not call it the terminalized itinerary. New author revision required. |
| P1 | `research_product.md:61-64`; C2 `BL-PIIS-R01-02` | Eventual stabilization of least residues is equivalent to being the infinite exact-itinerary image of a positive odd integer. | Stabilization identifies a diagonal positive integer in `Z_2`, but does not prove that its terminalized itinerary is infinite. The reverse implication silently totalizes through `1`. | The compatible chain `(4,2,2,...)` has `r_j=5` for every `j`, while the fixed positive odd integer `5` reaches terminal `1` at its first odd-only step. Every finite word is realizable by a larger lift, so the nesting premise is met. The required all-ones regression also gives `r_j=2^(j+1)-1` and limit `-1`, correctly failing stabilization. | The pure `Z_2` positive-integer criterion and the forward direction for a genuinely infinite nonterminal start survive; the stated terminalized biconditional does not. | Add the independent condition `m_k!=1` for every finite stage (or use corrected terminal-valid cylinder sets), or weaken the conclusion to the totalized algebraic itinerary. New bridge/author revision required. |
| P2 | DAG edge at `research_product.md:177-197` | `N5 AND N6 => N7` with N7 phrased for a fixed positive integer. | The implication is valid, but N6/C3 alone already gives fixed-start bounded-excess exclusion. N5 is needed only when translating an abstract cylinder chain into a fixed integer. Also the encoding begins at a positive odd integer; unqualified “positive integer” is broader than the audited domain. | Dependency deletion test: remove N5 while retaining C3; any fixed positive odd infinite nonterminal itinerary with bounded `E_j` still contradicts C3. | No target closure is lost, but the dependency ledger and domain are inflated. | Record minimal edge `N6 => N7` on positive odd starts. Use corrected N5 only for abstract-chain-to-fixed-start translation. |

No actionable defect was found in C3 or C4 within the performed symbolic checks.

## 1. Normalized theorem and map convention

The root target F1-X remains: for every `n>1` with `n mod 16` in
`{7,11,15}`, some raw Collatz iterate is below `n`. This audit does not test
that universal target. It tests four odd-only candidate statements under the
terminal convention `m_k=1 => stop`.

For a length-`j` preterminal valuation word, write
`D_k=3^k n+B_k=2^A_k m_k`. C1 concerns the affine identity and the set of
starts represented by the final odd-quotient congruence. C2 concerns the
inverse-limit image of compatible nested congruences. C3 concerns every one
fixed positive odd start. C4 is a finite-prefix arithmetic equivalence.

## 2. Claim and dependency ledger

### C1 — `BL-PIIS-R01-01`: `AUDIT_SCOPE_CORRECTION`

The affine identity is valid by induction:

```text
2^A_(i+1)m_(i+1)
= 3(2^A_i m_i)+2^A_i
= 3^(i+1)n + (3B_i+2^A_i).
```

For a genuine length-`j` prefix, oddness of `m_j` gives exactly
`D_j == 2^A_j (mod 2^(A_j+1))`; the inverse of odd `3^j` therefore gives one
residue `r_j`. Modulus `2^A_j` alone is insufficient.

Conversely, the final congruence implies the whole algebraically totalized
word, not merely the last total valuation. For `k<j`,

```text
D_j = 3^(j-k) D_k + sum_(i=k)^(j-1) 3^(j-1-i) 2^A_i.
```

Modulo `2^(A_k+1)`, only the `i=k` summand can remain and `D_j` is zero;
odd invertibility yields `D_k == 2^A_k (mod 2^(A_k+1))`. Thus every
intermediate quotient is odd and each specified valuation is exact. This
round trip is sound for the totalized algebraic recurrence. It is not the
claimed terminalized set equality because the congruence cannot, by itself,
remove an earlier visit to `1`. The `(4,2)` / `n=5,133` counterexample is
exact and decisive.

Strongest survivor: the identity is valid for every genuine prefix, and the
congruence class is exact after intersecting it with
`m_k != 1` for all `0<=k<j`. Endpoint `m_j=1` is allowed; no later valuation
is inferred.

### C2 — `BL-PIIS-R01-02`: `AUDIT_SCOPE_CORRECTION`

Because `a_i>=1`, `A_j>=j`, so `M_j=2^(A_j+1)` tends to infinity. Under the
stated compatibility premise, the nested residues define one `x in Z_2`.
Purely 2-adically,

```text
x is a fixed positive integer n
iff the least nonnegative residues eventually equal n.
```

The forward direction follows once `M_j>n`; the reverse follows from equality
in every cofinal modulus. A genuinely infinite nonterminal exact itinerary of
fixed `n` therefore has stabilizing residues. The converse to a terminalized
infinite itinerary fails: `(4,2,2,...)` stabilizes at `5` but `5` terminates.

Strongest survivor: stabilization characterizes diagonal positive-integer
membership and the totalized algebraic itinerary. To characterize an infinite
terminalized itinerary it must be conjoined with nonterminality at every
finite stage. The all-ones chain is correctly excluded: its least residues
are `2^(j+1)-1`, do not stabilize, and converge to `-1 in Z_2`.

### C3 — `LEM-PIIS-R01-03`: `AUDIT_PASS`

On any infinite nonterminal fixed-start trajectory,
`E_(j+1)-E_j=a_j-1>=0`. If integer `E_j` were bounded, it would eventually be
constant, so `a_j=1` on a tail beginning at `t`. Exact iteration gives

```text
m_(t+L)+1 = 3^L(m_t+1)/2^L.
```

Integrality for every `L` implies `2^L | 3^L(m_t+1)` and hence
`2^L | m_t+1` for every `L`, since `3` is odd. This is impossible for the
fixed positive integer `m_t+1`. Thus a fixed positive odd start either reaches
terminal `1` or has unbounded `E_j`. Cycles and exceptional fixed starts do
not escape the argument. The hostile family `2^N-1` supplies arbitrary finite
all-one prefixes but not one fixed infinite all-one trajectory, so it does not
refute C3.

### C4 — `BL-PIIS-R01-04`: `AUDIT_PASS`

All factors are positive and `A_j=j+E_j`, so exact cancellation gives

```text
3^j 2^A_j > 10^j
iff 6^j 2^E_j > 10^j
iff 2^E_j > (5/3)^j.
```

This is only an identity. It contains no unboundedness-to-rate implication.
For the abstract periodic word `(1,1,3)^infinity`, `A_(3t)=5t` and
`E_(3t)=2t`, while the three-step checkpoint ratio is `864/1000=108/125<1`.
Every prefix is subcritical. Its exact 2-adic rational is

```text
-sum_(t>=0) (32/27)^t (1/3+2/9+4/27) = 19/5.
```

It is not assumed to be the itinerary of a fixed positive integer.

### Derived edge — `AUDIT_SCOPE_CORRECTION`

`N5 AND N6 => N7` is logically valid on the common positive-odd domain, but
N6 alone implies N7 for a fixed start. Corrected N5 is only a model-to-integer
bridge when N7 is stated first for an abstract nested chain. No conclusion
about even starts follows without a preprocessing bridge, although every
scoped residue `{7,11,15}` is already odd.

## 3. Model-lifting assessment

The construction is not a finite residue quotient and does not choose a
minimum representative. C1-C3 quantify over all positive odd starts, so every
lift of the three scoped odd residues is retained. The exact modulus and
residue retain valuation timing. The sole lifting defect found is terminal:
a congruence cylinder models the totalized algebraic continuation through
`1` unless earlier terminal shadows are removed. The examples `7` and `23`
remain distinct lifts; nothing in the audited survivor collapses them.

The family `2^N-1` realizes arbitrarily long all-one prefixes with
`r_j=2^(j+1)-1`. It defeats any bounded-horizon promotion, but no such
promotion occurs here. Its inverse limit is `-1`, not a fixed positive start.

## 4. Computation and formalization assessment

No certificate, solver result, exhaustive reduction, Lean file, or formal
proof is part of the candidate. Exact Python-integer/Fraction replay was used
only to falsify the frozen terminal claims and regress the mandatory hostile
families. It confirmed the displayed C1/C2 counterexamples, the all-ones
residues, the `108/125` periodic checkpoint block ratio, and `19/5`. These
computations are not universal evidence; the C3 and C4 passes rest on the
symbolic derivations above.

## 5. Strongest surviving result

Under the terminalized odd-only map on positive odd starts:

1. the affine identity holds for every genuine finite prefix;
2. the modulus `2^(A_j+1)` and residue formula exactly encode the algebraic
   valuation word, and encode the terminalized prefix after earlier terminal
   shadows are excluded;
3. compatible residues identify a diagonal positive integer exactly by
   eventual stabilization, but infinite terminalized-itinerary membership
   additionally requires nonterminality at every stage;
4. every fixed positive odd start either reaches `1` or has unbounded `E_j`;
5. the checkpoint inequality is exactly equivalent to
   `2^E_j>(5/3)^j`; unbounded `E_j` alone is insufficient;
6. fixed-start bounded-excess nonterminal itineraries are excluded directly
   by C3.

It does not establish N8, N1 checkpoint totality, F1-X, F1, R, or the Collatz
conjecture. The decisive unbounded-but-subcritical image cut remains open.

## 6. Verdict and confidence limits

Package outcome: `AUDIT_PARTIAL_PASS_EXACT_FAILURES`.
Calibrated proof-auditor verdict: `incomplete` for the frozen four-claim
package as stated. C3 and C4 are valid local results; C1 and C2 require exact
terminal-scope corrections; the N7 consequence survives on fixed positive
odd starts with a smaller dependency set.

Confidence is limited to this symbolic audit of the frozen bytes. No proof
assistant checked the derivations, no independent second auditor is imported,
and no target-reaching bridge was assessed. Package validation certifies only
identity and completeness.

## 7. Minimal next action

Return the immutable findings to `collatzproof`. The controller should route a
new author/discovery revision that explicitly chooses either terminal-valid
cylinders (congruence class minus earlier terminal shadows) or a totalized map,
and that repairs C2 with an all-stage nonterminal condition. Preserve P1 r01
and this P7 r01 audit. Do not send this partial audit to readiness, compiler,
or certificate verification, and do not attempt N8 in this transition.

## Fixed boundary at end

```text
p3_admissible=false
p3_started=false
integration_started=false
N8=open
N1-CHECKPOINT-TOTALITY=open
F1-X=open
F1=open
R=open
proof_candidate=none
root_release_gate=FAIL
```
