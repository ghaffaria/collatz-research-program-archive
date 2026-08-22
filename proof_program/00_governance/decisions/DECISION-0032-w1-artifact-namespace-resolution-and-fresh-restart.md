# DECISION-0032 — W1 artifact namespace resolution and fresh restart

## User authority

The user explicitly authorized fixing the identified defect so this class of
failure does not recur, and restarting the Hermes workshop loop.

## Incident

Run `20260814T114621Z__W01__hermes-ideation-workshop__round-02__r02`
entered `FAIL_CLOSED_NOT_SATURATED` after all six coverage scouts completed.
The host-side controller attempted to open a Docker-visible ledger reference
under `[REDACTED_HOST_PATH]/workspace/.../ASSIGNMENT.json` without translating it to the physical
host proof root.  The referenced file existed; the namespace interpretation
was wrong.

## Repair decision

1. Preserve the failed run and its raw outputs as immutable, quarantined
   provenance; do not promote them into the successor.
2. Resolve every ledger-derived artifact reference through one fail-closed
   `resolve_artifact_path` boundary.
3. Accept both canonical `[REDACTED_HOST_PATH]/workspace/...` references and physical paths under
   the exact proof root; reject relative paths, unrelated absolute paths,
   parent traversal, and symlink escapes.
4. Apply the resolver to both legacy scout validation and triadic-coverage
   validation, including subsequent reads from seal report entries.
5. Make every controller invariant replay include a namespace round trip.
6. Gate every future round materialization on a six-case regression suite and
   bind the suite and its hash into the runtime source manifest and preflight.
7. Permit a fresh repair attempt for this exact, independently recognized
   namespace incident only when every affected scout is terminal-success and
   the reported host artifact exists.
8. Bind repair lineage to `scientific_predecessor_run_id`, not to an
   intermediate failed repair attempt.

## Verification before restart

- controller AST: PASS
- next-round preparer AST: PASS
- regression suite: 6/6 PASS
- main-state and namespace invariants: PASS
- failed incident classification: `controller-artifact-namespace`
- all six failed-run scouts: `done`
- Telegram predecessor backlog: empty
- OAuth session use: 15%, below the 40% continuation ceiling
- materialized scientific sessions: 35; planned successor total: 45, below
  the global cap of 55

Pinned source hashes before successor materialization:

- `w1_controller.py`: `c6bdd825fbbca85875e387ccdc3acbf8c0b152871b9449ee0fcddafe0bea5e3c`
- `prepare_next_w1_round.py`: `34d15b21abc7d01201b276a7c9ce3cc4b11056a70739d31db9c6977a83129ed7`
- `test_w1_artifact_path_resolution.py`: `e5ecdb8047c740c95106dd7f42473b03681853d37fa4f3efa15aca500041cbdf`

## Scope guard

This repair restores only the separate W1 ideation lane.  It does not admit a
proof candidate, change the root Collatz claim, resume the main proof loop, or
assert scientific saturation.
