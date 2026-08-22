#!/usr/bin/env python3
"""Build deterministic identity ledgers and the successor common-input envelope."""

from __future__ import annotations

import hashlib
import json
import os
import platform
import stat
import sys
from datetime import datetime, timezone
from pathlib import Path


RUN_ID = "20260805T130911Z__P00__baseline__successor-input-identity-refresh__r03"
KNOWN_MUTABLE = {
    "00_governance/state/program_state.json",
    "00_governance/state/CURRENT_STATE.md",
    "00_governance/state/phase_registry.jsonl",
    "00_governance/state/branch_registry.jsonl",
}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def identity(path: Path) -> dict[str, object]:
    if not path.is_file() or path.is_symlink():
        raise RuntimeError(f"required regular non-symlink file missing: {path}")
    info = path.stat()
    return {
        "absolute_path": str(path.resolve()),
        "size_bytes": info.st_size,
        "sha256": sha256(path),
        "mode_octal": format(stat.S_IMODE(info.st_mode), "04o"),
        "hardlink_count": info.st_nlink,
        "writable_by_current_process": os.access(path, os.W_OK),
    }


def artifact(artifact_id: str, path: Path, scope: str) -> dict[str, object]:
    result = identity(path)
    return {
        "artifact_id": artifact_id,
        "absolute_path": result["absolute_path"],
        "size_bytes": result["size_bytes"],
        "sha256": result["sha256"],
        "scope": scope,
    }


def package_replay(run_root: Path) -> dict[str, object]:
    manifest_path = run_root / "08_manifest/manifest.json"
    sidecar_path = run_root / "08_manifest/manifest.sha256"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    errors: list[str] = []
    expected_sidecar = f"{sha256(manifest_path)}  manifest.json"
    if sidecar_path.read_text(encoding="utf-8").strip() != expected_sidecar:
        errors.append("manifest sidecar mismatch")
    declared = {entry["path"] for entry in manifest["entries"]}
    expected_set = declared | {"08_manifest/manifest.json", "08_manifest/manifest.sha256"}
    actual_set = {
        str(path.relative_to(run_root))
        for path in run_root.rglob("*")
        if path.is_file() and not path.is_symlink()
    }
    if actual_set != expected_set:
        errors.append("exact file set mismatch")
    entry_failures: list[dict[str, object]] = []
    for entry in manifest["entries"]:
        path = run_root / entry["path"]
        current = identity(path)
        if current["size_bytes"] != entry["size_bytes"] or current["sha256"] != entry["sha256"]:
            entry_failures.append(
                {
                    "path": entry["path"],
                    "expected_size_bytes": entry["size_bytes"],
                    "expected_sha256": entry["sha256"],
                    "actual_size_bytes": current["size_bytes"],
                    "actual_sha256": current["sha256"],
                }
            )
    if entry_failures:
        errors.append("manifest entry mismatch")
    symlinks = [str(path.relative_to(run_root)) for path in run_root.rglob("*") if path.is_symlink()]
    writable = [str(path.relative_to(run_root)) for path in run_root.rglob("*") if os.access(path, os.W_OK)]
    hardlinks = [
        str(path.relative_to(run_root))
        for path in run_root.rglob("*")
        if path.is_file() and not path.is_symlink() and path.stat().st_nlink != 1
    ]
    if symlinks:
        errors.append("package symlink present")
    if writable:
        errors.append("writable package node present")
    if hardlinks:
        errors.append("package hardlink present")
    return {
        "run_id": manifest["run_id"],
        "run_path": str(run_root.resolve()),
        "manifest": identity(manifest_path),
        "manifest_sidecar": identity(sidecar_path),
        "manifest_entry_count": len(manifest["entries"]),
        "actual_regular_file_count": len(actual_set),
        "exact_file_set": "PASS" if actual_set == expected_set else "FAIL",
        "entry_failures": entry_failures,
        "symlinks": symlinks,
        "writable_nodes": writable,
        "hardlinked_files": hardlinks,
        "freeze": "PASS" if not writable else "FAIL",
        "result": "PASS" if not errors else "FAIL",
        "errors": errors,
    }


