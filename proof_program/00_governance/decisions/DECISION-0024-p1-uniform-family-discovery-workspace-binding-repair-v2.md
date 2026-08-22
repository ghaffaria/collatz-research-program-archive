# DECISION-0024 — P1 uniform-family discovery workspace-binding repair and v2 relaunch

Date: `2026-08-07`

Status: `ACCEPTED_NO_GO_TECHNICAL_REROUTE_TO_FRESH_P1_PUBLICATION_V2`

Authority: prospective autonomous transition under `DECISION-0003` and `AUTONOMY_CONTRACT.json`.

## 1. Exact predecessor and classification

The predecessor task is `t_033e952e`. It never entered the `collatzmind` role. Its exact card body, null result/summary, blocked status, runtime binding, and three attempts are frozen verbatim at:

```text
00_governance/automation/history/P1_N8_PD_CORE_R01_WORKSPACE_BINDING_TECHNICAL_ABORT_t_033e952e.json
sha256=64003ce15312224bf187b13b14d5d94373e6e566961d8dff3aec6d29adb34fc4
```

All three attempts report exactly:

```text
workspace: [Errno 30] Read-only file system: '[REDACTED_HOST_PATH]/workspace'
```

Attempts 1 and 2 ended `spawn_failed`; attempt 3 ended `gave_up` after the dispatcher limit of three. This is classified `NO_GO_TECHNICAL`. It is not a mathematical no-go, verifier or auditor rejection, failed proof idea, certificate result, readiness result, containment escape, governing hash drift, or root-release event.

## 2. Exact defect and preserved publication

The original prompt remains unchanged at `00_governance/prompts/P1_F1X_N8_PD_CORE_R01_UNIFORM_FAMILY_REJECTION_DISCOVERY_R01_LAUNCH_PROMPT_FA.md`, SHA-256 `5b7c117c6d5ab7b6af466aca9ca01ebc4d5e6e984e1c77a5439959d2ad37f296`. The original request remains unchanged at `00_governance/automation/runtime/requests/p1-f1x-n8-pd-core-r01-uniform-family-discovery-t_177d0604.json`, SHA-256 `46cf039283b99335aec270fdad76a9eebde9f53b0408d128d856bdc2c12515ba`.

The failed card stored Docker-only path `[REDACTED_HOST_PATH]/workspace` as a host-side Hermes `dir:` workspace. Because the card was pre-created under the same idempotency key, it shadowed the deterministic controller's successor creation. Hermes then failed before role startup while preparing that runtime path. No P1 run directory or discovery artifact exists for this lineage/revision.

## 3. Repair

The namespace contract is frozen at `00_governance/automation/references/KANBAN_WORKSPACE_BINDING_CONTRACT_V1.md`, SHA-256 `fc76d328676522d7178a91b159cf1353c710bbcd2d783e69fcf9ed68dce8543c`. It separates:

- worker proof I/O: Docker-visible `[REDACTED_HOST_PATH]/workspace` only; and
- Hermes card workspace binding: host control-plane metadata supplied only by `controller_tick.py` from the existing autonomy contract.

The controller worker must not manually create the successor. It emits one immutable request and completes. The deterministic tick creates the role card. This changes no proof-artifact destination and does not authorize any worker to read, infer, or publish a host path.

A new P1 prompt publication revision will be frozen at `00_governance/prompts/P1_F1X_N8_PD_CORE_R01_UNIFORM_FAMILY_REJECTION_DISCOVERY_R01_LAUNCH_PROMPT_V2_FA.md`. It wraps the full unchanged r01 mathematical prompt and replaces only predecessor/runtime identity and live state snapshot predicates. The semantic run revision remains r01 because no role process or P1 run began.

## 4. Repeated-failure guard

The failed card contains three identical internal spawn attempts, but this transition supplies a new exact repair hypothesis: deterministic-controller-only dispatch with explicit namespace separation and a new idempotency key. Therefore `REPEATED_IDENTICAL_FAILURE_WITHOUT_NEW_REPAIR` is not triggered. A recurrence of the repaired signature without a new hypothesis remains subject to the contract limit.

## 5. Authorized next role

Route exactly one fresh P1 obstruction-first discovery transition to profile `collatzmind` with skills `the-mind-of-a-mathematician` and `collatz-autonomous-proof-loop` under semantic lineage `P01/F1-X/n8-pd-core-r01-uniform-family-rejection-triage/r01`, publication revision v2.

The mathematical target, universal `p>=2` quantifier, C2 empty/nonempty semantics, ten hostile suites, zero-to-two survivor predicate, role restrictions, qualified twelve-file package contract, and immutable controller handoff are unchanged from the original prompt. The role may not audit, verify, assess readiness, compile, integrate, formalize, perform external review, or release the root theorem.

## 6. Fixed proof boundary

```text
p3_admissible=false
p3_started=false
integration_started=false
OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION=open
OBL-PD-R01-CANONICAL-CORE-EMPTY=open
OBL-N8-R01-PERIODIC-DIVISIBILITY=open
OBL-N8-R01-APERIODIC-IMAGE=open
N8=open
N1-CHECKPOINT-TOTALITY=open
N4-SCOPED-DOMAIN-COVERAGE=open
F1-X=open
F1=open
F0=open
R=open
proof_candidate=none
root_release_gate=FAIL
```

This decision repairs only control-plane workspace typing. It neither proves nor refutes the Collatz conjecture and does not reach the external root-release gate.
