# Sealed P1 and P2 execution plan

Status: `prepared-not-executed`.

## Shared launch prerequisite

P1 and P2 may be launched only after:

1. the detached attestation for `20260805T074729Z__P00__baseline__g7-handoff-repair__r02` is valid and says `GO_DISCOVERY`;
2. current state records the exact run, manifest, attestation, and attestation-sidecar identities;
3. the user gives a separate explicit instruction to start P1 and P2.

Both phases must consume the identical bytes and SHA-256 of this run's `COMMON_INPUT_MANIFEST-v1.json` and `COMMON_BRIEF-v1.md`. Every file reference must replay before launch. A live skill-tree mismatch against `00_input/skill_tree_ledger.json` requires a new versioned input; it is not repaired in place.

## P1 sealed execution

- fresh Mind context; no P2 output or desired verdict;
- four packets: `F_first_descent`, `E_failure_modes`, `D_direct_or_new`, `X_exploratory_nonroute`;
- obstruction-first tournament, exact advantage, lost information, bridge deficit, falsifier, duplicate-family test, sub-DAG, and `pursue/rework/kill`;
- candidate generation remains owned by Mind;
- no Compiler, Verifier, Auditor, Readiness, solver, or Lean workflow is implied by catalog membership;
- seal all P1 bytes before reading any P2 material.

## P2 sealed execution

- select/freeze 4–8 discipline cards without P1 output;
- one fresh context per scout with only the common packet, pinned raw inputs, and its own card;
- no peer/P1/synthesis/desired-verdict visibility;
- seal immutable memos, then run fresh non-integrative synthesis, then a separate read-only scope Auditor;
- no cross-field integration inside P2.

## Post-seal routing

Only after both phases and the P2 audit are sealed may P3 inspect them. Genuine integration remains owned by Interdisciplinary and must change a shared object, definition, assumption, observable, or bridge. If deletion changes nothing, P3 emits `no-genuine-integration-bypass`.

A symbolic candidate goes to an independent Auditor. Only one frozen machine-ready obligation may go Compiler -> independent Verifier -> independent Auditor -> Readiness. The representation/proof-architecture catalogs themselves are not downstream evidence.

## Locked observability

Each future role logs prompt/input hashes, permitted paths, context policy, runtime/model if exposed, timing, budget, rejected candidates, failures, tool calls, and leakage check. Unavailable values are exactly `not-observable-from-agent-harness`.

## Hard stop

This repair run prepares handoff only. It launches no P1 branch, P2 scout, synthesis, audit, or P3 integration.