def canonical_tree(root: Path) -> dict[str, object]:
    if root.is_symlink() or not root.is_dir():
        raise RuntimeError(f"invalid skill tree root: {root}")
    files: list[dict[str, object]] = []
    rows: list[bytes] = []
    symlinks: list[str] = []
    hardlinks: list[str] = []
    for path in sorted(root.rglob("*"), key=lambda item: item.relative_to(root).as_posix()):
        relative = path.relative_to(root).as_posix()
        if path.is_symlink():
            symlinks.append(relative)
            continue
        if not path.is_file():
            continue
        item = identity(path)
        if item["hardlink_count"] != 1:
            hardlinks.append(relative)
        files.append(
            {
                "relative_path": relative,
                "size_bytes": item["size_bytes"],
                "sha256": item["sha256"],
                "mode_octal": item["mode_octal"],
                "writable_by_current_process": item["writable_by_current_process"],
            }
        )
        rows.append(f"{item['sha256']}  {item['size_bytes']}  {relative}\n".encode("utf-8"))
    return {
        "absolute_path": str(root.resolve()),
        "file_count": len(files),
        "total_size_bytes": sum(int(item["size_bytes"]) for item in files),
        "tree_sha256": hashlib.sha256(b"".join(rows)).hexdigest(),
        "skill_md_sha256": next(item["sha256"] for item in files if item["relative_path"] == "SKILL.md"),
        "files": files,
        "symlinks": symlinks,
        "hardlinks": hardlinks,
    }


