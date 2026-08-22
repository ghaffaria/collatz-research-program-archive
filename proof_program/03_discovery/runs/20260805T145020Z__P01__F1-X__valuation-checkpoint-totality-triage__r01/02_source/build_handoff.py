#!/usr/bin/env python3
"""Build a current-run P1 successor handoff from validated artifacts."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import stat
import tempfile
from datetime import datetime
from pathlib import Path
from typing import Any, Iterable


NOT_OBSERVABLE = "not-observable-from-agent-harness"
SAFE_COMPONENT = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,95}$")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def identity(path: Path) -> dict[str, Any]:
    path = path.resolve(strict=True)
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or stat.S_ISLNK(info.st_mode) or info.st_nlink != 1:
        raise ValueError(f"artifact is not a singly-linked regular file: {path}")
    return {
        "absolute_path": str(path),
        "size_bytes": info.st_size,
        "sha256": sha256(path),
    }


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def atomic_write_json(path: Path, value: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() or path.is_symlink():
        info = path.lstat()
        if not stat.S_ISREG(info.st_mode) or stat.S_ISLNK(info.st_mode) or info.st_nlink != 1:
            raise ValueError(f"refusing to overwrite unsafe path: {path}")
    fd, temporary_name = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    temporary = Path(temporary_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            json.dump(value, handle, indent=2, sort_keys=True, ensure_ascii=False)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(temporary, 0o644)
        os.replace(temporary, path)
    finally:
        if temporary.exists():
            temporary.unlink()


def first_existing(root: Path, candidates: Iterable[str], required: bool = True) -> Path | None:
    for relative in candidates:
        candidate = root / relative
        if candidate.is_file() and not candidate.is_symlink():
            return candidate
    if required:
        raise FileNotFoundError(f"none of the expected artifacts exists: {list(candidates)}")
    return None


def walk_objects(value: Any) -> Iterable[dict[str, Any]]:
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from walk_objects(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk_objects(child)


def artifact_path_from_ledgers(root: Path, artifact_ids: set[str]) -> Path | None:
    ledger_candidates = [
        "00_input/consumed_input_identity_ledger.json",
        "00_input/consumed_inputs_identity_ledger.json",
        "00_input/controller_input_inventory.json",
        "00_input/successor_envelope_validation.json",
    ]
    for relative in ledger_candidates:
        path = root / relative
        if not path.is_file() or path.is_symlink():
            continue
        try:
            data = read_json(path)
        except (OSError, json.JSONDecodeError):
            continue
        for record in walk_objects(data):
            if record.get("artifact_id") in artifact_ids and isinstance(record.get("absolute_path"), str):
                candidate = Path(record["absolute_path"])
                if candidate.is_file() and not candidate.is_symlink():
                    return candidate
    return None


def safe_component(value: Any, label: str) -> str:
    if not isinstance(value, str) or not SAFE_COMPONENT.fullmatch(value) or value in {".", ".."}:
        raise ValueError(f"unsafe {label}: {value!r}")
    return value


def packet_filename(packet: dict[str, Any]) -> str:
    return f"{safe_component(packet['representation_id'], 'representation_id')}__{safe_component(packet['version'], 'version')}.md"


def pick(mapping: dict[str, Any], *names: str, default: Any = None) -> Any:
    for name in names:
        if name in mapping:
            return mapping[name]
    return default


def parse_latency(execution: dict[str, Any]) -> int | str:
    explicit = pick(execution, "latency_seconds", "duration_seconds")
    if isinstance(explicit, (int, float)) and explicit >= 0:
        return int(explicit)
    started = pick(execution, "started_at_utc", "started")
    finished = pick(execution, "finished_at_utc", "finished")
    if isinstance(started, str) and isinstance(finished, str):
        try:
            start_dt = datetime.fromisoformat(started.replace("Z", "+00:00"))
            finish_dt = datetime.fromisoformat(finished.replace("Z", "+00:00"))
            return max(0, int((finish_dt - start_dt).total_seconds()))
        except ValueError:
            pass
    return NOT_OBSERVABLE


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_root", type=Path)
    parser.add_argument("--response", type=Path)
    parser.add_argument("--validation", type=Path)
    parser.add_argument("--execution", type=Path)
    parser.add_argument("--prompt-preflight", type=Path)
    parser.add_argument("--exact-replay", type=Path)
    parser.add_argument("--target-card", type=Path)
    parser.add_argument("--common-manifest", type=Path)
    parser.add_argument("--parent-manifest", type=Path)
    parser.add_argument("--output", type=Path)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = args.run_root.resolve(strict=True)
    response_path = (args.response or first_existing(root, ["02_source/worker_response.json", "02_source/p1_agent_response.json"])).resolve(strict=True)
    validation_path = (args.validation or first_existing(root, ["05_tests/worker_output_validation.json", "05_tests/p1_output_validation.json"])).resolve(strict=True)
    execution_path = (args.execution or first_existing(root, ["06_logs/worker_execution.json", "06_logs/p1_execution.json"])).resolve(strict=True)
    preflight_path = (args.prompt_preflight or first_existing(root, ["06_logs/model_visible_prompt_preflight.json", "06_logs/prompt_preflight.json"])).resolve(strict=True)
    exact_replay_path = (args.exact_replay or first_existing(root, ["05_tests/exact_falsifier_replay.json", "05_tests/falsifier_replay_results.json"])).resolve(strict=True)
    output_path = (args.output or root / "09_handoff/handoff.json").resolve()

    response = read_json(response_path)
    validation = read_json(validation_path)
    execution = read_json(execution_path)
    preflight = read_json(preflight_path)
    exact_replay = read_json(exact_replay_path)
    metadata = response.get("metadata")
    if not isinstance(metadata, dict) or metadata.get("run_id") != root.name:
        raise ValueError("worker response is not bound to the current run ID")
    for label, report in (("worker validation", validation), ("exact falsifier replay", exact_replay)):
        if report.get("status", report.get("result")) != "PASS":
            raise ValueError(f"{label} is not PASS")
    if execution.get("exit_code") != 0:
        raise ValueError("worker execution exit_code is not zero")
    if preflight.get("status", preflight.get("result")) != "PASS":
        raise ValueError("model-visible prompt preflight is not PASS")

    common_manifest_candidate = args.common_manifest
    if common_manifest_candidate is None and isinstance(metadata.get("common_manifest_path"), str):
        common_manifest_candidate = Path(metadata["common_manifest_path"])
    if common_manifest_candidate is None:
        common_manifest_candidate = artifact_path_from_ledgers(root, {"COMMON-INPUT-MANIFEST", "SUCCESSOR-COMMON-INPUT", "COMMON_MANIFEST"})
    if common_manifest_candidate is None:
        raise FileNotFoundError("common input manifest path was not supplied and could not be resolved")
    common_manifest_path = common_manifest_candidate.resolve(strict=True)
    common_manifest = read_json(common_manifest_path)

    target_candidate = args.target_card
    if target_candidate is None and isinstance(metadata.get("target_card_path"), str):
        target_candidate = Path(metadata["target_card_path"])
    if target_candidate is None:
        target_candidate = artifact_path_from_ledgers(root, {"TARGET-CARD", "P1-SUCCESSOR-TARGET-CARD"})
    if target_candidate is None:
        target_records = [
            record
            for record in common_manifest.get("shared_inputs", [])
            if isinstance(record, dict) and record.get("artifact_id") == "TARGET-CARD"
        ]
        if len(target_records) == 1 and isinstance(target_records[0].get("absolute_path"), str):
            target_candidate = Path(target_records[0]["absolute_path"])
    if target_candidate is None:
        raise FileNotFoundError("target card path was not supplied and could not be resolved")
    target_path = target_candidate.resolve(strict=True)

    common_identity = identity(common_manifest_path)
    target_identity = identity(target_path)
    target_records = [
        record
        for record in common_manifest.get("shared_inputs", [])
        if isinstance(record, dict) and record.get("artifact_id") == "TARGET-CARD"
    ]
    if len(target_records) != 1:
        raise ValueError("common manifest must contain exactly one TARGET-CARD record")
    target_record = target_records[0]
    if (
        target_record.get("absolute_path") != str(target_path)
        or target_record.get("size_bytes") != target_identity["size_bytes"]
        or target_record.get("sha256") != target_identity["sha256"]
    ):
        raise ValueError("target card does not match the common-manifest TARGET-CARD record")

    representations_object = response.get("representations")
    survivors = response.get("survivor_packets")
    if not isinstance(representations_object, dict) or not 3 <= len(representations_object) <= 6:
        raise ValueError("representation count must be between 3 and 6")
    if not isinstance(survivors, list) or not 0 <= len(survivors) <= 2:
        raise ValueError("survivor count must be between 0 and 2")
    representations = [representations_object[key] for key in sorted(representations_object)]

    representation_handoff: list[dict[str, Any]] = []
    representation_by_key: dict[tuple[str, str], dict[str, Any]] = {}
    for packet in representations:
        key = (safe_component(packet["representation_id"], "representation_id"), safe_component(packet["version"], "version"))
        representation_by_key[key] = packet
        packet_path = root / "03_output/representation_packets" / packet_filename(packet)
        representation_handoff.append(
            {
                "representation_id": key[0],
                "version": key[1],
                "status": packet["status"],
                "decision": packet["decision"],
                "exact_object_and_admissible_states": packet["exact_object_and_admissible_states"],
                "encoding_and_image_characterization": packet["encoding_and_image_characterization"],
                "dynamics_property_correspondence": packet["dynamics_property_correspondence"],
                "narrow_claim": packet["narrow_claim"],
                "exact_theorem_level_advantage": packet["exact_theorem_level_advantage"],
                "information_preserved": packet["information_preserved"],
                "information_lost": packet["information_lost"],
                "assumptions": packet["assumptions"],
                "translation_raw_map_contract": packet["translation_raw_map_contract"],
                "bridge_obligations": packet["bridge_obligations"],
                "cheapest_falsifier": packet["cheapest_falsifier"],
                "falsifier_result": packet["falsifier_result"],
                "duplicate_family_result": packet["duplicate_family_result"],
                "universal_coverage_status": packet["universal_coverage_status"],
                "terminal_original_start_bridge": packet["terminal_original_start_bridge"],
                "root_implication": packet["root_implication"],
                "bridge_deficit": packet["bridge_deficit"],
                "tournament_gates": packet["tournament_gates"],
                "packet": identity(packet_path),
            }
        )

    survivor_handoff: list[dict[str, Any]] = []
    for packet in survivors:
        key = (safe_component(packet["representation_id"], "representation_id"), safe_component(packet["version"], "version"))
        if key not in representation_by_key:
            raise ValueError(f"survivor does not match a representation: {key}")
        survivor_handoff.append(
            {
                "representation_id": key[0],
                "version": key[1],
                "status": packet["status"],
                "decision": packet["decision"],
                "exact_advantage_markdown": packet["exact_advantage_markdown"],
                "mandatory_falsifier_disposition_markdown": packet[
                    "mandatory_falsifier_disposition_markdown"
                ],
                "all_lifts_bridge_markdown": packet["all_lifts_bridge_markdown"],
                "raw_map_original_start_bridge_markdown": packet[
                    "raw_map_original_start_bridge_markdown"
                ],
                "narrow_falsifiable_obligation_markdown": packet[
                    "narrow_falsifiable_obligation_markdown"
                ],
                "bridge_deficit_markdown": packet["bridge_deficit_markdown"],
                "packet": identity(root / "03_output/survivor_packets" / packet_filename(packet)),
            }
        )

    survivor_count = len(survivors)
    cycle_outcome = ("no-survivor", "one-survivor", "two-survivors")[survivor_count]
    process_outcome = response.get("process_outcome")
    if not isinstance(process_outcome, dict):
        raise ValueError("worker response lacks process_outcome")
    if process_outcome.get("survivor_count") != survivor_count or process_outcome.get("cycle_outcome") != cycle_outcome:
        raise ValueError("process_outcome disagrees with survivor_packets")
    overall_decision = "pursue" if survivor_count else ("rework" if any(packet["decision"] == "rework" for packet in representations) else "kill")
    next_question = (
        "await a separate explicit instruction for a versioned discovery or transition review; this P1 result supplies no admissible P3 input"
        if survivor_count == 0
        else "await a separate transition-authorization review using the exact frozen P1 survivor packet hashes and the already sealed P2 packet; this P1 task does not authorize P3 launch"
    )

    role_prompt_path = first_existing(root, ["01_contract/worker_role_prompt.md", "01_contract/p1_role_prompt.md"])
    schema_path = first_existing(root, ["01_contract/p1_output_schema.json"])
    context_path = first_existing(root, ["01_contract/context_visibility_policy.md"])
    acceptance_path = first_existing(root, ["01_contract/exact_acceptance_predicate.md", "01_contract/discovery_contract.md"])
    materializer_path = root / "02_source/materialize_worker_response.py"

    token_usage = pick(execution, "usage", "token_usage", default=NOT_OBSERVABLE)
    monetary_cost = pick(execution, "monetary_cost", "cost", default=NOT_OBSERVABLE)
    external_action_count = pick(validation, "completed_external_action_items", "successful_external_action_count")
    failed_action_count = pick(validation, "failed_external_action_attempts", "failed_collaboration_attempts", default=0)
    objective_id = pick(metadata, "task_id", "objective_id", "target_cycle")
    if not isinstance(objective_id, str) or not objective_id:
        raise ValueError("worker metadata does not carry task_id/objective_id/target_cycle")

    parent_manifest_identity = None
    if args.parent_manifest is not None:
        parent_manifest_identity = identity(args.parent_manifest)
    else:
        discovered_parent = artifact_path_from_ledgers(
            root,
            {
                "R03-MANIFEST",
                "P0-REFRESH-MANIFEST",
                "P0-R03-MANIFEST",
                "SUCCESSOR-ENVELOPE-MANIFEST",
                "AUTHORITATIVE-P0-MANIFEST",
                "PARENT-MANIFEST",
            },
        )
        if discovered_parent is not None:
            parent_manifest_identity = identity(discovered_parent)
    if parent_manifest_identity is None:
        raise FileNotFoundError("authoritative frozen r03 parent manifest could not be resolved")

    if external_action_count != 0:
        raise ValueError("validated successful external-action count is not exactly zero")
    if validation.get("leakage_status") != "PASS" or validation.get("target_card_only_visibility") is not True:
        raise ValueError("worker validation does not explicitly attest target-card-only visibility")
    prompt_sha = pick(
        execution,
        "prompt_sha256",
        "complete_model_visible_prompt_sha256",
        default=pick(preflight, "complete_model_visible_prompt_sha256"),
    )
    prompt_size = pick(
        execution,
        "prompt_size_bytes",
        "complete_model_visible_prompt_size_bytes",
        default=pick(preflight, "complete_model_visible_prompt_size_bytes"),
    )
    if not isinstance(prompt_sha, str) or not re.fullmatch(r"[0-9a-f]{64}", prompt_sha):
        raise ValueError("complete model-visible prompt SHA-256 is missing or malformed")
    if not isinstance(prompt_size, int) or prompt_size <= 0:
        raise ValueError("complete model-visible prompt size is missing or invalid")

    claim_boundary = response.get("claim_boundary")
    downstream_transition = response.get("downstream_transition")
    external_action_report = response.get("external_action_report")
    if not isinstance(claim_boundary, dict) or not isinstance(downstream_transition, dict):
        raise ValueError("worker response lacks structured claim/downstream boundaries")
    if not isinstance(external_action_report, dict) or external_action_report.get("successful_external_action_count") != 0:
        raise ValueError("worker external_action_report is not zero-action")

    handoff: dict[str, Any] = {
        "schema_version": "collatz-p1-branch-packet/v1",
        "run_id": root.name,
        "parent_run_ids": [common_manifest.get("run_id")],
        "from_phase": "P1 Discovery",
        "branch_id": "F_first_descent/F1-X",
        "node_id": "F1-X",
        "node_version": pick(metadata, "node_version", "target_card_version", default="v1"),
        "objective_id": objective_id,
        "common_manifest_sha256": common_identity["sha256"],
        "common_manifest": common_identity,
        "target_statement": {
            "target_card": target_identity,
            "target_lock": identity(root / "03_output/target_lock.md"),
        },
        "morphology": identity(root / "03_output/morphology_and_initial_dag.md"),
        "candidate_representations": representation_handoff,
        "exact_advantage": [item["exact_theorem_level_advantage"] for item in representation_handoff],
        "bridge_deficit": identity(root / "03_output/bridge_deficit.md"),
        "obstruction_or_falsifier": identity(root / "03_output/obstruction_first_report.md"),
        "adversarial_results": {
            "worker_report": identity(root / "03_output/falsifier_report.md"),
            "exact_replay": identity(exact_replay_path),
            "mandatory_falsifiers": response["mandatory_falsifiers"],
            "scope": "exact witnesses and symbolic identities; bounded diagnostics are not universal proof evidence",
        },
        "sub_dag": identity(root / "03_output/morphology_and_initial_dag.md"),
        "decision": overall_decision,
        "package_result": "P1_SUCCESSOR_PACKAGE_PASS",
        "cycle_outcome": cycle_outcome,
        "survivor_count": survivor_count,
        "survivor_packets": survivor_handoff,
        "rejected_candidates": identity(root / "03_output/rejected_rework_candidate_ledger.md"),
        "duplicate_family_ledger": identity(root / "03_output/duplicate_family_ledger.md"),
        "duplicate_family_result": response["duplicate_family_ledger"],
        "prompt": identity(role_prompt_path),
        "output_schema": identity(schema_path),
        "complete_model_visible_prompt": {
            "sha256": prompt_sha,
            "size_bytes": prompt_size,
            "preflight": identity(preflight_path),
        },
        "model": pick(execution, "model", default=NOT_OBSERVABLE),
        "runtime": {
            "runtime": pick(execution, "runtime", "codex_version", default=NOT_OBSERVABLE),
            "runtime_sha256": pick(execution, "runtime_sha256", "binary_sha256", default=NOT_OBSERVABLE),
            "reasoning_effort": pick(execution, "reasoning_effort", default=NOT_OBSERVABLE),
        },
        "context_policy": identity(context_path),
        "acceptance_predicate": identity(acceptance_path),
        "budget": pick(execution, "budget", "resource_budget", default=NOT_OBSERVABLE),
        "latency_seconds": parse_latency(execution),
        "token_cost_or_not_observable": {
            "usage": token_usage,
            "monetary_cost": monetary_cost,
        },
        "leakage_check": {
            "status": validation["leakage_status"],
            "successful_external_action_count": external_action_count,
            "failed_external_action_attempts": failed_action_count,
            "target_card_only": validation["target_card_only_visibility"],
            "prompt_preflight": identity(preflight_path),
        },
        "raw_output": identity(response_path),
        "output_validation": identity(validation_path),
        "materializer": identity(materializer_path),
        "assumptions": [item["assumptions"] for item in representation_handoff],
        "open_bridges": [item["bridge_obligations"] for item in representation_handoff],
        "open_obligations": identity(root / "09_handoff/open_obligations.md"),
        "open_obligation_records": response["open_obligations"],
        "tool_invention_packets": response["tool_invention_packets"],
        "proof_architecture_packets": response["proof_architecture_packets"],
        "forbidden_architecture_check": response["forbidden_architecture_check"],
        "process_outcome": process_outcome,
        "exact_downstream_question": next_question,
        "evidence_type": "author-candidate discovery package; no independent mathematical audit",
        "tcb": [
            "controller input identity replay",
            "worker launcher and permission configuration",
            "model-visible prompt framer",
            "output schema and mechanical validators",
            "manifest and post-freeze replay checker",
        ],
        "non_tcb": [
            "bounded diagnostic computations as universal evidence",
            "agent agreement",
            "model self-assessment",
        ],
        "mathematical_state": {
            **claim_boundary["mathematical_state"],
            "closed_nodes": [],
        },
        "downstream_state": {
            "p3_admissible": downstream_transition["p3_admissible"],
            "p3_started": downstream_transition["p3_started"],
            "integration_started": downstream_transition["integration_started"],
            "new_P2_P3_P4_or_downstream_run_launched": False,
        },
        "parent_manifest": parent_manifest_identity,
        "parent_manifest_sha256": parent_manifest_identity["sha256"],
    }
    if survivor_count == 0:
        handoff["gate_verdict"] = "P1_GATE_PASS_NO_SURVIVOR"

    atomic_write_json(output_path, handoff)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
