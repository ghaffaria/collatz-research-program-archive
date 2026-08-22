# Blocked and rejected route ledger

This ledger prevents known failures from being revived under a new label. It records the exact scope of each obstruction; it does not over-generalize a local no-go result.

| Route/pattern | Status | Exact reason | Successor rule | DAG effect |
|---|---|---|---|---|
| deterministic minimum-CRT representative transition in `mod2k3m` v1/v2/v3 | `refuted` | the least CRT representative does not determine the quotient/next state for every lift; representative semantics were incorrectly promoted to class semantics | only a new node/version with all-lifts transition semantics, explicit successor completeness, and finite-to-infinite proof | old frontier/validity claims cannot support `F1` or `R` |
| affected frontier C++ pipeline and its `U/slacks/tight` outputs | `invalid historical artifact` | inherits transition defect; verifier sign reversal, off-by-one, NaN and sentinel/minimum issues are recorded | bytes remain archived; new semantics and independent checker required | no proof-bearing edge |
| exact architecture `V(n)=log n+U(s)` with finite state, bounded correction, and globally bounded block length | `strategy-blocked` | family `2^N-1` obstructs the claimed uniform bounded-block mechanism | a successor must change at least one frozen architectural assumption and receive a new version | kills only this bounded architecture, not every Lyapunov/ranking approach and not `F1-X` itself |
| finite sink/frontier without all-lifts coverage and terminal bridge | `inadmissible proof pattern` | a synthetic sink or finite reachability result does not establish raw-map hitting for all integers | require coverage, transition soundness, realizability, well-founded/terminal bridge | stays in `X` |
| ML, Markov, drift, density, or almost-all evidence as a universal proof | `forbidden inference` | statistical/high-density evidence does not discharge `forall n` | may generate hypotheses only; universal bridge must be separate | stays in `X` |
| cycle exclusion alone as route `E` | `incomplete route` | does not exclude unbounded nonperiodic orbits | must pair with independent closure of `E2` | `E` remains open |
| inverse-tree abundance as forward coverage | `bridge-deficient` | many ancestors do not imply every forward start reaches the target | define and prove a counting-to-universal-forward-coverage bridge such as a scoped `P6` | not admitted to live DAG |
| shortcut/odd-only proof with no raw simulation | `bridge-deficient` | map/domain/step/terminal/descent alignment is missing | freeze separate simulation/equivalence obligation | cannot imply `R` or `F1` |
| old dummy `certificate_generator.py` | `placeholder/not-evidence` | generator output has no accepted independent theorem/checker contract | new frozen obligation and separate verifier required | no DAG edge |
| historical unidentified Mach-O binaries | `not-evidence` | no compiler command, build manifest, or source-to-binary binding | exclude from packages; rebuild only in a later authorized run | no DAG edge |
| current Lean `collatz_project` | `environment scaffold/no-candidate` | contains no Collatz statement or proof-bearing theorem | future formalization begins with statement alignment and separate node/version | no machine-checked Collatz node |
| `compile-proof-obligation` production readiness | `not-production-proven` | frozen v3 package omits one documented ledger invocation; 87 actual versus 86 declared | a new held-out versioned retest must satisfy cumulative accounting; never repair frozen v3 | no Collatz node affected; later P5 must treat omission as FAIL |

Canonical historical bytes are not moved or copied by this Phase-0 run. Future obstruction/rejection/archive directories receive only pointers with path, size, SHA-256, and scope.
