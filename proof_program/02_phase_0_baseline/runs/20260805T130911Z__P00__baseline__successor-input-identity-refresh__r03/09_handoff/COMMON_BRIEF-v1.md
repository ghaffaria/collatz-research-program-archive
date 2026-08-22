# COMMON_BRIEF-v1 — P1 successor identity-refresh instance

- brief_id: `COLLATZ-P1-SUCCESSOR-COMMON-BRIEF-v1-r03`
- source_run: `20260805T130911Z__P00__baseline__successor-input-identity-refresh__r03`
- task_id: `OBJ-002A-P0-SUCCESSOR-INPUT-IDENTITY-REFRESH`
- target_cycle: `OBJ-002-F1X-VALUATION-CHECKPOINT-TOTALITY-TRIAGE`
- schema authority: `collatz-common-input/v1`, SHA-256 `5f23541b5c751807000a43a81ccda0f54ca923c632efc919a1e851bf34bcb99c`
- instance rule: this is a fresh run-scoped `v1` successor; it does not edit or replace predecessor bytes.
- launch rule: package readiness does not launch P1; a separate explicit user instruction must identify the exact frozen input-manifest and target-card hashes.

## Sanitized future P1 view

This brief is controller routing metadata and is not injected into the mathematical worker. The future P1 execution controller must consume and hash-check the exact frozen `COMMON_INPUT_MANIFEST-v1.json` bytes, while the worker context receives only the exact frozen `P1_SUCCESSOR_TARGET_CARD-v1.md` bytes. It does not receive this brief, the common manifest bytes, the raw S02 memo, synthesis, audit, predecessor outputs, P3 proposal, desired verdict, controller provenance ledgers, or live governance-state files.

The target card is provenance-selected from P2 S02; it is not an independent P1 discovery result. The mathematical workflow is not executed in this P0 task.

## Exact target boundary

The raw Collatz map, F1-X statement, all lifts of residues `{7,11,15} mod 16`, valuation sequence, nonuniform checkpoint obligation, raw-map bridge, mandatory falsifiers, forbidden promotions, blocked architecture and claim limits are exactly those in the hash-pinned target card. No summary here supersedes those bytes.

## Visibility and leakage

1. The future P1 execution controller consumes the full frozen common-manifest bytes, records their exact SHA-256, and replays all controller-only dependencies.
2. The future P1 mathematical worker runs in a fresh context with zero filesystem read and sees only the sanitized target card.
3. No predecessor raw output, P2 memo/synthesis/audit, P3 proposal, desired verdict or controller result is injected.
4. The execution controller records the source input-manifest hash and target-card hash; the worker need not receive the manifest bytes or controller-only records.
5. A live The Mind tree mismatch against the frozen installed/source-local tree identity requires a new versioned P0 input refresh; it cannot be accepted silently.
6. Shared model/training-corpus correlation is an independence limitation, not verification.

## Acceptance boundary

The package may be marked `P0_REFRESH_PASS` only by the external detached attestation after complete frozen identity replay. That verdict means `successor_input_ready=true` only. It neither starts P1 nor closes a mathematical node.

## Fixed mathematical state

```text
F1-X=open
F1=open
R=open
proof_candidate=none
root_release_gate=FAIL
```

## Required non-launch statement

```text
No new P1, P2, P3, P4, or downstream run was launched by this task.
```
