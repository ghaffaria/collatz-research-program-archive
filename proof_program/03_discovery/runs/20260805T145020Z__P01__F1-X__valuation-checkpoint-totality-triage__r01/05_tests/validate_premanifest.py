#!/usr/bin/env python3
"""Validate the complete mutable P1 successor package before manifesting."""

from __future__ import annotations

import argparse
import json
import os
import stat
import tempfile
from pathlib import Path
from typing import Any, Iterable


REQUIRED_SINGLE_FILES = [
    "00_input/run_id_collision_check.json",
    "00_input/controller_input_inventory.json",
    "00_input/successor_envelope_validation.json",
    "00_input/current_state_launch_assessment.json",
    "00_input/the_mind_identity_replay.json",
    "00_input/provenance_limitations.md",
    "00_input/downstream_run_inventory.json",
    "01_contract/discovery_contract.md",
    "01_contract/exact_acceptance_predicate.md",
    "01_contract/context_visibility_policy.md",
    "01_contract/leakage_policy.md",
    "01_contract/p1_output_schema.json",
    "01_contract/retry_and_materialization_contract.md",
    "02_source/materialize_worker_response.py",
    "02_source/build_handoff.py",
    "03_output/target_lock.md",
    "03_output/morphology_and_initial_dag.md",
    "03_output/obstruction_first_report.md",
    "03_output/representation_tournament.md",
    "03_output/duplicate_family_ledger.md",
    "03_output/rejected_rework_candidate_ledger.md",
    "03_output/bridge_deficit.md",
    "03_output/falsifier_report.md",
    "03_output/no_claim_inflation_checks.md",
    "03_output/calibrated_conclusion.md",
    "04_certificate/README.md",
    "05_tests/exact_falsifier_replay.py",
    "05_tests/exact_falsifier_replay.json",
    "05_tests/validate_worker_output.py",
    "05_tests/worker_output_validation.json",
    "05_tests/validate_premanifest.py",
    "05_tests/build_manifest.py",
    "05_tests/validate_frozen_manifest.py",
    "09_handoff/handoff.json",
    "09_handoff/open_obligations.md",
]

REQUIRED_ALTERNATIVES = [
    ("00_input/consumed_input_identity_ledger.json", "00_input/consumed_inputs_identity_ledger.json"),
    ("01_contract/worker_role_prompt.md", "01_contract/p1_role_prompt.md"),
    ("02_source/worker_response.json", "02_source/p1_agent_response.json"),
    ("06_logs/model_visible_prompt_preflight.json", "06_logs/prompt_preflight.json"),
    ("06_logs/worker_execution.json", "06_logs/p1_execution.json"),
    ("06_logs/worker_events.jsonl", "06_logs/p1_agent_events.jsonl"),
    ("06_logs/worker_stderr.log", "06_logs/p1_agent_stderr.log"),
    ("07_environment/worker_isolation_capability.json", "07_environment/isolation_capability_probe.json"),
    ("07_environment/runtime_probe.json", "07_environment/environment_probe.json"),
]

