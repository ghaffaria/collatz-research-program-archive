# P8 proof-readiness assessment — PD-core r01 envelope audit

## Root status and decisive bottleneck

`R` is OPEN. The external root-release gate is not reached and the root release gate is `FAIL`.

On the selected active periodic path, the earliest strict decisive open cut is `OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION`. C1 and C2 type a finite candidate-minimum family for each separately fixed period, but no fixed evidence rejects those families uniformly for every arbitrary finite unbounded `p`. Therefore `OBL-PD-R01-CANONICAL-CORE-EMPTY`, both N8 branches, N8, F1-X, F1, F0, and the raw Collatz theorem remain open.

Package outcome: `READINESS_OPEN_CUT_PD_CORE_R01_UNIFORM_FAMILY_REJECTION`.

## 1. Frozen target theorem and map convention

Raw map on positive integers:

```text
C(n)=n/2       if n is even
C(n)=3n+1      if n is odd
R: forall n in Z_{>0}, exists k>=0 such that C^k(n)=1
```

The local odd-only convention is `S(m)=(3m+1)/2^v2(3m+1)` for odd `m>1`, stopped at first state `1`. State `1` is terminal and excluded from every nonterminal canonical core. `F0-MAP-EQUIVALENCE` remains a separately open exact step-simulation and terminal-equivalence portfolio obligation; none of the audited local lemmas bypasses it.

Assessment time: `2026-08-07T04:16:20Z`. Source and literature cutoff: exact controller launch snapshot `2026-08-07T03:32:14Z`; network and new literature search were forbidden. Authority is read-only portfolio readiness and release gating, not proof repair, reaudit, discovery, verification, external review, or root release.

## 2. Strongest currently supported result

The fixed independent P7 auditor passed exactly four objects at narrow scope:

1. `C1/LEM-PD-CORE-R01-01-DISTINCT-STATE-ENVELOPE`: every already-assumed full primitive minimum-normalized core at arbitrary finite unbounded `p>=2` obeys the exact rational distinct-state envelope.
2. `C2/LEM-PD-CORE-R01-02-PER-PERIOD-FINITE-MINIMUM-BOUND`: for each separately fixed `p`, an empty threshold set excludes that one period; otherwise `M_p` exists and yields a finite exact set of candidate minima with `m congruent to 3 modulo 4`. There is no period bound and no finite global candidate set.
3. `C3/LEM-PD-CORE-R01-03-INITIAL-ONE-RUN-CONGRUENCE`: an initial run of `ell` valuation-one steps forces `m congruent to -1 modulo 2^(ell+1)`. This is auxiliary only and gives no run bound, descent, or well-founded order.
4. `EDGE/PD-CORE-R01-UNIFORM-REJECTION-TO-CANONICAL-EMPTY`: C1, C2, and separately established uniform-family rejection conditionally imply canonical-core emptiness, with the empty/nonempty threshold branch preserved. The edge proves neither its open premise nor its conclusion.

The strongest new result class is `valid-local-result`. The earlier portfolio also preserves audited P1-P4 periodic normalization and N7 bounded-excess exclusion as valid local results. The auditor phrase `proof-candidate-no-gap-found-in-this-audit` is restricted to the four fixed local objects and does not promote the program to a proof candidate.

## 3. AND/OR proof-obligation DAG

Root route:

```text
R-RAW-COLLATZ
OR
├─ ROUTE-F (AND: F0, F1, F2)
├─ ROUTE-E (AND: E0, E1, E2)
└─ ROUTE-D (no candidate)
```

Selected active Route-F trace:

```text
C1 AND C2 AND OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION [open]
=> OBL-PD-R01-CANONICAL-CORE-EMPTY [open]

OBL-PD-R01-CANONICAL-CORE-EMPTY AND audited BL-PD-R01-01/02/03
=> OBL-N8-R01-PERIODIC-DIVISIBILITY [open]

A2/BL-N8-R01-02 AND OBL-N8-R01-PERIODIC-DIVISIBILITY
AND OBL-N8-R01-APERIODIC-IMAGE [open]
=> N8-SUBCRITICAL-UNBOUNDED-IMAGE [open]

N7 AND N8 AND N4 => N1-CHECKPOINT-TOTALITY [open]
N1 AND N2 AND N3 AND N4 => F1X-SCOPED-DESCENT [open]
F1X-SCOPED-DESCENT AND F1X-TO-F1-COVERAGE => F1-FIRST-DESCENT [open]
F0 AND F1 AND F2 => ROUTE-F => R [open]
```

