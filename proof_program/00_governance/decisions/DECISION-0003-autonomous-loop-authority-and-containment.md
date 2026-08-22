# DECISION-0003 — Autonomous loop authority and containment

## Status

Accepted by explicit user instruction on 2026-08-06. This decision is prospective and does not rewrite any frozen predecessor prompt or run.

## Decision

Hermes may continuously advance the Collatz proof-research roadmap without waiting for a fresh user prompt after every phase, provided every action is a bounded transition under `AUTONOMY_CONTRACT.json`.

The autonomous system is an orchestrator, not a proof oracle. Discovery, compilation, verification, audit, and readiness are distinct roles and profiles. Each role publishes an immutable handoff; the deterministic controller validates and dispatches it.

Ordinary technical and mathematical failures are transitions. They cause versioned repair, rework, or branch retirement. They do not stop the program.

## Filesystem boundary

Worker file and terminal tools run in an air-gapped Docker container whose only writable host mount is the proof-program root at `[REDACTED_HOST_PATH]/workspace`. No additional host volume or forwarded environment variable is allowed.

Hermes necessarily retains control-plane state outside the proof root: profile configuration, authentication, session/Kanban databases and logs under `~/.hermes`, plus Docker daemon metadata. Those locations are runtime dependencies, not authorized proof-artifact destinations. The model-controlled worker does not receive host terminal access to them.

## Approval boundary

Unattended worker approval prompts are disabled only inside the constrained container. The deterministic controller rejects paths, roles, skills, hashes, and pause reasons not listed in the contract.

## Root theorem boundary

The system may prepare candidates and evidence, but it may not self-declare the Collatz conjecture proved. Root release remains an external gate after logical closure, independent replay, audit, and readiness review.

## Supersession

The explicit-per-phase hard stop in the old Phase-0 master prompt remains historically true for that frozen prompt. This decision supplies new prospective automation authority; it does not mutate or reinterpret prior bytes.

