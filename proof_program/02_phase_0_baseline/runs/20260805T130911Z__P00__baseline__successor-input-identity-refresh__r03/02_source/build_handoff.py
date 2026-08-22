#!/usr/bin/env python3
"""Build the pre-gate handoff artifacts for the P0 identity refresh."""

from __future__ import annotations

import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


RUN_ID = "20260805T130911Z__P00__baseline__successor-input-identity-refresh__r03"
TASK_ID = "OBJ-002A-P0-SUCCESSOR-INPUT-IDENTITY-REFRESH"
P0_PARENT = "20260805T074729Z__P00__baseline__g7-handoff-repair__r02"
P1_PARENT = "20260805T084552Z__P01__F1-X__mechanism-triage__r01"
P2_PARENT = "20260805T084553Z__P02__F1-X__multidisciplinary-triage__r01"


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def identity(path: Path, scope: str) -> dict[str, object]:
    stat = path.stat()
    return {
        "absolute_path": str(path.resolve()),
        "size_bytes": stat.st_size,
        "sha256": sha256(path),
        "scope": scope,
    }


def write_text(path: Path, text: str) -> None:
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def write_json(path: Path, value: object) -> None:
    path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("usage: build_handoff.py <run-root>")
    run_root = Path(sys.argv[1]).resolve()
    if run_root.name != RUN_ID:
        raise SystemExit("run id mismatch")

    prefreeze = json.loads((run_root / "05_tests/prefreeze_validation.json").read_text(encoding="utf-8"))
    recursive = json.loads((run_root / "05_tests/recursive_successor_input_validation.json").read_text(encoding="utf-8"))
    if prefreeze.get("result") != "PASS" or recursive.get("result") != "PASS":
        raise SystemExit("prefreeze validation did not pass")

    handoff_dir = run_root / "09_handoff"
    open_obligations_path = handoff_dir / "open_obligations.md"
    gate_candidate_path = handoff_dir / "GATE_CANDIDATE.md"
    handoff_path = handoff_dir / "handoff.json"

    open_obligations = """
# Open obligations after the P0 successor input identity refresh

## Mathematical obligation remains open

- `OBL-F1X-VALUATION-RENEWAL-v1` / `OBL-P2-S02-TOTALITY-v1` remains open.
- The checkpoint is only a sufficient condition for F1-X; equivalence is not claimed.
- Preparing and freezing the target card closes no mathematical node.
- `F1-X=open`, `F1=open`, `R=open`, `proof_candidate=none`, `root_release_gate=FAIL`.

## Operational conditions not discharged by this run

- A detached validator must replay the frozen package in the deny-default read-only sandbox and issue an external gate attestation.
- Even after `P0_REFRESH_PASS`, a separate explicit user instruction is required before an isolated P1 successor may be launched.
- That future launch must bind the exact frozen `COMMON_INPUT_MANIFEST-v1.json` and `P1_SUCCESSOR_TARGET_CARD-v1.md` identities.
- The future P1 context may receive only the sanitized common brief and target card; controller-only provenance remains hidden.

## Preserved P3 status

```text
admissible_for_P3_integration=false
P3_started=false
integration_started=false
status=NO_ADMISSIBLE_P3_INTEGRATION_INPUT
```

```text
p1_launch_started=false
No new P1, P2, P3, P4, or downstream run was launched by this task.
```
"""
    write_text(open_obligations_path, open_obligations)

    contract_id = identity(
        run_root / "01_contract/detached_validation_contract.json",
        "neutral detached acceptance predicate and verdict vocabulary",
    )
    checker_id = identity(
        run_root / "05_tests/validate_successor_input.py",
        "read-only checker frozen with the package",
    )
    gate_candidate = f"""
# Gate candidate — P0 successor input identity refresh

```text
status: PENDING_FINAL_IDENTITY
author recommendation: none
```

The detached validator must derive its own verdict from the complete acceptance
predicate in `{contract_id['absolute_path']}` (size `{contract_id['size_bytes']}`,
SHA-256 `{contract_id['sha256']}`) using checker
`{checker_id['absolute_path']}` (size `{checker_id['size_bytes']}`,
SHA-256 `{checker_id['sha256']}`). The author supplies no desired verdict.

Allowed verdict vocabulary:

```text
P0_REFRESH_PASS
P0_REFRESH_NO_GO_GOVERNANCE
P0_REFRESH_NO_GO_UNEXPECTED_PREDECESSOR_REPLAY
P0_REFRESH_NO_GO_INPUT_IDENTITY
P0_REFRESH_NO_GO_STATE_SNAPSHOT_RACE
P0_REFRESH_NO_GO_DETACHED_VALIDATION_CAPABILITY
P0_REFRESH_NO_GO_DETACHED_VALIDATION
```

`P0_REFRESH_PASS` means only that the frozen successor input package is ready.
It does not launch P1 and does not alter mathematical status.

```text
p1_launch_started=false
No new P1, P2, P3, P4, or downstream run was launched by this task.
F1-X=open
F1=open
R=open
proof_candidate=none
root_release_gate=FAIL
```
"""
    write_text(gate_candidate_path, gate_candidate)

    artifacts = {
        "common_brief": identity(
            handoff_dir / "COMMON_BRIEF-v1.md",
            "sanitized future P1-visible brief; version and location authorized by handoff schema r01",
        ),
        "common_input_manifest": identity(
            handoff_dir / "COMMON_INPUT_MANIFEST-v1.json",
            "authoritative collatz-common-input/v1 successor envelope",
        ),
        "target_card": identity(
            run_root / "03_output/P1_SUCCESSOR_TARGET_CARD-v1.md",
            "frozen deterministic P1-visible target; mathematical workflow not executed",
        ),
        "successor_replay_critical_input_ledger": identity(
            run_root / "00_input/successor_replay_critical_inputs.json",
            "controller replay ledger excluding live mutable paths and the historical predecessor ledger",
        ),
        "snapshot_attempt_ledger": identity(
            run_root / "00_input/snapshot_attempt_ledger.json",
            "coherent pre/copy/post state snapshot evidence",
        ),
        "immutable_snapshot_inventory": identity(
            run_root / "00_input/immutable_snapshot_inventory.json",
            "four run-local replay-critical immutable state snapshots",
        ),
        "predecessor_replay_classification": identity(
            run_root / "00_input/predecessor_replay_classification.json",
            "honest 42/46 historical recursive replay and exact known four-path drift",
        ),
        "upstream_identity_replay": identity(
            run_root / "00_input/upstream_identity_replay.json",
            "P0/P1/P2 packages, sidecars, common inputs, controller provenance and P3-state replay",
        ),
        "the_mind_tree_identity": identity(
            run_root / "00_input/the_mind_tree_identity.json",
            "installed/source-local byte-identical tree identity",
        ),
        "transition_authorization_assessment": identity(
            run_root / "03_output/transition_authorization_assessment.md",
            "separate P0 refresh authorization and P1 successor transition classification",
        ),
        "environment_isolation_capability_probe": identity(
            run_root / "07_environment/environment_isolation_capability_probe.json",
            "tested deny-default read-only process capability",
        ),
        "prefreeze_validation": identity(
            run_root / "05_tests/prefreeze_validation.json",
            "author-side prefreeze validation; no gate authority",
        ),
        "recursive_successor_input_validation": identity(
            run_root / "05_tests/recursive_successor_input_validation.json",
            "author-side recursive replay; no gate authority",
        ),
        "open_obligations": identity(
            open_obligations_path,
            "open mathematical and operational obligations",
        ),
        "gate_candidate": identity(
            gate_candidate_path,
            "neutral candidate pending detached final identity",
        ),
    }

    snapshot_inventory = json.loads(
        (run_root / "00_input/immutable_snapshot_inventory.json").read_text(encoding="utf-8")
    )
    snapshot_attempts = json.loads(
        (run_root / "00_input/snapshot_attempt_ledger.json").read_text(encoding="utf-8")
    )
    predecessor = json.loads(
        (run_root / "00_input/predecessor_replay_classification.json").read_text(encoding="utf-8")
    )
    common_manifest = json.loads(
        (handoff_dir / "COMMON_INPUT_MANIFEST-v1.json").read_text(encoding="utf-8")
    )
    mind = json.loads((run_root / "00_input/the_mind_tree_identity.json").read_text(encoding="utf-8"))

    handoff = {
        "schema_version": "collatz-phase-handoff/v1",
        "run_id": RUN_ID,
        "task_id": TASK_ID,
        "from_phase": "P0-successor-input-identity-refresh",
        "to_phase": "P1-successor-input-only-after-separate-explicit-user-instruction",
        "parent_run_ids": [P0_PARENT, P1_PARENT, P2_PARENT],
        "created_at_utc": utc_now(),
        "status_before_detached_gate": "PENDING_FINAL_IDENTITY",
        "successor_input_ready": False,
        "candidate_input_complete": True,
        "successor_input_ready_semantics": "false while PENDING_FINAL_IDENTITY; only an external P0_REFRESH_PASS may establish final readiness",
        "p0_refresh_authorization": "AUTHORIZED",
        "p1_successor_transition_admissibility": "ADMISSIBLE",
        "p1_launch_started": False,
        "next_action": "await a separate explicit user instruction to launch the isolated P1 successor using the exact frozen successor input-manifest and target-card hashes",
        "artifacts": artifacts,
        "snapshot_bundle_sha256": snapshot_inventory["bundle_sha256"],
        "snapshot_attempts_used": snapshot_attempts["attempts_used"],
        "predecessor_identity": {
            "package": predecessor["PREDECESSOR_PACKAGE_IDENTITY"],
            "ledger_file": predecessor["PREDECESSOR_LEDGER_FILE_IDENTITY"],
            "recursive_replay": predecessor["PREDECESSOR_RECURSIVE_REPLAY"],
            "known_mutable_reference_drift": predecessor["KNOWN_MUTABLE_REFERENCE_DRIFT"],
            "unexpected_mismatches": predecessor["UNEXPECTED_MISMATCHES"],
            "repair_scope_accepted": predecessor["REPAIR_SCOPE_ACCEPTED"],
            "failure_set": predecessor["observed_failure_set"],
        },
        "successor_replay": {
            "record_count": 1 + len(common_manifest["shared_inputs"]),
            "expected": "100 percent",
            "live_mutable_state_paths_imported": False,
            "historical_predecessor_ledger_imported": False,
        },
        "the_mind_identity": {
            "installed_path": mind["installed"]["absolute_path"],
            "source_local_path": mind["source_local"]["absolute_path"],
            "installed_tree_sha256": mind["installed"]["tree_sha256"],
            "source_local_tree_sha256": mind["source_local"]["tree_sha256"],
            "byte_identical": mind["byte_identical"],
        },
        "visibility_policy": common_manifest["visibility_policy"],
        "leakage_policy": common_manifest["leakage_policy"],
        "p3_registered_state": {
            "admissible_for_P3_integration": False,
            "P3_started": False,
            "integration_started": False,
            "status": "NO_ADMISSIBLE_P3_INTEGRATION_INPUT",
        },
        "mathematical_state": {
            "F1-X": "open",
            "F1": "open",
            "R": "open",
            "proof_candidate": "none",
            "root_release_gate": "FAIL",
            "node_or_route_changes": [],
        },
        "phase_boundaries": {
            "new_P1_executed": False,
            "new_P2_executed": False,
            "P3_executed": False,
            "P4_executed": False,
            "compiler_executed": False,
            "solver_executed": False,
            "lean_executed": False,
            "certificate_verification_executed": False,
            "proof_audit_executed": False,
            "readiness_executed": False,
        },
        "nonlaunch_statement": "No new P1, P2, P3, P4, or downstream run was launched by this task.",
    }
    write_json(handoff_path, handoff)
    print(json.dumps({"handoff": identity(handoff_path, "phase handoff"), "gate_candidate": artifacts["gate_candidate"], "open_obligations": artifacts["open_obligations"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
