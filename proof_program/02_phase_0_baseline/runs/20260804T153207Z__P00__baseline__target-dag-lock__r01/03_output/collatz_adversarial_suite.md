# Collatz adversarial suite

Every later claim selects the applicable checks below before experimentation. A passing finite test is evidence only for its frozen predicate; it is not a proof of the universal statement.

| ID | Adversarial check | Required acceptance evidence |
|---|---|---|
| A01 | `2^N-1` family | symbolic treatment for unbounded `N` or an explicit reason the family is outside the claim; no finite prefix extrapolation |
| A02 | same residue, different lifts | at least two structurally different lifts plus a theorem covering every lift; a representative is insufficient |
| A03 | representative versus class | transition/descent formula contains the lift parameter or proves independence from it |
| A04 | successor completeness | every admissible successor is enumerated; duplicate/missing edges are detected |
| A05 | transition soundness | each finite/symbolic edge expands to actual raw steps with exact arithmetic |
| A06 | terminal bridge | accepted sink/state implies raw-map finite hitting of 1; no synthetic sentinel |
| A07 | well-founded bridge | ranking codomain/order is well-founded and strict decrease is proved at all required checkpoints |
| A08 | finite-to-infinite lifting | explicit coverage theorem maps every claimed integer to an accepted finite object and back |
| A09 | overflow/truncation/sign | arbitrary precision or proved bounds; integer division preconditions; sign conventions cross-checked |
| A10 | min/max and sentinel inversion | specification and implementation agree; no fake optimum/frontier caused by initialization |
| A11 | `NaN`/`Inf`/tolerance | reject nonfinite values; exact predicate not replaced by floating tolerance; interval enclosure direction is correct |
| A12 | formal theorem versus human claim | domains, quantifiers, maps, terminals, and conclusion match byte-for-byte or through a separately audited bridge |
| A13 | parity-word/path realizability | congruence/nonemptiness proof for every symbolic word; infeasible paths excluded |
| A14 | original-start descent | demonstrate `C^k(n)<n`, not merely descent below a later intermediate value |
| A15 | density/probability/almost-all | label statistical scope; forbid promotion to `forall n` without a universal bridge |
| A16 | cycles versus divergence | cycle exclusion and unbounded-nonperiodic exclusion remain distinct obligations |
| A17 | inverse abundance versus forward coverage | supply a forward-coverage theorem, not only many inverse ancestors |
| A18 | admissible image versus junk states | characterize encoded image and show solver/graph result restricts to it |
| A19 | raw/shortcut/odd-only alignment | exact variable-length simulation, domain normalization, terminal and descent preservation |
| A20 | independent checker separation | checker has separate identity/source and does not import generator verification logic |
| A21 | manifest and detached binding | every final file path/size/hash is replayed; manifest excludes itself/sidecar explicitly; sidecar and detached attestation bind final bytes |
| A22 | resource-ledger completeness | one row per frozen countable action, cumulative totals, no reset, category derived from contract; documented omission is FAIL |
| A23 | solver proof-object scope | solver status alone rejected; proof log/schema/checker and narrow theorem are frozen when machine acceptance depends on it |
| A24 | mutation tests | corrupt identity, schema, arithmetic, coverage, duplicate/missing edge, sign, and terminal fields; checker must reject applicable mutations |

## Minimum routing by claim class

- Residue/finite graph: A01–A08, A12–A14, A18–A21, A24.
- Ranking/Lyapunov/interval: A01, A02, A06–A12, A14, A19–A21, A24.
- Statistical/ML/Markov: A01, A02, A12, A15–A17, A19; outputs remain exploratory absent a universal bridge.
- Cycle/SAT/SMT: A04–A06, A09–A13, A16, A18–A24.
- Lean/formal: A06–A08, A12–A14, A18–A21 plus axiom/dependency and statement-alignment reports.

An obstruction that defeats a frozen architecture kills or versions that architecture; increasing a search bound does not erase it.
