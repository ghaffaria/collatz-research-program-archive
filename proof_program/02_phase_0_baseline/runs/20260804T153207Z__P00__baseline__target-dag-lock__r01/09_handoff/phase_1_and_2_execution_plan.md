# Sealed P1 and P2 execution plan

Status: `prepared-not-executed`.

## Shared launch prerequisite

Both phases must be launched only after a valid detached Phase-0 gate attestation and a separate explicit user instruction. Each launch receives the identical bytes and SHA-256 of:

- `COMMON_BRIEF-v1.md`;
- `COMMON_INPUT_MANIFEST-v1.json`;
- every raw input named in that manifest.

No mutable “latest” path may replace a pinned input.

## P1 sequence

1. Orchestrator opens a fresh context containing only the common packet.
2. Freeze a P1 run identity, the exact locked P1 prompt from the brief, visibility list, resource limits, and leakage checks.
3. Produce four independent branch packets: `F_first_descent`, `E_failure_modes`, `D_direct_or_new`, `X_exploratory_nonroute`.
4. Within each packet: target/morphology → obstruction ledger → representation tournament → exact advantage → bridge deficit → falsifier/adversarial suite → sub-DAG → `pursue/rework/kill`.
5. Seal packets and a final identity ledger. Do not read P2 until all P1 bytes are frozen.

P1 is not authorized to compile, solve, verify, audit, formalize in Lean, close a node, or broaden the recommended cycle objective.

## P2 sequence

1. Before dispatch, record a panel-selection rationale and freeze 4–8 discipline cards; do not use P1 output for selection.
2. Launch each scout with fresh context and only the common packet, pinned raw inputs, and its own discipline card.
3. Enforce approximately 800 words, explicit evidence class, obstruction/falsifier, candidate obligation, forbidden-inference checks, rejected candidates, and no integration.
4. Seal every memo and input/output identity before any synthesis.
5. Launch a new synthesis context on the fixed bytes; produce a non-integrative comparison and seal it.
6. Launch a new Auditor context on the fixed bytes; audit scope, quantifiers, maps, leakage, and forbidden implications without editing or integrating.

## Locked observability and accounting fields

For every P1/P2 role, log: prompt hash, input manifest hash, permitted path list, context policy, start/end time, latency, model identifier if exposed, runtime identifier if exposed, word budget, token/cost if exposed, rejected candidates, tool calls, failures, and leakage check. Use exactly `not-observable-from-agent-harness` for unavailable values.

## Post-seal convergence

Only after both phases and the P2 audit are frozen may P3 read:

- all P1 survivor packets;
- all P2 memo identities and selected raw memo/candidate bytes;
- the P2 synthesis;
- the P2 audit.

P3 applies the genuine-interaction/deletion test. A real interaction changes a shared object, definition, assumption, or bridge. Otherwise it emits `no-genuine-integration-bypass` and P4 triages sealed P1/P2 evidence directly.

## Stop rule

This plan ends at preparation. No scout, branch, synthesis, audit, or integration task was launched in Phase 0.