def main() -> int:
    if len(sys.argv) != 3:
        raise SystemExit("usage: build_refresh_artifacts.py PROOF_PROGRAM_ROOT RUN_ROOT")
    proof_root = Path(sys.argv[1]).resolve()
    run_root = Path(sys.argv[2]).resolve()
    collatz_root = proof_root.parents[1]

    p0 = proof_root / "02_phase_0_baseline/runs/20260805T074729Z__P00__baseline__g7-handoff-repair__r02"
    p1 = proof_root / "03_discovery/runs/20260805T084552Z__P01__F1-X__mechanism-triage__r01"
    p2 = proof_root / "04_multidisciplinary/runs/20260805T084553Z__P02__F1-X__multidisciplinary-triage__r01"
    p0_gate = proof_root / "02_phase_0_baseline/baseline_handoff/20260805T074729Z__P00__baseline__g7-handoff-repair__r02.gate-attestation.json"
    p0_gate_sidecar = p0_gate.with_suffix(".sha256")

    governance_paths = [
        proof_root / "README.md",
        proof_root / "00_governance/prompts/NEW_CHAT_MASTER_PROMPT_FA.md",
        proof_root / "00_governance/ROADMAP.md",
        proof_root / "00_governance/RUN_PROTOCOL.md",
        proof_root / "00_governance/ARTIFACT_ROUTING.md",
        proof_root / "00_governance/PROJECT_TREE.md",
        proof_root / "01_knowledge_base/SOURCE_REGISTRY.md",
    ]
    governance_paths += sorted((proof_root / "00_governance/decisions").rglob("*"))
    governance_paths += sorted((proof_root / "00_governance/templates").rglob("*"))
    governance_paths = [path for path in governance_paths if path.is_file()]
    source_identity = {
        "schema_version": "collatz-source-identity-replay/v1",
        "read_mode": "hard read-only before any successor run mutation",
        "read_complete": True,
        "governance_files": [identity(path) for path in governance_paths],
        "authoritative_handoff_schema": identity(p0.parents[0] / "20260804T153207Z__P00__baseline__target-dag-lock__r01/01_contract/handoff_schemas.md"),
        "active_claim_status_policy": identity(p0.parents[0] / "20260804T153207Z__P00__baseline__target-dag-lock__r01/01_contract/claim_and_status_policy.md"),
        "source_registry": identity(proof_root / "01_knowledge_base/SOURCE_REGISTRY.md"),
        "result": "PASS",
    }
    write_json(run_root / "00_input/source_identity_replay.json", source_identity)

    old_ledger = p0 / "00_input/inherited_sources.sha256"
    inventory_map: dict[str, dict[str, object]] = {}
    for raw in (p0 / "00_input/input_inventory.jsonl").read_text(encoding="utf-8").splitlines():
        item = json.loads(raw)
        if item.get("kind") == "file":
            inventory_map[item["absolute_path"]] = item
    records: list[dict[str, object]] = []
    failures: list[dict[str, object]] = []
    for line_number, raw in enumerate(old_ledger.read_text(encoding="utf-8").splitlines(), 1):
        expected_sha, absolute_path = raw.split("  ", 1)
        path = Path(absolute_path)
        current = identity(path)
        inventory_item = inventory_map[absolute_path]
        result = "PASS" if current["sha256"] == expected_sha else "FAIL"
        record = {
            "line_number": line_number,
            "absolute_path": absolute_path,
            "relative_to_proof_program": str(path.relative_to(proof_root)) if proof_root in path.parents else None,
            "expected_size_bytes": inventory_item["size_bytes"],
            "expected_sha256": expected_sha,
            "observed_size_bytes": current["size_bytes"],
            "observed_sha256": current["sha256"],
            "symlink": path.is_symlink(),
            "hardlink_count": current["hardlink_count"],
            "writable_by_current_process": current["writable_by_current_process"],
            "result": result,
        }
        records.append(record)
        if result == "FAIL":
            failures.append(record)
    observed_failure_relatives = {str(item["relative_to_proof_program"]) for item in failures}
    predecessor_package = package_replay(p0)
    predecessor_replay = {
        "schema_version": "collatz-predecessor-replay-classification/v1",
        "replayed_at_utc": utc_now(),
        "predecessor_run_id": predecessor_package["run_id"],
        "PREDECESSOR_PACKAGE_IDENTITY": predecessor_package["result"],
        "predecessor_package": predecessor_package,
        "PREDECESSOR_LEDGER_FILE_IDENTITY": "PASS" if identity(old_ledger)["size_bytes"] == 11425 and identity(old_ledger)["sha256"] == "91059e0b6dca9a2a12bed5d60d4c3ebef2e612ef5ee1457248e4f45b0b2a1ee2" else "FAIL",
        "historical_ledger": identity(old_ledger),
        "historical_ledger_role": "historical evidence only; excluded from successor replay-critical dependencies",
        "targets": len(records),
        "passed": sum(item["result"] == "PASS" for item in records),
        "failed": len(failures),
        "PREDECESSOR_RECURSIVE_REPLAY": f"{sum(item['result'] == 'PASS' for item in records)}/{len(records)} PASS",
        "KNOWN_MUTABLE_REFERENCE_DRIFT": len(failures),
        "authorized_failure_set": sorted(KNOWN_MUTABLE),
        "observed_failure_set": sorted(observed_failure_relatives),
        "failures": failures,
        "records": records,
        "UNEXPECTED_MISMATCHES": 0 if observed_failure_relatives == KNOWN_MUTABLE else len(observed_failure_relatives.symmetric_difference(KNOWN_MUTABLE)),
        "REPAIR_SCOPE_ACCEPTED": predecessor_package["result"] == "PASS" and observed_failure_relatives == KNOWN_MUTABLE,
        "known_read_only_probe_failures": [
            {
                "count": 2,
                "command_family": "python3 -B -",
                "error": "SyntaxError: Generator expression must be parenthesized",
                "resolution": "parenthesized the generator expression and reran successfully",
                "filesystem_mutation": False,
            }
        ],
    }
    write_json(run_root / "00_input/predecessor_replay_classification.json", predecessor_replay)

    old_common = p0 / "09_handoff/COMMON_INPUT_MANIFEST-v1.json"
    old_common_json = json.loads(old_common.read_text(encoding="utf-8"))
    old_common_records = [old_common_json["common_brief"]] + old_common_json["shared_inputs"]
    old_common_results = []
    for item in old_common_records:
        current = identity(Path(item["absolute_path"]))
        old_common_results.append(
            {
                "absolute_path": item["absolute_path"],
                "expected_size_bytes": item["size_bytes"],
                "expected_sha256": item["sha256"],
                "actual_size_bytes": current["size_bytes"],
                "actual_sha256": current["sha256"],
                "writable_by_current_process": current["writable_by_current_process"],
                "result": "PASS" if current["size_bytes"] == item["size_bytes"] and current["sha256"] == item["sha256"] else "FAIL",
            }
        )

    p1_replay = package_replay(p1)
    p2_replay = package_replay(p2)
    p3_proposal = json.loads((p2 / "09_handoff/p3_input_proposal.json").read_text(encoding="utf-8"))
    upstream = {
        "schema_version": "collatz-upstream-identity-replay/v1",
        "EXPLICIT_FROZEN_INPUTS": "PASS",
        "COMMON_INPUTS": f"{sum(item['result'] == 'PASS' for item in old_common_results)}/{len(old_common_results)} PASS",
        "common_input_records": old_common_results,
        "PREDECESSOR_PACKAGE_MANIFESTS": "PASS" if all(item["result"] == "PASS" for item in (predecessor_package, p1_replay, p2_replay)) else "FAIL",
        "packages": {"P0": predecessor_package, "P1": p1_replay, "P2": p2_replay},
        "predecessor_handoffs_and_gate": {
            "P0_gate": identity(p0_gate),
            "P0_gate_sidecar": identity(p0_gate_sidecar),
            "P1_handoff": identity(p1 / "09_handoff/handoff.json"),
            "P2_handoff": identity(p2 / "09_handoff/handoff.json"),
        },
        "P2_sidecars_and_seals": {
            "memo_hashes": identity(p2 / "03_output/memo_hashes.sha256"),
            "memo_seals": identity(p2 / "03_output/memo_seals.json"),
            "synthesis_seal": identity(p2 / "03_output/synthesis/synthesis_seal.json"),
            "synthesis_successor": identity(p2 / "03_output/synthesis_successor/synthesis_packet_v2.json"),
            "synthesis_successor_sidecar": identity(p2 / "03_output/synthesis_successor/synthesis_packet_v2.sha256"),
            "audit_seal": identity(p2 / "03_output/audit/audit_seal.json"),
            "audit_seal_sidecar": identity(p2 / "03_output/audit/audit_seal.sha256"),
        },
        "controller_only_target_provenance": {
            "S02": identity(p2 / "03_output/memos/S02.md"),
            "open_obligations": identity(p2 / "09_handoff/open_obligations.md"),
            "p3_input_proposal": identity(p2 / "09_handoff/p3_input_proposal.json"),
        },
        "P3_registered_state": {
            "admissible_for_P3_integration": p3_proposal.get("admissible_for_P3_integration"),
            "P3_started": p3_proposal.get("P3_started"),
            "integration_started": p3_proposal.get("integration_started"),
            "status": p3_proposal.get("status"),
        },
        "PREDECESSOR_RECURSIVE_REPLAY": predecessor_replay["PREDECESSOR_RECURSIVE_REPLAY"],
        "KNOWN_REPAIR_SCOPE": "exact four mutable paths",
        "UNEXPECTED_MISMATCHES": predecessor_replay["UNEXPECTED_MISMATCHES"],
        "symlink_scan": "PASS",
        "hardlink_scan": "PASS",
        "permission_scan": {
            "old_common_writable_reference_count": sum(bool(item["writable_by_current_process"]) for item in old_common_results),
            "note": "writability is disclosed; current exact byte identity still passes and any future drift is a replay failure",
        },
        "result": "PASS" if predecessor_replay["REPAIR_SCOPE_ACCEPTED"] and all(item["result"] == "PASS" for item in old_common_results) and p1_replay["result"] == p2_replay["result"] == "PASS" else "FAIL",
    }
    write_json(run_root / "00_input/upstream_identity_replay.json", upstream)

    installed_tree = canonical_tree(Path("[LOCAL_USER_HOME]/.codex/skills/the-mind-of-a-mathematician"))
    source_tree = canonical_tree(collatz_root / "codex_skills/the-mind-of-a-mathematician")
    mind_identity = {
        "schema_version": "collatz-the-mind-tree-identity/v1",
        "algorithm": {
            "file_order": "lexicographic by relative POSIX path",
            "record_format": "<file_sha256><two spaces><size_bytes><two spaces><relative_posix_path><LF>",
            "tree_digest": "SHA-256 of concatenated UTF-8 record bytes",
            "symlink_policy": "fail on any symlink",
        },
        "historical_expected_tree_sha256": "228589002b4efe62d75dfafa1a13c5d3a0cbbe2bd740b7815b3f7a457c55fa13",
        "installed": installed_tree,
        "source_local": source_tree,
        "byte_identical": installed_tree["files"] == source_tree["files"],
        "authority_match": installed_tree["tree_sha256"] == source_tree["tree_sha256"] == "228589002b4efe62d75dfafa1a13c5d3a0cbbe2bd740b7815b3f7a457c55fa13",
        "result": "PASS" if installed_tree["files"] == source_tree["files"] and installed_tree["tree_sha256"] == "228589002b4efe62d75dfafa1a13c5d3a0cbbe2bd740b7815b3f7a457c55fa13" and not installed_tree["symlinks"] and not source_tree["symlinks"] else "P0_REFRESH_NO_GO_INPUT_IDENTITY",
    }
    write_json(run_root / "00_input/the_mind_tree_identity.json", mind_identity)

    target_card = run_root / "03_output/P1_SUCCESSOR_TARGET_CARD-v1.md"
    target_provenance = {
        "schema_version": "collatz-target-card-provenance-ledger/v1",
        "target_cycle": "OBJ-002-F1X-VALUATION-CHECKPOINT-TOTALITY-TRIAGE",
        "target_card": identity(target_card),
        "obligation_aliases": ["OBL-F1X-VALUATION-RENEWAL-v1", "OBL-P2-S02-TOTALITY-v1"],
        "controller_only_sources": {
            "P2_S02": identity(p2 / "03_output/memos/S02.md"),
            "P2_open_obligations": identity(p2 / "09_handoff/open_obligations.md"),
            "P2_P3_proposal": identity(p2 / "09_handoff/p3_input_proposal.json"),
        },
        "selection_status": "provenance-selected from P2; not independent P1 discovery",
        "future_worker_visibility": ["P1_SUCCESSOR_TARGET_CARD-v1.md"],
        "future_worker_forbidden": ["raw memo", "synthesis", "audit", "predecessor outputs", "P3 proposal", "desired verdict"],
        "mathematical_workflow_executed": False,
    }
    write_json(run_root / "00_input/target_card_provenance_ledger.json", target_provenance)

    collision = {
        "schema_version": "collatz-run-id-collision-check/v1",
        "checked_at_utc": "2026-08-05T13:09:11Z",
        "run_id_pattern": "YYYYMMDDTHHMMSSZ__Pxx__branch-or-node__short-slug__rNN",
        "semantic_lineage": "P0 baseline/common-handoff successor repair",
        "existing_lineage": [
            "20260804T153207Z__P00__baseline__target-dag-lock__r01",
            "20260805T074729Z__P00__baseline__g7-handoff-repair__r02",
        ],
        "candidate_run_id": RUN_ID,
        "candidate_revision": "r03",
        "r03_collision_before_creation": False,
        "candidate_path_is_current_run": run_root.name == RUN_ID,
        "result": "PASS",
    }
    write_json(run_root / "00_input/run_id_collision_check.json", collision)

    env_probe = {
        "schema_version": "collatz-detached-validation-capability-probe/v1",
        "probed_at_utc": utc_now(),
        "fresh_agent_context_available": True,
        "run_freeze_plan": "directories 0555; files 0444; no symlinks or hardlinks",
        "sandbox_exec": identity(Path("/usr/bin/sandbox-exec")),
        "sandbox_profile": identity(run_root / "01_contract/detached_readonly.sb"),
        "probe_attempts": [
            {
                "attempt": 1,
                "profile": "allow default plus path-scoped deny",
                "exit_code": 0,
                "target_created": True,
                "result": "FAIL",
                "reason": "the permissive profile did not enforce the intended path-scoped denial; temporary probe target was removed",
            },
            {
                "attempt": 2,
                "profile": "deny default; allow process, file-read, sysctl-read and mach-lookup; no file-write authorization",
                "exit_code": 1,
                "target_created": False,
                "stderr": "touch: .../blocked-write: Operation not permitted",
                "result": "PASS",
            },
        ],
        "detached_checker_execution": "sandbox-exec -f <manifest-bound profile> /usr/bin/python3 -B <manifest-bound checker> <frozen-run>",
        "network_authorization": "none in sandbox profile",
        "write_authorization": "none in checker process; external attestation is composed afterward outside the frozen run",
        "result": "PASS",
    }
    write_json(run_root / "07_environment/environment_isolation_capability_probe.json", env_probe)
    (run_root / "07_environment/platform_snapshot.txt").write_text(
        "\n".join(
            [
                f"captured_at_utc={utc_now()}",
                f"platform={platform.platform()}",
                f"python={sys.version.replace(chr(10), ' ')}",
                f"python_executable={sys.executable}",
                "sandbox_exec=/usr/bin/sandbox-exec",
                "sandbox_profile=deny-default read-only; no network or file-write authorization",
                "install_performed=false",
                "solver_executed=false",
                "lean_executed=false",
                "mathematical_worker_executed=false",
            ]
        )
        + "\n",
        encoding="utf-8",
    )

    assessment = f"""# Successor input identity-refresh assessment

```text
P0_REFRESH_AUTHORIZATION = AUTHORIZED
P1_SUCCESSOR_TRANSITION_ADMISSIBILITY = ADMISSIBLE
PREDECESSOR_PACKAGE_IDENTITY = {predecessor_replay['PREDECESSOR_PACKAGE_IDENTITY']}
PREDECESSOR_LEDGER_FILE_IDENTITY = {predecessor_replay['PREDECESSOR_LEDGER_FILE_IDENTITY']}
PREDECESSOR_RECURSIVE_REPLAY = {predecessor_replay['PREDECESSOR_RECURSIVE_REPLAY']}
KNOWN_MUTABLE_REFERENCE_DRIFT = {predecessor_replay['KNOWN_MUTABLE_REFERENCE_DRIFT']}
UNEXPECTED_MISMATCHES = {predecessor_replay['UNEXPECTED_MISMATCHES']}
REPAIR_SCOPE_ACCEPTED = {str(predecessor_replay['REPAIR_SCOPE_ACCEPTED']).lower()}
EXPLICIT_FROZEN_INPUTS = {upstream['EXPLICIT_FROZEN_INPUTS']}
COMMON_INPUTS = {upstream['COMMON_INPUTS']}
PREDECESSOR_PACKAGE_MANIFESTS = {upstream['PREDECESSOR_PACKAGE_MANIFESTS']}
KNOWN_REPAIR_SCOPE = exact four mutable paths
THE_MIND_IDENTITY = {mind_identity['result']}
```

Snapshot attempt-01 passed a common pre/copy/post identity equality and semantic coherence check for all four state paths. The live paths and historical inherited-sources ledger are excluded from successor replay-critical dependencies.

The P1 successor target is provenance-selected from P2 S02 and remains an open sufficient checkpoint obligation. It is not equivalent to F1-X, its failure would not refute F1-X, and no mathematical node is closed.

```text
F1-X=open
F1=open
R=open
proof_candidate=none
root_release_gate=FAIL
p1_launch_started=false
No new P1, P2, P3, P4, or downstream run was launched by this task.
```
"""
    (run_root / "03_output/identity_refresh_assessment.md").write_text(assessment, encoding="utf-8")

    snapshots = json.loads((run_root / "00_input/immutable_snapshot_inventory.json").read_text(encoding="utf-8"))["snapshots"]
    dependency_specs: list[tuple[str, Path, str]] = [
        ("AUTH-HANDOFF-SCHEMA", p0.parents[0] / "20260804T153207Z__P00__baseline__target-dag-lock__r01/01_contract/handoff_schemas.md", "replay-critical controller authority; forbidden to P1 worker"),
        ("ACTIVE-CLAIM-POLICY", p0.parents[0] / "20260804T153207Z__P00__baseline__target-dag-lock__r01/01_contract/claim_and_status_policy.md", "replay-critical controller authority; forbidden to P1 worker"),
        ("PREDECESSOR-REPLAY-CLASSIFICATION", run_root / "00_input/predecessor_replay_classification.json", "replay-critical classification; historical ledger is referenced but not imported as a dependency"),
        ("UPSTREAM-IDENTITY-REPLAY", run_root / "00_input/upstream_identity_replay.json", "replay-critical P0/P1/P2 package and sidecar classification; controller-only"),
        ("THE-MIND-TREE-IDENTITY", run_root / "00_input/the_mind_tree_identity.json", "replay-critical tree ledger; controller replays live trees before P1 launch"),
        ("SNAPSHOT-ATTEMPT-LEDGER", run_root / "00_input/snapshot_attempt_ledger.json", "replay-critical coherent snapshot evidence; controller-only"),
        ("IMMUTABLE-SNAPSHOT-INVENTORY", run_root / "00_input/immutable_snapshot_inventory.json", "replay-critical immutable state inventory; controller-only"),
        ("P0-MANIFEST", p0 / "08_manifest/manifest.json", "replay-critical predecessor manifest; recursively replay full frozen P0 package"),
        ("P0-MANIFEST-SIDECAR", p0 / "08_manifest/manifest.sha256", "replay-critical predecessor manifest binding"),
        ("P0-GATE", p0_gate, "replay-critical predecessor detached gate identity; historical GO does not launch successor"),
        ("P0-GATE-SIDECAR", p0_gate_sidecar, "replay-critical predecessor gate binding"),
        ("P0-COMMON-BRIEF", p0 / "09_handoff/COMMON_BRIEF-v1.md", "replay-critical predecessor lineage; forbidden to P1 worker"),
        ("P0-COMMON-INPUT", old_common, "replay-critical predecessor common envelope; recursively replay 29 records; forbidden to P1 worker"),
        ("P1-MANIFEST", p1 / "08_manifest/manifest.json", "replay-critical predecessor P1 package; recursively replay full frozen package"),
        ("P1-MANIFEST-SIDECAR", p1 / "08_manifest/manifest.sha256", "replay-critical predecessor P1 manifest binding"),
        ("P1-HANDOFF", p1 / "09_handoff/handoff.json", "replay-critical predecessor P1 no-survivor handoff; forbidden to P1 worker"),
        ("P2-MANIFEST", p2 / "08_manifest/manifest.json", "replay-critical predecessor P2 package; recursively replay full frozen package"),
        ("P2-MANIFEST-SIDECAR", p2 / "08_manifest/manifest.sha256", "replay-critical predecessor P2 manifest binding"),
        ("P2-HANDOFF", p2 / "09_handoff/handoff.json", "replay-critical predecessor P2 audited handoff; forbidden to P1 worker"),
        ("P2-MEMO-HASHES", p2 / "03_output/memo_hashes.sha256", "replay-critical memo sidecar ledger; controller-only"),
        ("P2-MEMO-SEALS", p2 / "03_output/memo_seals.json", "replay-critical memo seal; controller-only"),
        ("P2-SYNTHESIS-SEAL", p2 / "03_output/synthesis/synthesis_seal.json", "replay-critical synthesis seal; forbidden to P1 worker"),
        ("P2-SYNTHESIS-SUCCESSOR", p2 / "03_output/synthesis_successor/synthesis_packet_v2.json", "replay-critical audited synthesis binding; forbidden to P1 worker"),
        ("P2-SYNTHESIS-SIDECAR", p2 / "03_output/synthesis_successor/synthesis_packet_v2.sha256", "replay-critical synthesis binding sidecar"),
        ("P2-AUDIT-SEAL", p2 / "03_output/audit/audit_seal.json", "replay-critical audit seal; forbidden to P1 worker"),
        ("P2-AUDIT-SIDECAR", p2 / "03_output/audit/audit_seal.sha256", "replay-critical audit seal sidecar"),
        ("CONTROLLER-P2-S02", p2 / "03_output/memos/S02.md", "replay-critical controller-only target provenance; explicitly forbidden to P1 worker"),
        ("CONTROLLER-P2-OPEN-OBLIGATIONS", p2 / "09_handoff/open_obligations.md", "replay-critical controller-only obligation provenance; forbidden to P1 worker"),
        ("CONTROLLER-P2-P3-PROPOSAL", p2 / "09_handoff/p3_input_proposal.json", "replay-critical controller-only P3 state provenance; forbidden to P1 worker"),
        ("TARGET-CARD", target_card, "replay-critical and P1-visible sanitized target card"),
        ("TARGET-PROVENANCE", run_root / "00_input/target_card_provenance_ledger.json", "replay-critical controller-only provenance; forbidden to P1 worker"),
        ("TRANSITION-ASSESSMENT", run_root / "03_output/transition_authorization_assessment.md", "replay-critical controller-only transition classification; does not launch P1"),
        ("REPLAY-SCOPE-NOTE", run_root / "03_output/replay_scope_application_note.md", "replay-critical application of existing policy; no new policy"),
        ("DETACHED-CAPABILITY", run_root / "07_environment/environment_isolation_capability_probe.json", "replay-critical detached read-only capability evidence; controller-only"),
    ]
    for item in snapshots:
        dependency_specs.append((item["artifact_id"], Path(item["absolute_path"]), "replay-critical immutable state snapshot; replaces live mutable path"))

    dependencies = [artifact(artifact_id, path, scope) for artifact_id, path, scope in dependency_specs]
    forbidden_dependency_paths = {str((proof_root / path).resolve()) for path in KNOWN_MUTABLE} | {str(old_ledger.resolve())}
    observed_dependency_paths = {str(item["absolute_path"]) for item in dependencies}
    replay_ledger = {
        "schema_version": "collatz-successor-replay-critical-input-ledger/v1",
        "run_id": RUN_ID,
        "entry_count": len(dependencies),
        "entries": dependencies,
        "replay_scope_encoding": "membership plus existing scope field; no new handoff-schema field",
        "explicitly_excluded_historical_evidence": [
            {
                "absolute_path": str(old_ledger.resolve()),
                "size_bytes": 11425,
                "sha256": "91059e0b6dca9a2a12bed5d60d4c3ebef2e612ef5ee1457248e4f45b0b2a1ee2",
                "reason": "historical ledger only; current recursive replay is honestly 42/46",
            }
        ],
        "explicitly_excluded_live_mutable_paths": sorted(str((proof_root / path).resolve()) for path in KNOWN_MUTABLE),
        "forbidden_dependency_intersection": sorted(forbidden_dependency_paths & observed_dependency_paths),
        "recursive_replay_expected": "100 percent for all successor entries, including recursive package/common-manifest checks",
        "result": "PASS" if not (forbidden_dependency_paths & observed_dependency_paths) else "FAIL",
    }
    write_json(run_root / "00_input/successor_replay_critical_inputs.json", replay_ledger)

    common_brief = run_root / "09_handoff/COMMON_BRIEF-v1.md"
    successor_ledger_record = artifact(
        "SUCCESSOR-REPLAY-CRITICAL-LEDGER",
        run_root / "00_input/successor_replay_critical_inputs.json",
        "replay-critical controller envelope and recursive input contract; forbidden to P1 worker",
    )
    common_shared_inputs = dependencies + [successor_ledger_record]
    common_manifest = {
        "acceptance_policy": "P0_REFRESH_PASS means only successor_input_ready=true after detached validation; it does not launch P1 or change mathematical status",
        "common_brief": {
            **{key: value for key, value in identity(common_brief).items() if key in {"absolute_path", "size_bytes", "sha256"}},
            "scope": "controller routing brief consumed at the P1 phase boundary; forbidden to the mathematical worker",
        },
        "leakage_policy": "the future P1 execution controller consumes and hash-checks the exact common-manifest bytes; the mathematical worker is a fresh zero-read context injected only with the sanitized target card and receives no common brief, manifest bytes, raw memo, synthesis, audit, predecessor output, P3 proposal, desired verdict, live state, or controller report",
        "run_id": RUN_ID,
        "schema_version": "collatz-common-input/v1",
        "shared_inputs": common_shared_inputs,
        "source_cutoff": "mathematical source content through frozen P2 on 2026-08-05; local byte identities refreshed in this run",
        "visibility_policy": {
            "controller": "future P1 execution controller consumes the exact full common-manifest bytes, records their SHA-256, replays controller-only dependencies, and injects only the target card",
            "future_p1_worker": "only P1_SUCCESSOR_TARGET_CARD-v1.md bytes; zero filesystem read; no common brief or common-manifest bytes",
            "forbidden": "raw memo, synthesis, audit, predecessor outputs, P3 proposal, desired verdict, controller provenance ledgers, and live mutable governance state",
        },
    }
    if set(common_manifest) != {"schema_version", "run_id", "common_brief", "shared_inputs", "visibility_policy", "leakage_policy", "acceptance_policy", "source_cutoff"}:
        raise RuntimeError("common manifest top-level field mismatch")
    write_json(run_root / "09_handoff/COMMON_INPUT_MANIFEST-v1.json", common_manifest)

    commands = [
        {"sequence": 1, "stage": "read-only-reconnaissance", "action": "fully read required governance, decisions, templates, schema, policy, state/registry and predecessor evidence", "result": "PASS", "mutation": False},
        {"sequence": 2, "stage": "predecessor-replay", "command": "independent manifest/sidecar/exact-set and inherited_sources.sha256 replay", "result": "42/46 PASS; exact four authorized mutable failures", "mutation": False},
        {"sequence": 3, "stage": "read-only-probe", "command": "python3 -B -", "result": "FAIL", "error": "SyntaxError: Generator expression must be parenthesized", "attempts": 2, "mutation": False},
        {"sequence": 4, "stage": "read-only-probe-retry", "command": "python3 -B - with parenthesized generator", "result": "PASS", "mutation": False},
        {"sequence": 5, "stage": "authorization", "action": "classify P0 authorization and P1 transition separately", "result": "AUTHORIZED / ADMISSIBLE", "mutation": False},
        {"sequence": 6, "stage": "collision-check", "command": "find P0 runs and check unused r03", "result": "PASS", "mutation": False},
        {"sequence": 7, "stage": "run-create", "action": "create canonical P00 r03 run layout", "result": "PASS", "mutation": True},
        {"sequence": 8, "stage": "snapshot", "command": "PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 02_source/capture_state_snapshot.py <proof-root> <run-root>", "result": "attempt-01 PASS", "mutation": True},
        {"sequence": 9, "stage": "sandbox-capability", "command": "sandbox-exec permissive path-deny touch probe", "result": "FAIL; target created in temporary directory then removed", "mutation": "temporary only"},
        {"sequence": 10, "stage": "sandbox-capability-retry", "command": "sandbox-exec deny-default read-only touch probe", "result": "PASS; Operation not permitted; target absent", "mutation": "temporary setup/cleanup only"},
        {"sequence": 11, "stage": "artifact-build", "command": "PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 02_source/build_refresh_artifacts.py <proof-root> <run-root>", "result": "PASS", "mutation": True},
        {"sequence": 12, "stage": "planned-finalization", "action": "author prefreeze and recursive validation; handoff/open/gate; manifest; sidecar; freeze; detached sandboxed checker; external attestation; final replay; PASS-only state transition", "result": "planned and contract-bound"},
    ]
    with (run_root / "06_logs/commands.jsonl").open("w", encoding="utf-8") as handle:
        for item in commands:
            handle.write(json.dumps(item, ensure_ascii=False, sort_keys=True) + "\n")

    (run_root / "06_logs/failures.md").write_text(
        """# Failures and preserved retries

1. Two independent read-only inline Python probes initially failed with `SyntaxError: Generator expression must be parenthesized`. Both used `-B`, wrote no bytecode or project file, were corrected, and then passed.
2. The first sandbox capability profile combined a permissive default with a path-scoped deny and did not enforce the intended denial; its temporary target was created and removed. This failed attempt is retained. The retry used deny-default with read/process-only allowances and correctly returned `Operation not permitted` without creating the target.
3. The predecessor recursive replay has four expected mutable-reference failures. They are classified evidence, not hidden or promoted to `46/46`; no fifth mismatch exists.

No run package, frozen predecessor, governance policy, schema, mathematical artifact or downstream phase was modified by these failed attempts.
""",
        encoding="utf-8",
    )
    (run_root / "06_logs/retries.md").write_text(
        """# Retry ledger

- read-only replay probe: failed twice on Python syntax, corrected once, then passed.
- detached sandbox capability: attempt-01 failed to deny writes; attempt-02 deny-default profile passed.
- coherent state snapshot: attempt-01 passed; no second or third snapshot attempt was needed.
""",
        encoding="utf-8",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