C3 is deliberately absent from the first AND edge because the fixed audit makes it auxiliary only. C2's empty threshold branch excludes that period directly; `M_p` exists only in the nonempty branch. The machine-readable DAG in `readiness_snapshot.json` preserves all 11 prior edge objects exactly and appends exactly this one new edge.

## 4. Node ledger and imported verdicts

`node_ledger.json` contains 54 unique node records. Its first 50 records are deep-equal to the immutable baseline in the same order; exactly four records were appended. All prior statuses remain unchanged.

| New node | Imported verdict | State | Maturity | Target role |
|---|---|---|---|---|
| `LEM-PD-CORE-R01-01-DISTINCT-STATE-ENVELOPE` | `AUDIT_PASS` at exact local scope | `proved` | `valid-local-lemma` | closed necessary envelope premise |
| `LEM-PD-CORE-R01-02-PER-PERIOD-FINITE-MINIMUM-BOUND` | `AUDIT_PASS` at exact per-fixed-p scope | `proved` | `valid-local-lemma` | closed per-period candidate reduction |
| `LEM-PD-CORE-R01-03-INITIAL-ONE-RUN-CONGRUENCE` | `AUDIT_PASS` at exact auxiliary scope | `proved` | `valid-local-lemma` | auxiliary, not a required edge premise |
| `OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION` | explicitly excluded/open | `open` | `precise-conjecture` | earliest strict selected open cut |

No certificate exists. `certificate_present=false`, `certificate_verifier_required=false`, and `verifier_report_status=not_applicable_symbolic_packet_no_certificate`. Verifier non-applicability contributes no theorem strength.

## 5. Live, conditional, refuted, and strategy-blocked routes

- Live Route F: open. Selected periodic subroute cut is `OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION`. Its wider bottleneck frontier also contains canonical-core emptiness, both N8 branch exclusions, N8, N4, N2, N3, F1X-to-F1 coverage, and F0.
- Live Route E: open at E1 and E2. Excluding cycles alone cannot exclude unbounded nonperiodic orbits.
- Route D: no candidate.
- Conditional routes: the new C1/C2/uniform edge; the prior canonical-core-to-periodic edge; the A2 plus periodic/aperiodic split to N8; and the N1/F1-X/F1 chain.
- Refuted subarchitectures: pure congruence terminal-prefix promotion and stabilization alone.
- Strategy-blocked architecture: bounded finite state plus bounded correction plus globally bounded block.

Dependency deletion confirms that removing C1 or C2 destroys the typed first edge; removing uniform rejection leaves canonical-core emptiness open; removing canonical emptiness leaves the periodic branch open; removing either N8 branch leaves N8 open; and deleting N7, N8, N4, N1, N2, N3, F1-X, F1, F0, or R breaks the corresponding downstream implication. Deleting C3 removes only auxiliary pruning and does not alter the exact first AND edge.

## 6. Decisive open cut and bottleneck frontiers

Selected active subroute decisive cut: `OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION`.

Why earliest: C1 and C2 are independently audited at their exact scopes, while C3 is auxiliary. The next necessary strict premise is a theorem uniform over all finite but unbounded periods. Per-fixed-p finiteness, bounded word scans, p-bounded regression, finite automata, compactness, induction over `p`, or a period cap have not been proved to supply it.

Downstream selected bottleneck frontier: `OBL-PD-R01-CANONICAL-CORE-EMPTY`, `OBL-N8-R01-PERIODIC-DIVISIBILITY`, `OBL-N8-R01-APERIODIC-IMAGE`, N8, N4, N2, N3, F1X-to-F1 coverage, and F0 all remain open. Route E independently remains blocked by E1 and E2. No duration or effort estimates are fixed, so this report uses decisive-open-cut and bottleneck-frontier terminology, not critical path.

Strongest result surviving deletion of the cut: C1, C2, and C3 remain valid local lemmas; prior P1-P4 normalization and N7 remain valid local results. No target-reaching theorem survives.

## 7. Eleven-label maturity mapping

The labels apply claim by claim and are not a project-distance scale.