BRANCH_NAMES = {"F_first_descent", "E_failure_modes", "D_direct_or_new", "X_exploratory_nonroute"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_root", type=Path)
    parser.add_argument("output_json", nargs="?", type=Path)
    parser.add_argument("--independent-validation", type=Path)
    parser.add_argument("--claim-status-validation", type=Path)
    parser.add_argument("--isolation-capability", type=Path)
    parser.add_argument("--required-file", action="append", default=[])
    return parser.parse_args()


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def status_of(value: dict[str, Any]) -> Any:
    direct = value.get("status", value.get("result", value.get("overall")))
    if direct is not None:
        return direct
    for key in (
        "P1_SUCCESSOR_LAUNCH_AUTHORIZATION",
        "SUCCESSOR_ENVELOPE_IDENTITY",
        "WORKER_ZERO_READ_ISOLATION_CAPABILITY",
    ):
        if key in value:
            return value[key]
    return None


def first_existing(root: Path, alternatives: Iterable[str]) -> Path | None:
    for relative in alternatives:
        candidate = root / relative
        if candidate.is_file() and not candidate.is_symlink():
            return candidate
    return None


def packet_filename(packet: dict[str, Any]) -> str:
    return f"{packet['representation_id']}__{packet['version']}.md"


def atomic_write_json(path: Path, value: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() or path.is_symlink():
        info = path.lstat()
        if not stat.S_ISREG(info.st_mode) or stat.S_ISLNK(info.st_mode) or info.st_nlink != 1:
            raise ValueError(f"refusing to overwrite unsafe output path: {path}")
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


def main() -> int:
    args = parse_args()
    root = args.run_root.resolve(strict=True)
    output_path = (args.output_json or root / "05_tests/premanifest_validation.json").resolve()
    try:
        output_path.relative_to(root)
    except ValueError as exc:
        raise ValueError("premanifest report must be written inside the run") from exc

    errors: list[str] = []
    inspected_nodes = 0
    for path in root.rglob("*"):
        inspected_nodes += 1
        info = path.lstat()
        relative = path.relative_to(root).as_posix()
        if stat.S_ISLNK(info.st_mode):
            errors.append(f"symlink forbidden: {relative}")
        elif stat.S_ISREG(info.st_mode):
            if info.st_nlink != 1:
                errors.append(f"multi-linked regular file forbidden: {relative} (nlink={info.st_nlink})")
        elif stat.S_ISDIR(info.st_mode):
            pass
        else:
            errors.append(f"nonregular node forbidden: {relative}")

    if (root / "08_manifest/manifest.json").exists() or (root / "08_manifest/manifest.sha256").exists():
        errors.append("manifest or sidecar exists before premanifest validation")

    for path in root.rglob("*"):
        lowered = path.name.casefold()
        if "gate_candidate" in lowered or "gate-attestation" in lowered or "external_gate" in lowered:
            errors.append(f"P1 external gate artifact is forbidden: {path.relative_to(root)}")

    required_files = REQUIRED_SINGLE_FILES + list(args.required_file)
    for relative in required_files:
        path = root / relative
        if not path.is_file() or path.is_symlink() or path.stat().st_size == 0:
            errors.append(f"missing, empty, or non-regular required artifact: {relative}")
    resolved_alternatives: dict[str, str | None] = {}
    for alternatives in REQUIRED_ALTERNATIVES:
        selected = first_existing(root, alternatives)
        resolved_alternatives[" | ".join(alternatives)] = str(selected) if selected else None
        if selected is None or selected.stat().st_size == 0:
            errors.append(f"none of the required alternatives is present and non-empty: {alternatives}")

    source_names = {path.name.casefold() for path in (root / "02_source").glob("*") if path.is_file()}
    if not any("prompt" in name and ("build" in name or "frame" in name or "render" in name) for name in source_names):
        errors.append("no prompt framer/reconstructor source found")
    if not any("isolated" in name or "launch" in name for name in source_names):
        errors.append("no isolated launcher source found")

    response_path = first_existing(root, ("02_source/worker_response.json", "02_source/p1_agent_response.json"))
    if response_path is None:
        response: dict[str, Any] = {}
        errors.append("worker response is unavailable")
    else:
        response = read_json(response_path)
    representations = response.get("representation_packets", []) if isinstance(response, dict) else []
    survivors = response.get("survivor_packets", []) if isinstance(response, dict) else []
    if not isinstance(representations, list) or not 3 <= len(representations) <= 6:
        errors.append("worker response representation count is outside 3-6")
        representations = representations if isinstance(representations, list) else []
    if not isinstance(survivors, list) or not 0 <= len(survivors) <= 2:
        errors.append("worker response survivor count is outside 0-2")
        survivors = survivors if isinstance(survivors, list) else []

    expected_representation_files = {packet_filename(packet) for packet in representations if isinstance(packet, dict) and "representation_id" in packet and "version" in packet}
    representation_dir = root / "03_output/representation_packets"
    actual_representation_files = {path.name for path in representation_dir.iterdir() if path.is_file()} if representation_dir.is_dir() else set()
    if actual_representation_files != expected_representation_files:
        errors.append(
            f"representation packet exact-set mismatch; expected={sorted(expected_representation_files)}, actual={sorted(actual_representation_files)}"
        )

    expected_survivor_files = {packet_filename(packet) for packet in survivors if isinstance(packet, dict) and "representation_id" in packet and "version" in packet}
    survivor_dir = root / "03_output/survivor_packets"
    actual_survivor_files = {path.name for path in survivor_dir.iterdir() if path.is_file()} if survivor_dir.is_dir() else set()
    if actual_survivor_files != expected_survivor_files:
        errors.append(f"survivor packet exact-set mismatch; expected={sorted(expected_survivor_files)}, actual={sorted(actual_survivor_files)}")
    no_survivor_path = root / "03_output/no_survivor.md"
    if len(survivors) == 0 and (not no_survivor_path.is_file() or no_survivor_path.stat().st_size == 0):
        errors.append("zero-survivor result lacks 03_output/no_survivor.md")
    if len(survivors) > 0 and (no_survivor_path.exists() or no_survivor_path.is_symlink()):
        errors.append("nonzero-survivor result contains no_survivor.md")

    branch_dir = root / "03_output/branch_packets"
    actual_branch_files = {path.stem for path in branch_dir.glob("*.md") if path.is_file()} if branch_dir.is_dir() else set()
    if actual_branch_files != BRANCH_NAMES:
        errors.append(f"branch packet exact-set mismatch: {sorted(actual_branch_files)}")

    target_card_duplicates = [path for path in root.rglob("P1_SUCCESSOR_TARGET_CARD-v1.md") if path.is_file()]
    if target_card_duplicates:
        errors.append("target card was duplicated inside the P1 run")

    validation_paths = [
        root / "00_input/run_id_collision_check.json",
        root / "00_input/successor_envelope_validation.json",
        root / "00_input/current_state_launch_assessment.json",
        root / "00_input/the_mind_identity_replay.json",
        root / "00_input/downstream_run_inventory.json",
        root / "05_tests/exact_falsifier_replay.json",
        root / "05_tests/worker_output_validation.json",
    ]
    claim_status_path = args.claim_status_validation
    if claim_status_path is None:
        claim_status_path = first_existing(root, ("05_tests/claim_status_validation.json", "05_tests/no_claim_inflation_validation.json"))
    if claim_status_path is None:
        errors.append("claim/status validation report is missing")
    else:
        validation_paths.append(claim_status_path.resolve(strict=True))

    independent_path = args.independent_validation
    if independent_path is None:
        independent_path = first_existing(
            root,
            (
                "05_tests/independent_validation/validation_report.json",
                "05_tests/independent_validation/report.json",
                "05_tests/independent_validation.json",
            ),
        )
    if independent_path is None:
        errors.append("independent validation report is missing")
    else:
        validation_paths.append(independent_path.resolve(strict=True))

    isolation_path = args.isolation_capability
    if isolation_path is None:
        isolation_path = first_existing(root, ("07_environment/worker_isolation_capability.json", "07_environment/isolation_capability_probe.json"))
    if isolation_path is None:
        errors.append("worker isolation capability report is missing")
    else:
        validation_paths.append(isolation_path.resolve(strict=True))

    validation_results: dict[str, Any] = {}
    for path in validation_paths:
        if not path.is_file() or path.is_symlink():
            errors.append(f"validation report missing or unsafe: {path}")
            continue
        try:
            report = read_json(path)
        except json.JSONDecodeError as exc:
            errors.append(f"validation report is not JSON: {path}: {exc}")
            continue
        result = status_of(report) if isinstance(report, dict) else None
        validation_results[str(path)] = result
        if result not in {"PASS", "AUTHORIZED", "ADMISSIBLE"}:
            errors.append(f"non-PASS validation report: {path} -> {result!r}")
        if isinstance(report, dict):
            expected_control_values = {
                "P1_SUCCESSOR_LAUNCH_AUTHORIZATION": "AUTHORIZED",
                "SUCCESSOR_ENVELOPE_IDENTITY": "PASS",
                "WORKER_ZERO_READ_ISOLATION_CAPABILITY": "PASS",
            }
            for key, expected in expected_control_values.items():
                if key in report and report[key] != expected:
                    errors.append(f"control preflight mismatch in {path}: {key}={report[key]!r}")

    handoff_path = root / "09_handoff/handoff.json"
    if handoff_path.is_file():
        handoff = read_json(handoff_path)
        survivor_count = len(survivors)
        expected_outcome = ("no-survivor", "one-survivor", "two-survivors")[survivor_count] if survivor_count <= 2 else None
        if handoff.get("run_id") != root.name:
            errors.append("handoff run_id mismatch")
        if handoff.get("package_result") != "P1_SUCCESSOR_PACKAGE_PASS":
            errors.append("handoff package_result mismatch")
        if handoff.get("survivor_count") != survivor_count or handoff.get("cycle_outcome") != expected_outcome:
            errors.append("handoff survivor_count/cycle_outcome mismatch")
        if survivor_count == 0 and handoff.get("gate_verdict") != "P1_GATE_PASS_NO_SURVIVOR":
            errors.append("zero-survivor handoff lacks the existing P1_GATE_PASS_NO_SURVIVOR verdict")
        if survivor_count > 0 and "gate_verdict" in handoff:
            errors.append("survivor handoff invents a P1 gate verdict")
        mathematical_state = handoff.get("mathematical_state", {})
        expected_math = {"F1-X": "open", "F1": "open", "R": "open", "proof_candidate": "none", "root_release_gate": "FAIL", "closed_nodes": []}
        if mathematical_state != expected_math:
            errors.append("handoff mathematical state is not the fixed open state")
        downstream = handoff.get("downstream_state", {})
        if any(downstream.get(key) is not False for key in ("p3_admissible", "p3_started", "integration_started", "new_P2_P3_P4_or_downstream_run_launched")):
            errors.append("handoff claims a downstream admission or launch")

    certificate_path = root / "04_certificate/README.md"
    if certificate_path.is_file():
        certificate_text = certificate_path.read_text(encoding="utf-8").casefold()
        if "no certificate" not in certificate_text and "هیچ certificate" not in certificate_text and "گواهی تولید نشد" not in certificate_text:
            errors.append("certificate boundary does not explicitly declare no certificate")

    result = {
        "schema_version": "collatz-p1-successor-premanifest-validation/v1",
        "status": "PASS" if not errors else "FAIL",
        "errors": errors,
        "run_id": root.name,
        "inspected_node_count": inspected_nodes,
        "required_single_file_count": len(required_files),
        "resolved_required_alternatives": resolved_alternatives,
        "representation_count": len(representations),
        "survivor_count": len(survivors),
        "cycle_outcome": ("no-survivor", "one-survivor", "two-survivors")[len(survivors)] if len(survivors) <= 2 else None,
        "validation_results": validation_results,
        "symlink_count": sum("symlink forbidden" in error for error in errors),
        "hardlink_violation_count": sum("multi-linked" in error for error in errors),
        "nonregular_violation_count": sum("nonregular" in error for error in errors),
        "external_gate_artifact_count": sum("external gate artifact" in error for error in errors),
        "mathematical_verdict_issued": False,
        "ready_to_manifest": not errors,
    }
    atomic_write_json(output_path, result)
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
