# DECISION-0015 — P1/F1-X/N8 r01 audit publication: registry-serialization technical repair and v2 republication

- **Timestamp (UTC):** 2026-08-06T22:16:57Z
- **Controller task:** `t_5bca0545`
- **Status:** `ACCEPTED_FOR_VERSIONED_TECHNICAL_REPAIR_AND_SAME_NARROW_AUDIT_GATE`
- **Technical classification:** `NO_GO_TECHNICAL_PUBLICATION_REPAIR`
- **Mathematical classification retained:** `GO` only to a fresh independent narrow symbolic audit
- **Supersedes:** the unprocessed v1 publication attempt from this controller task; it does not supersede `DECISION-0014`

## 1. Failed predicate

The controller’s first publication attempt failed the mandatory registry-parse predicate:

```text
JSONL_PARSE_PASS[00_governance/state/phase_registry.jsonl]
```

The first bad record was line 22, which contained the literal renderer suffix `... [truncated]`. The same serialization path affected older long records in both live registries. This occurred because a line-numbered and long-line-truncating `read_file` rendering was accidentally reused as if it were raw file content when the current events were appended.

This is a controller serialization defect. It is not predecessor hash drift, a verifier rejection, a mathematical counterexample, or evidence against the N8 survivor.

## 2. Evidence preservation

The failed bytes are preserved unchanged at:

- `00_governance/automation/history/t_5bca0545-phase_registry-corrupted-write.jsonl`
- `00_governance/automation/history/t_5bca0545-branch_registry-corrupted-write.jsonl`

The detailed reconstruction record is:

- `00_governance/automation/history/T5BCA0545_REGISTRY_SERIALIZATION_REPAIR_V1.json`

The original versioned audit prompt remains unchanged:

- `00_governance/prompts/P7_P1_F1X_N8_R01_PERIODIC_APERIODIC_SYMBOLIC_AUDIT_LAUNCH_PROMPT_FA.md`

The corresponding v1 request was not dispatched: validation failed while the controller task was still running and before Kanban completion. Its exact bytes must be preserved under a withdrawn-request history path, and it must not remain in the active runtime request queue.

## 3. Repair boundary

The repair is intentionally technical and conservative:

1. Keep the exact frozen P0 registry prefixes.
2. Preserve every reconstructable historical transition from redundant decisions, controller histories, state records, intact JSON events, and frozen run identities.
3. Recompute registry hash links over the repaired serialization.
4. Do not change any mathematical classification or claim status.
5. Rebind the live state and a new versioned v2 launch prompt to the repaired registry identities.
6. Emit exactly one active request for this predecessor, targeting the same fresh `collatzauditor` gate.

The repair does **not** assert that reconstructed registry bytes after the exact prefixes are byte-identical to the lost pre-transition serialization. Historical pre-transition hashes remain in the repair record as launch identities rather than being silently rewritten out of the record.

## 4. Fixed mathematical boundary

The earlier `DECISION-0014` remains the governing mathematical route decision:

- the N8 periodic/aperiodic survivor is an unaudited author-side candidate;
- the admissible next gate is an independent symbolic audit only;
- P1, P7, and P8 are not complete by virtue of this routing;
- `N8`, checkpoint totality, `N4`, `F1-X`, `F1`, and `R` remain open;
- `proof_candidate = none`;
- `root_release_gate = FAIL`.

No global Collatz claim, theorem closure, or root release is authorized.

## 5. V2 publication requirements

The v2 prompt must:

- use a new prompt identity and path; the v1 prompt must not be edited;
- identify this decision and the repair record by exact SHA-256;
- identify the repaired live registries and updated state snapshots exactly;
- retain all narrow-audit predicates and role-separation rules from the v1 prompt;
- require fresh independent reconstruction and not inherit the discovery verdict;
- distinguish target-level closure from mechanism-level rejection;
- preserve the source discovery run and its manifest/post-freeze identities.

The v2 request must pass `transition-request.schema.json`, deterministic contract validation, path containment, exact request-count, JSON/JSONL parsing, and role-separation checks before the card may complete.

## 6. Hard-stop decision

No autonomy hard-stop code applies. The failure has a concrete new repair hypothesis and is repairable within the mounted proof root. Governed autonomy therefore requires a versioned technical repair and reroute to the same narrow independent audit gate, not a global pause.