1. `observation-or-analogy`: none of the new proof-bearing claims.
2. `precise-conjecture`: R and `OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION`, plus other exact open universal obligations.
3. `empirical-result`: bounded hostile-case and scan observations only; no universal edge.
4. `reproducible-finite-computation`: prior finite regression evidence only; not a certificate for the open cut.
5. `valid-local-lemma`: C1, C2, C3, prior P1-P4 normalization lemmas, and N7 at their fixed scopes.
6. `conditional-theorem`: the exact C1 AND C2 AND uniform-rejection implication, plus prior conditional portfolio edges.
7. `proof-candidate-open-obligations`: some route-level claimed implications in the inherited ledger; the program itself remains `proof_candidate=none`.
8. `proof-candidate-no-known-gap-in-initial-audit`: not assigned to R; the auditor's calibrated phrase is restricted to the four audited local objects.
9. `machine-checked-statement-and-tcb-audited`: none of the new claims.
10. `independently-reproduced-review-ready`: no complete proof claim; package identity replay is not mathematical reproduction.
11. `peer-reviewed-and-community-accepted`: none; this label cannot be self-issued.

Root maturity remains `precise-conjecture`; strongest new local maturity is `valid-local-lemma`.

## 8. Separate readiness axes

| Axis | Assessment |
|---|---|
| Theorem strength | valid local symbolic results; no universal target-reaching theorem |
| Logical audit | one fixed independent audit of C1-C3 and the exact conditional edge; root chain open |
| Machine assurance | no certificate, solver proof, Lean artifact, or kernel check; verifier not applicable |
| Reproducibility | fixed P7 and baseline P8 identities replayed; no second mathematical audit or diverse replay |
| Publication maturity | frozen P8 readiness package only; no root manuscript or proof candidate |
| Peer review | absent/unassessed |
| Community acceptance | unassessed; no external specialist evidence |

These axes are not averaged and do not compensate for an open logical bridge.

## 9. Proof-candidate and root-release gate

| Gate | Verdict | Evidence |
|---|---|---|
| Exact root and conventions | PASS | target card, raw map, odd-only local convention, terminal state |
| Explicit AND/OR route | PASS_AS_DAG_ONLY | F, E, D and all selected edges exposed |
| No unresolved core issue | FAIL | uniform rejection and downstream universal bridges open |
| Machine certificate replay | NOT_APPLICABLE_CURRENT_SYMBOLIC_PACKET | no certificate exists |
| Formal statement/TCB audit | FAIL | no formalization exists |
| Independent mathematical audit | PASS_LOCAL_ONLY_FAIL_ROOT | one local audit, no root audit or second audit |
| Independent clean replay | PASS_PACKAGE_IDENTITY_ONLY_FAIL_ROOT | identity replay only |
| Frozen proof manuscript/package | FAIL | no root proof candidate |
| Limitations disclosure | PASS | open scope, losses, hostile cases, nonclaims explicit |
| External peer review | UNKNOWN_NO_EVIDENCE | none imported |
| Specialist-community acceptance | UNKNOWN_NO_EVIDENCE | none imported |
| Root release | FAIL | R open; `proof_candidate=none`; external gate not reached |

A logically closed machine route would still require independent replay, audit, and external release review. This route is not logically closed, so no external root-release pause contract applies.

## 10. Minimal next action

Exactly one next-owner question is authorized after controller classification:

> Can the arbitrary-unbounded-period candidate families left by C1 and C2 be rejected uniformly—that is, for every p>=2, with an empty S_p excluding that period directly and every candidate odd m congruent to 3 modulo 4 with 3<=m<=M_p in the nonempty branch failing at least one full canonical-core predicate—without assuming a period cap or promoting any bounded scan to universal evidence?

Target node: `OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION`. Intended downstream owner after the controller classifies this fixed readiness output: governed obstruction-first discovery (`collatzmind`), not readiness itself.

## 11. Assessment limits and nonclaims

- No C1-C3 or edge reaudit, repair, proof search, or reinterpretation was performed.
- No uniform-family rejection, canonical-core emptiness, N8 branch exclusion, N8 theorem, F1-X, F1, F0, R, or Collatz theorem was proved.
- The p-bounded and word scans are bounded falsification evidence only.
- No certificate, verifier pass, formalization, second independent audit, external review, or community acceptance was fabricated.
- Package identity and hash agreement establish provenance only.
- No global state or registry was changed by this role.
- This run has no root-release authority.

Run: `20260807T041620Z__P08__F1-X__n8-pd-core-r01-envelope-audit-readiness__r01`.
