#!/usr/bin/env python3
"""Read-only validator for the P0 successor input identity-refresh package."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import stat
import sys
import time
from datetime import datetime, timezone
from pathlib import Path


RUN_ID = "20260805T130911Z__P00__baseline__successor-input-identity-refresh__r03"
KNOWN_MUTABLE = {
    "00_governance/state/program_state.json",
    "00_governance/state/CURRENT_STATE.md",
    "00_governance/state/phase_registry.jsonl",
    "00_governance/state/branch_registry.jsonl",
}
EXPECTED_SNAPSHOT_BUNDLE = "bbb5d909146d7d60ed2f83d763e686767cacb4774f4cf96e140c15d5a0ebca7f"
EXPECTED_TARGET_SHA256 = "6f2f99679b1fdc3be27f40e80ddba5aa83cde6a05154831908c6beb53c90fdb0"
EXPECTED_MIND_TREE_SHA256 = "228589002b4efe62d75dfafa1a13c5d3a0cbbe2bd740b7815b3f7a457c55fa13"
EXPECTED_P1_RUN = "20260805T084552Z__P01__F1-X__mechanism-triage__r01"
EXPECTED_P2_RUN = "20260805T084553Z__P02__F1-X__multidisciplinary-triage__r01"
EXPECTED_P1_MANIFEST = "806533bff06b3db95048870d0c6f06da44f394cd1020b3f0e77bc1349f7607ae"
EXPECTED_P2_MANIFEST = "2cecbf38e00ee5ade17085fce2bcbf38199afe92d24ecc3829f2a7cfc2ff3623"
EXPECTED_P0_MANIFEST = "e4fcfd4e7b0ef8a90a8aae151c718c220e3425b6f0f20f1dbed8cf961486b81f"
EXPECTED_P0_GATE = "fb161fe3252e38d68e84143a813d7a02222ceb4332537173af741c225eb9705d"
EXPECTED_P0_COMMON_BRIEF = "831bd9a2efe1d545376d46a598297f1b0bc8009ca7b69c5327f443c0bb648762"
EXPECTED_P0_COMMON_INPUT = "87c0354d2cbe8d6ef4b313da300c0caba3caed1d7a959762d8634f3a1247aec1"
EXPECTED_P1_HANDOFF = "85ae073caf52666da1fa30db0de97daa469e50594a6feb207bd9ab34eb14660f"
EXPECTED_P2_HANDOFF = "c5a39c7a4279c20cae06b76b3ee6e1d00bb32373a458957faf54d7bfa8d4485b"
EXPECTED_P2_S02_SHA256 = "78aea4e7436ef7a702cef5c1aa3b0755163056339fc5ef8381a821c0f3f28238"
EXPECTED_P2_OPEN_OBLIGATIONS = "6011cfdf261152ecc745b35af925771eaea307d87781ac2172f158407531cbed"
EXPECTED_P2_P3_PROPOSAL = "7a418f4dfe0432c613433a042d01915f89a54ab494780952822aeee03e524752"
FORBIDDEN_NODE_NAMES = {".DS_Store", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", ".venv", "venv", "node_modules"}
FORBIDDEN_SUFFIXES = {".pyc", ".pyo", ".swp", ".swo", ".tmp", ".temp", "~"}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def file_identity(path: Path) -> dict[str, object]:
    info = path.stat()
    return {
        "absolute_path": str(path.resolve()),
        "size_bytes": info.st_size,
        "sha256": sha256(path),
        "mode_octal": format(stat.S_IMODE(info.st_mode), "04o"),
        "hardlink_count": info.st_nlink,
        "writable_mode_bits": bool(stat.S_IMODE(info.st_mode) & 0o222),
    }


def parse_jsonl(path: Path) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for line_number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip():
            raise ValueError(f"blank JSONL record at line {line_number}")
        value = json.loads(raw)
        if not isinstance(value, dict):
            raise ValueError(f"non-object JSONL record at line {line_number}")
        rows.append(value)
    return rows


def bundle_digest(records: list[dict[str, object]]) -> str:
    payload = b"".join(
        (
            f"{record['relative_source_path']}\0{record['size_bytes']}\0"
            f"{record['sha256']}\n"
        ).encode("utf-8")
        for record in sorted(records, key=lambda item: str(item["relative_source_path"]))
    )
    return hashlib.sha256(payload).hexdigest()


def record_core(record: dict[str, object]) -> tuple[object, object, object, object, object]:
    return (
        record.get("artifact_id"),
        record.get("absolute_path"),
        record.get("size_bytes"),
        record.get("sha256"),
        record.get("scope"),
    )


def replay_sidecar(sidecar_path: Path, target_path: Path) -> tuple[dict[str, object], list[str]]:
    errors: list[str] = []
    expected = f"{sha256(target_path)}  {target_path.name}"
    try:
        observed = sidecar_path.read_text(encoding="utf-8").strip()
    except Exception as exc:  # noqa: BLE001
        return {"sidecar": str(sidecar_path), "target": str(target_path)}, [f"sidecar read failure: {exc}"]
    if observed != expected:
        errors.append("sidecar content mismatch")
    return {
        "sidecar": file_identity(sidecar_path),
        "target": file_identity(target_path),
        "expected_line": expected,
        "observed_line": observed,
        "result": "PASS" if not errors else "FAIL",
    }, errors


def recompute_snapshot_semantics(snapshot_dir: Path) -> tuple[dict[str, object], list[str]]:
    errors: list[str] = []
    try:
        program_state = json.loads((snapshot_dir / "program_state.json").read_text(encoding="utf-8"))
        if not isinstance(program_state, dict):
            raise ValueError("program_state is not an object")
    except Exception as exc:  # noqa: BLE001
        program_state = {}
        errors.append(f"program_state parse failure: {exc}")
    try:
        phase_rows = parse_jsonl(snapshot_dir / "phase_registry.jsonl")
    except Exception as exc:  # noqa: BLE001
        phase_rows = []
        errors.append(f"phase registry parse failure: {exc}")
    try:
        branch_rows = parse_jsonl(snapshot_dir / "branch_registry.jsonl")
    except Exception as exc:  # noqa: BLE001
        branch_rows = []
        errors.append(f"branch registry parse failure: {exc}")
    try:
        current_state = (snapshot_dir / "CURRENT_STATE.md").read_text(encoding="utf-8")
    except Exception as exc:  # noqa: BLE001
        current_state = ""
        errors.append(f"CURRENT_STATE read failure: {exc}")

    p1 = program_state.get("p1_result", {}) if isinstance(program_state, dict) else {}
    p2 = program_state.get("p2_result", {}) if isinstance(program_state, dict) else {}
    semantic_checks = {
        "program_state_schema": program_state.get("schema_version") == "collatz-proof-program-state/v1",
        "program_state_p1_identity": p1.get("run_id") == EXPECTED_P1_RUN and p1.get("manifest_sha256") == EXPECTED_P1_MANIFEST,
        "program_state_p1_zero_survivor": p1.get("survivor_count") == 0 and p1.get("gate_verdict") == "P1_GATE_PASS_NO_SURVIVOR",
        "program_state_p2_identity": p2.get("run_id") == EXPECTED_P2_RUN and p2.get("manifest_sha256") == EXPECTED_P2_MANIFEST,
        "program_state_p2_audit": p2.get("gate_verdict") == "P2_GATE_PASS_SEALED_AUDITED" and p2.get("independent_audit_verdict") == "PASS_WITH_LIMITATIONS",
        "program_state_p3_blocked": program_state.get("p3_admissible") is False and program_state.get("p3_started") is False,
        "program_state_math_open": program_state.get("root_state") == "open" and program_state.get("proof_candidate") == "none" and program_state.get("root_release_gate") == "FAIL",
        "program_state_explicit_successor_route": "await a new explicit instruction for a versioned discovery cycle" in str(program_state.get("next_action", "")),
        "current_state_structure": current_state.startswith("# وضعیت جاری برنامه") and "| مورد | وضعیت |" in current_state,
        "current_state_p1_identity": EXPECTED_P1_RUN in current_state and EXPECTED_P1_MANIFEST in current_state,
        "current_state_p2_identity": EXPECTED_P2_RUN in current_state and EXPECTED_P2_MANIFEST in current_state,
        "current_state_math_open": all(marker in current_state for marker in ("`F1-X`", "`open`", "`FAIL`", "هیچ node ریاضی closed نیست")),
        "phase_registry_p1_sealed": any(row.get("phase_id") == "P1" and row.get("run_id") == EXPECTED_P1_RUN and row.get("to_state") == "complete-sealed-no-survivor" for row in phase_rows),
        "phase_registry_p2_sealed": any(row.get("phase_id") == "P2" and row.get("run_id") == EXPECTED_P2_RUN and row.get("to_state") == "complete-sealed-audited" for row in phase_rows),
        "phase_registry_p3_blocked": any(row.get("phase_id") == "P3" and row.get("event_type") == "dependency-not-admissible" and row.get("to_state") == "blocked" for row in phase_rows),
        "branch_registry_f1x_open": any(row.get("branch_id") == "F_first_descent" and row.get("state") == "open" and "F1-X-7-11-15" in row.get("refined_cut", []) for row in branch_rows),
    }
    errors.extend(f"semantic predicate failed: {name}" for name, passed in semantic_checks.items() if not passed)
    return {
        "checks": semantic_checks,
        "phase_registry_records": len(phase_rows),
        "branch_registry_records": len(branch_rows),
        "result": "PASS" if not errors else "FAIL",
    }, errors


def add_check(checks: list[dict[str, object]], name: str, errors: list[str], evidence: object) -> None:
    checks.append(
        {
            "name": name,
            "status": "PASS" if not errors else "FAIL",
            "errors": errors,
            "evidence": evidence,
        }
    )


def validate_record(record: dict[str, object]) -> tuple[dict[str, object], list[str]]:
    errors: list[str] = []
    path = Path(str(record["absolute_path"]))
    if not path.is_file() or path.is_symlink():
        return {"absolute_path": str(path), "result": "FAIL"}, ["missing, nonregular, or symlink"]
    current = file_identity(path)
    if current["size_bytes"] != record["size_bytes"]:
        errors.append("size mismatch")
    if current["sha256"] != record["sha256"]:
        errors.append("SHA-256 mismatch")
    if current["hardlink_count"] != 1:
        errors.append("hardlink count is not one")
    return {
        "artifact_id": record.get("artifact_id"),
        "absolute_path": str(path.resolve()),
        "declared_size_bytes": record["size_bytes"],
        "actual_size_bytes": current["size_bytes"],
        "declared_sha256": record["sha256"],
        "actual_sha256": current["sha256"],
        "mode_octal": current["mode_octal"],
        "writable_mode_bits": current["writable_mode_bits"],
        "result": "PASS" if not errors else "FAIL",
    }, errors


def validate_package(run_root: Path, require_frozen: bool = True, strict_hygiene: bool = False) -> tuple[dict[str, object], list[str]]:
    errors: list[str] = []
    manifest_path = run_root / "08_manifest/manifest.json"
    sidecar_path = run_root / "08_manifest/manifest.sha256"
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        return {"run_path": str(run_root), "result": "FAIL"}, [f"manifest parse failure: {exc}"]
    manifest_sha = sha256(manifest_path)
    if sidecar_path.read_text(encoding="utf-8").strip() != f"{manifest_sha}  manifest.json":
        errors.append("manifest sidecar mismatch")
    entries = manifest.get("entries", [])
    paths = [entry.get("path") for entry in entries]
    if manifest.get("schema_version") != "collatz-phase-run-manifest/v1":
        errors.append("manifest schema mismatch")
    if manifest.get("run_id") != run_root.name:
        errors.append("manifest run_id does not match directory")
    if manifest.get("canonical_run_path") != str(run_root.resolve()):
        errors.append("manifest canonical_run_path mismatch")
    if manifest.get("hash_algorithm") != "SHA-256" or manifest.get("path_basis") != "relative to canonical_run_path":
        errors.append("manifest hash/path basis mismatch")
    for entry in entries:
        relative = str(entry.get("path", ""))
        if set(entry) != {"path", "size_bytes", "sha256", "scope"}:
            errors.append(f"manifest entry field mismatch: {relative}")
        candidate = Path(relative)
        if not relative or candidate.is_absolute() or ".." in candidate.parts or "." in candidate.parts:
            errors.append(f"unsafe manifest path: {relative}")
        if not isinstance(entry.get("size_bytes"), int) or int(entry.get("size_bytes", -1)) < 0:
            errors.append(f"invalid manifest size: {relative}")
        digest = entry.get("sha256")
        if not isinstance(digest, str) or len(digest) != 64 or any(char not in "0123456789abcdef" for char in digest):
            errors.append(f"invalid manifest digest: {relative}")
    if paths != sorted(paths) or len(paths) != len(set(paths)):
        errors.append("manifest entries are unsorted or duplicated")
    entry_failures: list[dict[str, object]] = []
    for entry in entries:
        path = run_root / str(entry["path"])
        if not path.is_file() or path.is_symlink():
            entry_failures.append({"path": entry["path"], "error": "missing/nonregular/symlink"})
            continue
        current = file_identity(path)
        item_errors = []
        if current["size_bytes"] != entry["size_bytes"]:
            item_errors.append("size")
        if current["sha256"] != entry["sha256"]:
            item_errors.append("sha256")
        if current["hardlink_count"] != 1:
            item_errors.append("hardlink")
        if item_errors:
            entry_failures.append({"path": entry["path"], "errors": item_errors})
    if entry_failures:
        errors.append("manifest entry replay failure")
    actual_regular = {
        str(path.relative_to(run_root))
        for path in run_root.rglob("*")
        if path.is_file() and not path.is_symlink()
    }
    expected_regular = set(paths) | {"08_manifest/manifest.json", "08_manifest/manifest.sha256"}
    if actual_regular != expected_regular:
        errors.append("exact file set mismatch")
    if manifest.get("file_count") != len(entries):
        errors.append("manifest file_count mismatch")
    if manifest.get("total_size_bytes") != sum(entry["size_bytes"] for entry in entries):
        errors.append("manifest total_size_bytes mismatch")
    symlinks = [str(path.relative_to(run_root)) for path in run_root.rglob("*") if path.is_symlink()]
    hardlinks = [
        str(path.relative_to(run_root))
        for path in run_root.rglob("*")
        if path.is_file() and not path.is_symlink() and path.stat().st_nlink != 1
    ]
    writable_nodes = [
        str(path.relative_to(run_root))
        for path in [run_root, *run_root.rglob("*")]
        if path.exists() and stat.S_IMODE(path.lstat().st_mode) & 0o222
    ]
    nonregular_nodes = [
        str(path.relative_to(run_root))
        for path in run_root.rglob("*")
        if not path.is_symlink() and not (path.is_file() or path.is_dir())
    ]
    forbidden_nodes = [
        str(path.relative_to(run_root))
        for path in run_root.rglob("*")
        if path.name in FORBIDDEN_NODE_NAMES or any(path.name.endswith(suffix) for suffix in FORBIDDEN_SUFFIXES)
    ]
    opaque_binary_files = [
        str(path.relative_to(run_root))
        for path in run_root.rglob("*")
        if path.is_file() and not path.is_symlink() and b"\x00" in path.read_bytes()[:8192]
    ]
    if symlinks:
        errors.append("symlink present")
    if hardlinks:
        errors.append("hardlink present")
    if nonregular_nodes:
        errors.append("nonregular node present")
    if require_frozen and writable_nodes:
        errors.append("write mode bits present")
    if strict_hygiene:
        exclusion_paths = {item.get("path") for item in manifest.get("explicit_exclusions", []) if isinstance(item, dict)}
        if exclusion_paths != {"08_manifest/manifest.json", "08_manifest/manifest.sha256"}:
            errors.append("manifest explicit exclusions mismatch")
        hygiene = manifest.get("forbidden_content_attestation", {})
        expected_hygiene = {
            "scan_performed": True,
            "cache_or_build_nodes": [],
            "nonregular_nodes": [],
            "opaque_binary_files": [],
            "symlinks_in_run": [],
            "hardlinks_in_run": [],
            "new_P1_P2_P3_P4_or_downstream_outputs_in_entries": False,
            "proof_generator_solver_lean_certificate_audit_or_readiness_outputs_in_entries": False,
        }
        if hygiene != expected_hygiene:
            errors.append("manifest hygiene attestation is not scan-derived or clean")
        if forbidden_nodes:
            errors.append("cache/temp/build node present")
        if opaque_binary_files:
            errors.append("unidentified binary file present")
    result = {
        "run_id": manifest.get("run_id"),
        "run_path": str(run_root.resolve()),
        "manifest": file_identity(manifest_path),
        "manifest_sidecar": file_identity(sidecar_path),
        "manifest_entries": len(entries),
        "actual_regular_files": len(actual_regular),
        "expected_regular_files": len(expected_regular),
        "exact_file_set": actual_regular == expected_regular,
        "entry_failures": entry_failures,
        "symlinks": symlinks,
        "hardlinks": hardlinks,
        "writable_nodes": writable_nodes,
        "nonregular_nodes": nonregular_nodes,
        "forbidden_nodes": forbidden_nodes,
        "opaque_binary_files": opaque_binary_files,
        "result": "PASS" if not errors else "FAIL",
    }
    return result, errors


def canonical_tree(root: Path) -> tuple[dict[str, object], list[str]]:
    errors: list[str] = []
    files: list[dict[str, object]] = []
    rows: list[bytes] = []
    for path in sorted(root.rglob("*"), key=lambda item: item.relative_to(root).as_posix()):
        relative = path.relative_to(root).as_posix()
        if path.is_symlink():
            errors.append(f"symlink: {relative}")
            continue
        if not path.is_file():
            continue
        current = file_identity(path)
        if current["hardlink_count"] != 1:
            errors.append(f"hardlink: {relative}")
        files.append(
            {
                "relative_path": relative,
                "size_bytes": current["size_bytes"],
                "sha256": current["sha256"],
            }
        )
        rows.append(f"{current['sha256']}  {current['size_bytes']}  {relative}\n".encode("utf-8"))
    return {
        "absolute_path": str(root.resolve()),
        "file_count": len(files),
        "total_size_bytes": sum(int(item["size_bytes"]) for item in files),
        "tree_sha256": hashlib.sha256(b"".join(rows)).hexdigest(),
        "files": files,
    }, errors


def downstream_inventory(proof_root: Path) -> dict[str, list[str]]:
    mapping = {
        "P1": "03_discovery/runs",
        "P2": "04_multidisciplinary/runs",
        "P3": "05_interdisciplinary/runs",
        "P4": "06_obligations/runs",
        "P5": "07_compilation_runs/runs",
        "P6": "08_verification_runs/runs",
        "P7": "09_audits/runs",
        "P8": "10_readiness/runs",
        "P9": "11_iteration_cycles/runs",
    }
    result: dict[str, list[str]] = {}
    for phase, relative in mapping.items():
        directory = proof_root / relative
        result[phase] = sorted(path.name for path in directory.iterdir() if path.is_dir()) if directory.is_dir() else []
    return result


def run_validation(run_root: Path, prefreeze: bool) -> dict[str, object]:
    started = time.perf_counter()
    started_at = utc_now()
    proof_root = run_root.parents[2]
    checks: list[dict[str, object]] = []

    contract_path = run_root / "01_contract/detached_validation_contract.json"
    contract = json.loads(contract_path.read_text(encoding="utf-8"))
    contract_errors = []
    if contract.get("run_id") != RUN_ID:
        contract_errors.append("run_id mismatch")
    if contract.get("desired_verdict_supplied") is not False:
        contract_errors.append("desired verdict supplied")
    expected_verdicts = {
        "P0_REFRESH_PASS",
        "P0_REFRESH_NO_GO_GOVERNANCE",
        "P0_REFRESH_NO_GO_UNEXPECTED_PREDECESSOR_REPLAY",
        "P0_REFRESH_NO_GO_INPUT_IDENTITY",
        "P0_REFRESH_NO_GO_STATE_SNAPSHOT_RACE",
        "P0_REFRESH_NO_GO_DETACHED_VALIDATION_CAPABILITY",
        "P0_REFRESH_NO_GO_DETACHED_VALIDATION",
    }
    if set(contract.get("allowed_verdicts", [])) != expected_verdicts:
        contract_errors.append("verdict vocabulary mismatch")
    if contract.get("required_predecessor_recursive_result") != "42/46 PASS" or contract.get("required_unexpected_mismatches") != 0:
        contract_errors.append("predecessor acceptance values mismatch")
    if (contract.get("required_predecessor_target_count"), contract.get("required_predecessor_failure_count"), contract.get("required_predecessor_unique_path_count")) != (46, 4, 46):
        contract_errors.append("predecessor count acceptance values mismatch")
    if contract.get("required_snapshot_bundle_sha256") != EXPECTED_SNAPSHOT_BUNDLE:
        contract_errors.append("snapshot bundle acceptance value mismatch")
    if contract.get("required_p0_refresh_authorization") != "AUTHORIZED" or contract.get("required_transition_classification") != "ADMISSIBLE":
        contract_errors.append("authorization acceptance values mismatch")
    target_contract = contract.get("required_target_card", {})
    if target_contract != {
        "relative_path": "03_output/P1_SUCCESSOR_TARGET_CARD-v1.md",
        "size_bytes": 3294,
        "sha256": EXPECTED_TARGET_SHA256,
        "source_p2_s02_sha256": EXPECTED_P2_S02_SHA256,
    }:
        contract_errors.append("target-card acceptance values mismatch")
    if contract.get("required_the_mind_tree_sha256") != EXPECTED_MIND_TREE_SHA256:
        contract_errors.append("The Mind acceptance value mismatch")
    if contract.get("required_math_state") != {"F1-X": "open", "F1": "open", "R": "open", "proof_candidate": "none", "root_release_gate": "FAIL"}:
        contract_errors.append("mathematical-state acceptance values mismatch")
    if contract.get("required_phase_nonlaunch") != {"p1_launch_started": False, "statement": "No new P1, P2, P3, P4, or downstream run was launched by this task."}:
        contract_errors.append("nonlaunch acceptance values mismatch")
    required_check_names = {
        "detached_validation_contract",
        "governance_source_identity_and_authorization",
        "predecessor_package_and_historical_recursive_replay",
        "explicit_frozen_upstream_packages",
        "predecessor_common_inputs",
        "coherent_immutable_state_snapshot",
        "recursive_successor_replay_critical_inputs",
        "deterministic_target_card_and_provenance",
        "the_mind_tree_identity",
        "transition_authorization_and_no_launch",
        "detached_validation_capability",
        "no_downstream_launch",
        "unchanged_mathematical_status",
        "final_manifest_sidecar_exact_set_freeze_and_handoff",
    }
    if set(contract.get("required_checks", [])) != required_check_names:
        contract_errors.append("required check inventory mismatch")
    checker_process = contract.get("checker_process", {})
    if checker_process != {
        "fresh_agent_context": True,
        "frozen_run_access": "read-only",
        "sandbox_profile": "01_contract/detached_readonly.sb",
        "network_authorization": "none",
        "file_write_authorization": "none",
        "bytecode_write": False,
    }:
        contract_errors.append("checker process boundary mismatch")
    required_outputs = {
        "raw checker report",
        "contract hash",
        "checker identity and hash",
        "literal command",
        "runtime",
        "successor input-manifest identity",
        "manifest and sidecar replay",
        "external gate attestation and sidecar",
        "post-composition frozen-run and gate-sidecar replay",
    }
    if set(contract.get("output_requirements", [])) != required_outputs:
        contract_errors.append("detached output requirement mismatch")
    external_contract_path = run_root / str(contract.get("external_attestation_contract", ""))
    try:
        external_contract = json.loads(external_contract_path.read_text(encoding="utf-8"))
        if external_contract.get("schema_version") != "collatz-p0-refresh-external-gate-contract/v1" or external_contract.get("run_id") != RUN_ID:
            contract_errors.append("external attestation contract mismatch")
    except Exception as exc:  # noqa: BLE001
        external_contract = {}
        contract_errors.append(f"external attestation contract parse failure: {exc}")
    add_check(checks, "detached_validation_contract", contract_errors, {"contract": file_identity(contract_path), "external_attestation_contract": file_identity(external_contract_path) if external_contract_path.is_file() else None, "desired_verdict_supplied": contract.get("desired_verdict_supplied")})

    source_identity_path = run_root / "00_input/source_identity_replay.json"
    source_identity = json.loads(source_identity_path.read_text(encoding="utf-8"))
    source_errors: list[str] = []
    if source_identity.get("result") != "PASS" or source_identity.get("read_complete") is not True or source_identity.get("read_mode") != "hard read-only before any successor run mutation":
        source_errors.append("source reconnaissance status mismatch")
    source_records = [*source_identity.get("governance_files", []), source_identity.get("authoritative_handoff_schema", {}), source_identity.get("active_claim_status_policy", {})]
    source_paths: list[str] = []
    source_results: list[dict[str, object]] = []
    for record in source_records:
        if not record.get("absolute_path"):
            source_errors.append("empty source identity record")
            continue
        source_paths.append(str(record["absolute_path"]))
        result, errors = validate_record(record)
        source_results.append(result)
        source_errors.extend(f"{record['absolute_path']}: {error}" for error in errors)
    if len(source_paths) != len(set(source_paths)):
        source_errors.append("duplicate governance source path")
    required_governance_hashes = {
        "README.md": "6778db2ba53c03ef923db7839b62db53e9fb93e1055b953e524a8d19a89b3d0b",
        "NEW_CHAT_MASTER_PROMPT_FA.md": "f2290309e3d33bfade8f4d7ed82d7cbc989fb391cd812906e6138cae97e9736c",
        "ROADMAP.md": "fb6b724dfd857a458e69e2019a9d0c4c306edb33430d93030f278ad0421627f7",
        "RUN_PROTOCOL.md": "bb0c32777664187e4e65583b1d054a0671753d92a0bcb1eb71848906586aafa0",
        "ARTIFACT_ROUTING.md": "17e7f617dcb7de0b4b0e6f92b3f388c9805d07e31ebd0385455e1c4e8f0fd64c",
        "PROJECT_TREE.md": "35392e2e253d194dd1a85688f456b7abbe695f1d320ead5b901497886ee5c262",
        "SOURCE_REGISTRY.md": "00b796ac57cd1e21aeb96a6c781be208f9e76921d8b596db31f1a636878fb1f5",
    }
    by_basename = {Path(path).name: record for path, record in ((str(item.get("absolute_path", "")), item) for item in source_identity.get("governance_files", []))}
    for basename, expected_sha in required_governance_hashes.items():
        if by_basename.get(basename, {}).get("sha256") != expected_sha:
            source_errors.append(f"governance authority identity mismatch: {basename}")
    routing_text = Path(by_basename["ARTIFACT_ROUTING.md"]["absolute_path"]).read_text(encoding="utf-8")
    protocol_text = Path(by_basename["RUN_PROTOCOL.md"]["absolute_path"]).read_text(encoding="utf-8")
    schema_text = Path(source_identity["authoritative_handoff_schema"]["absolute_path"]).read_text(encoding="utf-8")
    if "repair همیشه node/run version تازه می‌سازد" not in routing_text or "02_phase_0_baseline/runs/<run-id>/" not in routing_text:
        source_errors.append("P0 fresh-run/routing authority marker missing")
    if "package frozen را درجا اصلاح نکن" not in protocol_text or "فقط پس از gate، با جایگزینی atomic" not in protocol_text:
        source_errors.append("freeze/state-transition authority marker missing")
    if "Common P0 → P1/P2 envelope" not in schema_text or '"schema_version": "collatz-common-input/v1"' not in schema_text:
        source_errors.append("authoritative common-envelope marker missing")
    add_check(checks, "governance_source_identity_and_authorization", source_errors, {"source_identity": file_identity(source_identity_path), "records_passed": sum(item.get("result") == "PASS" for item in source_results), "records_total": len(source_results), "derived_p0_refresh_authorization": "AUTHORIZED" if not source_errors else "NOT_AUTHORIZED"})

    predecessor_path = run_root / "00_input/predecessor_replay_classification.json"
    predecessor = json.loads(predecessor_path.read_text(encoding="utf-8"))
    predecessor_errors = []
    required_values = {
        "PREDECESSOR_PACKAGE_IDENTITY": "PASS",
        "PREDECESSOR_LEDGER_FILE_IDENTITY": "PASS",
        "PREDECESSOR_RECURSIVE_REPLAY": "42/46 PASS",
        "KNOWN_MUTABLE_REFERENCE_DRIFT": 4,
        "UNEXPECTED_MISMATCHES": 0,
        "REPAIR_SCOPE_ACCEPTED": True,
    }
    for key, value in required_values.items():
        if predecessor.get(key) != value:
            predecessor_errors.append(f"{key} mismatch")
    if set(predecessor.get("observed_failure_set", [])) != KNOWN_MUTABLE:
        predecessor_errors.append("failure set mismatch")
    old_ledger = Path(predecessor["historical_ledger"]["absolute_path"])
    if file_identity(old_ledger)["size_bytes"] != 11425 or sha256(old_ledger) != "91059e0b6dca9a2a12bed5d60d4c3ebef2e612ef5ee1457248e4f45b0b2a1ee2":
        predecessor_errors.append("historical ledger identity mismatch")
    replayed_failures: list[str] = []
    replayed_pass = 0
    replay_errors = []
    ledger_lines = old_ledger.read_text(encoding="utf-8").splitlines()
    ledger_paths: list[str] = []
    classification_by_line = {int(item["line_number"]): item for item in predecessor.get("records", [])}
    for line_number, raw in enumerate(ledger_lines, 1):
        expected_sha, absolute_path = raw.split("  ", 1)
        ledger_paths.append(absolute_path)
        path = Path(absolute_path)
        if not path.is_file() or path.is_symlink():
            replay_errors.append(f"missing/nonregular/symlink: {absolute_path}")
            continue
        if path.stat().st_nlink != 1:
            replay_errors.append(f"hardlink: {absolute_path}")
            continue
        current_sha = sha256(path)
        recorded = classification_by_line.get(line_number)
        if recorded is None or recorded.get("absolute_path") != absolute_path or recorded.get("expected_sha256") != expected_sha:
            replay_errors.append(f"classification cross-binding mismatch at line {line_number}")
        elif recorded.get("observed_sha256") != current_sha or recorded.get("observed_size_bytes") != path.stat().st_size:
            replay_errors.append(f"classification observed identity mismatch at line {line_number}")
        if current_sha == expected_sha:
            replayed_pass += 1
        else:
            replayed_failures.append(str(path.relative_to(proof_root)) if proof_root in path.parents else absolute_path)
    if len(ledger_lines) != 46 or len(ledger_paths) != len(set(ledger_paths)) or len(classification_by_line) != 46:
        predecessor_errors.append("historical ledger target/unique/classification count mismatch")
    if replayed_pass != 42 or len(replayed_failures) != 4 or set(replayed_failures) != KNOWN_MUTABLE or replay_errors:
        predecessor_errors.append("independent historical recursive replay mismatch")
    p0_run = Path(predecessor["predecessor_package"]["run_path"])
    p0_replay, p0_errors = validate_package(p0_run, require_frozen=True)
    predecessor_errors.extend(f"P0 package: {item}" for item in p0_errors)
    add_check(
        checks,
        "predecessor_package_and_historical_recursive_replay",
        predecessor_errors,
        {
            "classification": file_identity(predecessor_path),
            "package": p0_replay,
            "recursive_replay": f"{replayed_pass}/{replayed_pass + len(replayed_failures)} PASS",
            "target_count": len(ledger_lines),
            "unique_path_count": len(set(ledger_paths)),
            "failure_count": len(replayed_failures),
            "failure_set": sorted(replayed_failures),
            "unexpected_mismatches": 0 if set(replayed_failures) == KNOWN_MUTABLE and not replay_errors else 1,
        },
    )

    upstream_path = run_root / "00_input/upstream_identity_replay.json"
    upstream = json.loads(upstream_path.read_text(encoding="utf-8"))
    upstream_errors = []
    for key, expected in {
        "EXPLICIT_FROZEN_INPUTS": "PASS",
        "COMMON_INPUTS": "29/29 PASS",
        "PREDECESSOR_PACKAGE_MANIFESTS": "PASS",
        "PREDECESSOR_RECURSIVE_REPLAY": "42/46 PASS",
        "KNOWN_REPAIR_SCOPE": "exact four mutable paths",
        "UNEXPECTED_MISMATCHES": 0,
        "result": "PASS",
    }.items():
        if upstream.get(key) != expected:
            upstream_errors.append(f"{key} mismatch")
    package_details = {}
    for phase in ("P0", "P1", "P2"):
        package_root = Path(upstream["packages"][phase]["run_path"])
        detail, errors = validate_package(package_root, require_frozen=True)
        package_details[phase] = detail
        upstream_errors.extend(f"{phase}: {item}" for item in errors)
    if package_details["P0"].get("manifest", {}).get("sha256") != EXPECTED_P0_MANIFEST or package_details["P1"].get("manifest", {}).get("sha256") != EXPECTED_P1_MANIFEST or package_details["P2"].get("manifest", {}).get("sha256") != EXPECTED_P2_MANIFEST:
        upstream_errors.append("predecessor manifest authority hash mismatch")
    p3_state = upstream.get("P3_registered_state", {})
    if p3_state != {
        "admissible_for_P3_integration": False,
        "P3_started": False,
        "integration_started": False,
        "status": "NO_ADMISSIBLE_P3_INTEGRATION_INPUT",
    }:
        upstream_errors.append("P3 registered state mismatch")
    explicit_record_results: dict[str, dict[str, object]] = {}
    for group_name in ("predecessor_handoffs_and_gate", "P2_sidecars_and_seals", "controller_only_target_provenance"):
        for artifact_name, record in upstream.get(group_name, {}).items():
            result, errors = validate_record(record)
            explicit_record_results[f"{group_name}.{artifact_name}"] = result
            upstream_errors.extend(f"{group_name}.{artifact_name}: {error}" for error in errors)
    p0_gate_record = upstream["predecessor_handoffs_and_gate"]["P0_gate"]
    p0_gate_sidecar_record = upstream["predecessor_handoffs_and_gate"]["P0_gate_sidecar"]
    p0_gate_sidecar_replay, errors = replay_sidecar(Path(p0_gate_sidecar_record["absolute_path"]), Path(p0_gate_record["absolute_path"]))
    upstream_errors.extend(f"P0 gate sidecar: {error}" for error in errors)
    p0_gate_json = json.loads(Path(p0_gate_record["absolute_path"]).read_text(encoding="utf-8"))
    if p0_gate_record.get("sha256") != EXPECTED_P0_GATE:
        upstream_errors.append("P0 gate authority hash mismatch")
    if p0_gate_json.get("decision", {}).get("value") != "GO_DISCOVERY" or p0_gate_json.get("decision", {}).get("all_gates_pass") is not True:
        upstream_errors.append("P0 detached gate semantic mismatch")

    p1_handoff_path = Path(upstream["predecessor_handoffs_and_gate"]["P1_handoff"]["absolute_path"])
    p2_handoff_path = Path(upstream["predecessor_handoffs_and_gate"]["P2_handoff"]["absolute_path"])
    p1_handoff = json.loads(p1_handoff_path.read_text(encoding="utf-8"))
    p2_handoff = json.loads(p2_handoff_path.read_text(encoding="utf-8"))
    if sha256(p1_handoff_path) != EXPECTED_P1_HANDOFF or sha256(p2_handoff_path) != EXPECTED_P2_HANDOFF:
        upstream_errors.append("P1/P2 predecessor handoff authority hash mismatch")
    if p1_handoff.get("run_id") != EXPECTED_P1_RUN or p1_handoff.get("gate_verdict") != "P1_GATE_PASS_NO_SURVIVOR" or p1_handoff.get("cycle_outcome") != "no-survivor" or p1_handoff.get("survivor_packets") != []:
        upstream_errors.append("P1 predecessor handoff semantic mismatch")
    p2_audit = p2_handoff.get("independent_audit", {})
    if p2_handoff.get("run_id") != EXPECTED_P2_RUN or p2_handoff.get("gate_verdict") != "P2_GATE_PASS_SEALED_AUDITED" or p2_audit.get("independent_verdict") != "PASS_WITH_LIMITATIONS" or p2_handoff.get("p3_admissible") is not False or p2_handoff.get("P3_started") is not False:
        upstream_errors.append("P2 predecessor handoff semantic mismatch")

    p2_records = upstream["P2_sidecars_and_seals"]
    synthesis_sidecar_replay, errors = replay_sidecar(Path(p2_records["synthesis_successor_sidecar"]["absolute_path"]), Path(p2_records["synthesis_successor"]["absolute_path"]))
    upstream_errors.extend(f"P2 synthesis sidecar: {error}" for error in errors)
    audit_sidecar_replay, errors = replay_sidecar(Path(p2_records["audit_seal_sidecar"]["absolute_path"]), Path(p2_records["audit_seal"]["absolute_path"]))
    upstream_errors.extend(f"P2 audit sidecar: {error}" for error in errors)
    memo_hash_path = Path(p2_records["memo_hashes"]["absolute_path"])
    memo_root = Path(upstream["packages"]["P2"]["run_path"])
    memo_rows = memo_hash_path.read_text(encoding="utf-8").splitlines()
    memo_paths: list[str] = []
    for raw in memo_rows:
        expected_sha, relative = raw.split("  ", 1)
        memo_paths.append(relative)
        target = memo_root / relative
        if not target.is_file() or target.is_symlink() or target.stat().st_nlink != 1 or sha256(target) != expected_sha:
            upstream_errors.append(f"P2 memo sidecar replay mismatch: {relative}")
    if len(memo_rows) != 6 or len(set(memo_paths)) != 6:
        upstream_errors.append("P2 memo sidecar row/uniqueness mismatch")
    controller_records = upstream["controller_only_target_provenance"]
    if controller_records["S02"].get("sha256") != EXPECTED_P2_S02_SHA256 or controller_records["open_obligations"].get("sha256") != EXPECTED_P2_OPEN_OBLIGATIONS or controller_records["p3_input_proposal"].get("sha256") != EXPECTED_P2_P3_PROPOSAL:
        upstream_errors.append("controller-only target provenance authority hash mismatch")
    add_check(checks, "explicit_frozen_upstream_packages", upstream_errors, {"upstream_ledger": file_identity(upstream_path), "packages": package_details, "explicit_records": explicit_record_results, "P0_gate_sidecar": p0_gate_sidecar_replay, "P2_synthesis_sidecar": synthesis_sidecar_replay, "P2_audit_sidecar": audit_sidecar_replay, "P2_memo_sidecar_rows": len(memo_rows), "P3_registered_state": p3_state})

    old_common_record = next(item for item in upstream["common_input_records"] if item["absolute_path"].endswith("COMMON_BRIEF-v1.md"))
    old_common_manifest_path = Path(upstream["packages"]["P0"]["run_path"]) / "09_handoff/COMMON_INPUT_MANIFEST-v1.json"
    old_common = json.loads(old_common_manifest_path.read_text(encoding="utf-8"))
    old_records = [old_common["common_brief"], *old_common["shared_inputs"]]
    old_common_errors = []
    if sha256(old_common_manifest_path) != EXPECTED_P0_COMMON_INPUT or sha256(Path(old_common["common_brief"]["absolute_path"])) != EXPECTED_P0_COMMON_BRIEF:
        old_common_errors.append("predecessor common brief/manifest authority hash mismatch")
    old_results = []
    for record in old_records:
        result, errors = validate_record(record)
        old_results.append(result)
        old_common_errors.extend(f"{record.get('artifact_id', 'COMMON-BRIEF')}: {item}" for item in errors)
    if len(old_records) != 29:
        old_common_errors.append("predecessor common record count mismatch")
    add_check(checks, "predecessor_common_inputs", old_common_errors, {"manifest": file_identity(old_common_manifest_path), "passed": sum(item["result"] == "PASS" for item in old_results), "total": len(old_results), "writable_reference_count": sum(bool(item.get("writable_mode_bits")) for item in old_results)})

    snapshot_ledger_path = run_root / "00_input/snapshot_attempt_ledger.json"
    snapshot_ledger = json.loads(snapshot_ledger_path.read_text(encoding="utf-8"))
    snapshot_inventory_path = run_root / "00_input/immutable_snapshot_inventory.json"
    snapshot_inventory = json.loads(snapshot_inventory_path.read_text(encoding="utf-8"))
    current_inventory_path = run_root / "00_input/current_live_state_inventory.json"
    current_inventory = json.loads(current_inventory_path.read_text(encoding="utf-8"))
    snapshot_errors = []
    if snapshot_ledger.get("result") != "PASS" or snapshot_ledger.get("accepted_attempt_id") is None:
        snapshot_errors.append("snapshot attempt ledger did not pass")
    if snapshot_ledger.get("attempts_used", 0) > 3:
        snapshot_errors.append("more than three attempts")
    accepted = next((item for item in snapshot_ledger.get("attempts", []) if item.get("attempt_id") == snapshot_ledger.get("accepted_attempt_id")), None)
    if accepted is None or not accepted.get("coherent"):
        snapshot_errors.append("accepted coherent attempt missing")
    else:
        if not all(accepted.get("per_path_pre_equals_copy_equals_post", {}).values()):
            snapshot_errors.append("pre/copy/post identity equality failed")
        if accepted.get("structural_and_semantic_checks", {}).get("result") != "PASS":
            snapshot_errors.append("state semantic coherence failed")
        if not (accepted.get("pre_bundle_sha256") == accepted.get("copied_bundle_sha256") == accepted.get("post_bundle_sha256")):
            snapshot_errors.append("bundle digest mismatch")
        expected_sources = {
            "00_governance/state/program_state.json",
            "00_governance/state/CURRENT_STATE.md",
            "00_governance/state/phase_registry.jsonl",
            "00_governance/state/branch_registry.jsonl",
        }
        if set(snapshot_ledger.get("source_paths", [])) != expected_sources or len(snapshot_ledger.get("source_paths", [])) != 4:
            snapshot_errors.append("snapshot source-path set mismatch")
        pre_records = accepted.get("pre_identities", [])
        copied_records = accepted.get("copied_identities", [])
        post_records = accepted.get("post_identities", [])
        for label, records in (("pre", pre_records), ("copied", copied_records), ("post", post_records)):
            relative_paths = [str(item.get("relative_source_path")) for item in records]
            if len(records) != 4 or len(set(relative_paths)) != 4 or set(relative_paths) != expected_sources:
                snapshot_errors.append(f"{label} identity row/path mismatch")
            if bundle_digest(records) != accepted.get(f"{label if label != 'copied' else 'copied'}_bundle_sha256"):
                snapshot_errors.append(f"{label} bundle recomputation mismatch")
        by_pre = {str(item["relative_source_path"]): item for item in pre_records}
        by_copy = {str(item["relative_source_path"]): item for item in copied_records}
        by_post = {str(item["relative_source_path"]): item for item in post_records}
        for relative in expected_sources:
            if relative not in by_pre or relative not in by_copy or relative not in by_post:
                continue
            if (by_pre[relative]["size_bytes"], by_pre[relative]["sha256"]) != (by_copy[relative]["size_bytes"], by_copy[relative]["sha256"]) or (by_copy[relative]["size_bytes"], by_copy[relative]["sha256"]) != (by_post[relative]["size_bytes"], by_post[relative]["sha256"]):
                snapshot_errors.append(f"independent pre/copy/post identity mismatch: {relative}")
        if snapshot_inventory.get("schema_version") != "collatz-immutable-state-snapshot-inventory/v1" or snapshot_inventory.get("accepted_attempt_id") != accepted.get("attempt_id") or snapshot_inventory.get("coherence_result") != "PASS" or snapshot_inventory.get("bundle_sha256") != accepted.get("copied_bundle_sha256"):
            snapshot_errors.append("snapshot inventory header cross-binding mismatch")
        inventory_by_source = {str(item.get("source_live_path")): item for item in snapshot_inventory.get("snapshots", [])}
        for copied in copied_records:
            source_absolute = str((proof_root / str(copied["relative_source_path"])).resolve())
            item = inventory_by_source.get(source_absolute)
            if item is None:
                snapshot_errors.append(f"snapshot inventory record missing: {copied['relative_source_path']}")
                continue
            if item.get("absolute_path") != copied.get("absolute_path") or item.get("relative_path") != copied.get("snapshot_relative_path") or item.get("size_bytes") != copied.get("size_bytes") or item.get("sha256") != copied.get("sha256") or item.get("replay_critical") is not True:
                snapshot_errors.append(f"snapshot inventory/copy identity mismatch: {copied['relative_source_path']}")
        if current_inventory.get("bundle_sha256") != accepted.get("pre_bundle_sha256") or current_inventory.get("paths") != pre_records:
            snapshot_errors.append("current live-state inventory/pre identity cross-binding mismatch")
    snapshot_results = []
    for item in snapshot_inventory.get("snapshots", []):
        result, errors = validate_record(item)
        snapshot_results.append(result)
        snapshot_errors.extend(f"{item['artifact_id']}: {error}" for error in errors)
    if len(snapshot_results) != 4:
        snapshot_errors.append("snapshot count mismatch")
    snapshot_dir = run_root / "00_input/state_snapshot" / str(snapshot_ledger.get("accepted_attempt_id"))
    semantic_replay, semantic_errors = recompute_snapshot_semantics(snapshot_dir)
    snapshot_errors.extend(semantic_errors)
    if accepted is not None and accepted.get("copied_bundle_sha256") != EXPECTED_SNAPSHOT_BUNDLE:
        snapshot_errors.append("snapshot bundle authority mismatch")
    add_check(checks, "coherent_immutable_state_snapshot", snapshot_errors, {"attempt_ledger": file_identity(snapshot_ledger_path), "inventory": file_identity(snapshot_inventory_path), "current_live_state_inventory": file_identity(current_inventory_path), "attempts_used": snapshot_ledger.get("attempts_used"), "accepted_attempt": snapshot_ledger.get("accepted_attempt_id"), "bundle_sha256": accepted.get("copied_bundle_sha256") if accepted else None, "semantic_replay": semantic_replay, "snapshots": snapshot_results})

    successor_ledger_path = run_root / "00_input/successor_replay_critical_inputs.json"
    successor_ledger = json.loads(successor_ledger_path.read_text(encoding="utf-8"))
    common_manifest_path = run_root / "09_handoff/COMMON_INPUT_MANIFEST-v1.json"
    common_manifest = json.loads(common_manifest_path.read_text(encoding="utf-8"))
    successor_errors = []
    required_keys = {"schema_version", "run_id", "common_brief", "shared_inputs", "visibility_policy", "leakage_policy", "acceptance_policy", "source_cutoff"}
    if set(common_manifest) != required_keys:
        successor_errors.append("common manifest top-level field set mismatch")
    if common_manifest.get("schema_version") != "collatz-common-input/v1" or common_manifest.get("run_id") != RUN_ID:
        successor_errors.append("common manifest schema/run mismatch")
    if successor_ledger.get("result") != "PASS" or successor_ledger.get("forbidden_dependency_intersection"):
        successor_errors.append("successor replay ledger exclusion failure")
    ledger_entries = successor_ledger.get("entries", [])
    ledger_ids = [str(item.get("artifact_id")) for item in ledger_entries]
    ledger_paths = [str(item.get("absolute_path")) for item in ledger_entries]
    if successor_ledger.get("schema_version") != "collatz-successor-replay-critical-input-ledger/v1" or successor_ledger.get("run_id") != RUN_ID:
        successor_errors.append("successor ledger schema/run mismatch")
    if successor_ledger.get("entry_count") != len(ledger_entries) or len(ledger_ids) != len(set(ledger_ids)) or len(ledger_paths) != len(set(ledger_paths)):
        successor_errors.append("successor ledger count/uniqueness mismatch")
    self_records = [item for item in common_manifest["shared_inputs"] if item.get("artifact_id") == "SUCCESSOR-REPLAY-CRITICAL-LEDGER"]
    shared_without_self = [item for item in common_manifest["shared_inputs"] if item.get("artifact_id") != "SUCCESSOR-REPLAY-CRITICAL-LEDGER"]
    if len(self_records) != 1:
        successor_errors.append("successor ledger one-way self record count mismatch")
    else:
        ledger_current = file_identity(successor_ledger_path)
        self_record = self_records[0]
        if self_record.get("absolute_path") != str(successor_ledger_path.resolve()) or self_record.get("size_bytes") != ledger_current["size_bytes"] or self_record.get("sha256") != ledger_current["sha256"]:
            successor_errors.append("successor ledger self-record identity mismatch")
    if [record_core(item) for item in shared_without_self] != [record_core(item) for item in ledger_entries]:
        successor_errors.append("successor ledger/common manifest entry cross-binding mismatch")
    all_current_records = [dict(artifact_id="COMMON-BRIEF", **common_manifest["common_brief"]), *common_manifest["shared_inputs"]]
    current_results = []
    seen_ids: set[str] = set()
    seen_paths: set[str] = set()
    for record in all_current_records:
        if record["artifact_id"] in seen_ids:
            successor_errors.append(f"duplicate artifact_id: {record['artifact_id']}")
        if record["absolute_path"] in seen_paths:
            successor_errors.append(f"duplicate dependency path: {record['absolute_path']}")
        seen_ids.add(record["artifact_id"])
        seen_paths.add(record["absolute_path"])
        result, errors = validate_record(record)
        current_results.append(result)
        successor_errors.extend(f"{record['artifact_id']}: {item}" for item in errors)
    forbidden = {str((proof_root / relative).resolve()) for relative in KNOWN_MUTABLE} | {str(old_ledger.resolve())}
    if forbidden & seen_paths:
        successor_errors.append("live mutable path or historical ledger imported as replay-critical dependency")
    declared_excluded_live = set(successor_ledger.get("explicitly_excluded_live_mutable_paths", []))
    expected_excluded_live = {str((proof_root / relative).resolve()) for relative in KNOWN_MUTABLE}
    if declared_excluded_live != expected_excluded_live:
        successor_errors.append("declared live mutable exclusion set mismatch")
    historical_exclusions = successor_ledger.get("explicitly_excluded_historical_evidence", [])
    if len(historical_exclusions) != 1 or historical_exclusions[0].get("absolute_path") != str(old_ledger.resolve()) or historical_exclusions[0].get("size_bytes") != 11425 or historical_exclusions[0].get("sha256") != "91059e0b6dca9a2a12bed5d60d4c3ebef2e612ef5ee1457248e4f45b0b2a1ee2":
        successor_errors.append("historical predecessor ledger exclusion identity mismatch")
    recomputed_forbidden_intersection = forbidden & set(ledger_paths)
    if recomputed_forbidden_intersection or set(successor_ledger.get("forbidden_dependency_intersection", [])) != recomputed_forbidden_intersection:
        successor_errors.append("recomputed successor forbidden dependency intersection mismatch")
    target_scope = next((item.get("scope", "") for item in common_manifest["shared_inputs"] if item.get("artifact_id") == "TARGET-CARD"), "")
    if "P1-visible" not in target_scope:
        successor_errors.append("target-card visibility scope missing")
    if "raw memo" not in common_manifest.get("leakage_policy", "") or "zero filesystem read" not in common_manifest.get("visibility_policy", {}).get("future_p1_worker", ""):
        successor_errors.append("visibility/leakage policy mismatch")
    visibility = common_manifest.get("visibility_policy", {})
    if "consumes the exact full common-manifest bytes" not in visibility.get("controller", "") or "only P1_SUCCESSOR_TARGET_CARD-v1.md bytes" not in visibility.get("future_p1_worker", "") or "no common brief or common-manifest bytes" not in visibility.get("future_p1_worker", ""):
        successor_errors.append("authoritative common-envelope consumption boundary mismatch")
    if "controller routing brief" not in common_manifest.get("common_brief", {}).get("scope", ""):
        successor_errors.append("common brief controller/worker scope mismatch")
    common_brief_text = Path(common_manifest["common_brief"]["absolute_path"]).read_text(encoding="utf-8")
    if "future P1 execution controller must consume and hash-check the exact frozen `COMMON_INPUT_MANIFEST-v1.json` bytes" not in common_brief_text or "worker context receives only the exact frozen `P1_SUCCESSOR_TARGET_CARD-v1.md` bytes" not in common_brief_text:
        successor_errors.append("common brief envelope-consumption marker mismatch")
    add_check(checks, "recursive_successor_replay_critical_inputs", successor_errors, {"successor_ledger": file_identity(successor_ledger_path), "common_manifest": file_identity(common_manifest_path), "ledger_entry_count": len(ledger_entries), "common_shared_input_count": len(common_manifest["shared_inputs"]), "ledger_common_cross_binding": [record_core(item) for item in shared_without_self] == [record_core(item) for item in ledger_entries], "records_passed": sum(item["result"] == "PASS" for item in current_results), "records_total": len(current_results), "external_writable_mode_count": sum(bool(item.get("writable_mode_bits")) for item in current_results), "forbidden_dependency_intersection": sorted(forbidden & seen_paths)})

    target_path = run_root / "03_output/P1_SUCCESSOR_TARGET_CARD-v1.md"
    target_text = target_path.read_text(encoding="utf-8")
    target_markers = [
        "C(n)=n/2       اگر n زوج باشد",
        "C(n)=3n+1      اگر n فرد باشد",
        "n mod 16 ∈ {7,11,15}",
        "n=16q+r",
        "q≥0",
        "r∈{7,11,15}",
        "OBL-F1X-VALUATION-RENEWAL-v1",
        "OBL-P2-S02-TOTALITY-v1",
        "m_0 = n",
        "a_i = v2(3m_i+1)",
        "m_{i+1} = (3m_i+1)/2^{a_i}",
        "A_j = Σ_{i<j} a_i",
        "3^j · 2^{A_j} > 10^j",
        "هیچ کران یکنواخت یا سراسری برای j فرض نمی‌شود.",
        "K_j = Σ_{i<j}(1+a_i)",
        "C^{K_j}(n)=m_j<n",
        "checkpoint فقط یک شرط کافی برای F1-X است",
        "معادل‌بودن checkpoint با F1-X ادعا نمی‌شود",
        "شکست checkpoint به‌تنهایی ابطال F1-X نیست",
        "obligation همچنان open است",
        "هیچ node ریاضی با آماده‌سازی target card بسته نمی‌شود",
        "n_N=2^N-1",
        "برای N دلخواه",
        "برای N فرد، پایان نخستین all-odd renewal الزاماً checkpoint را فعال نمی‌کند",
        "7→11→17→13",
        "27→82→41→124→62→31",
        "liftهای متفاوت از یک residue یکسان",
        "هر سه کلاس 7، 11 و 15 modulo 16",
        "raw-map expansion، original-start descent و terminal bridge",
        "exceptional-set analysis و تفاوت density/probability با universal coverage",
        "نبود counterexample تا یک bound",
        "bounded search یا finite experiment",
        "average یا negative drift",
        "probability one یا density one",
        "genericity دوبعدی یا 2-adic",
        "توافق عامل‌ها",
        "بررسی minimum representative",
        "موفقیت فقط روی `2^N-1`",
        "finite-state + bounded correction + globally bounded block length",
        "این target از P2 predecessor و obligation ثبت‌شدهٔ S02 انتخاب شده است.",
        "کشف مستقل P1 محسوب نمی‌شود.",
        "context آیندهٔ P1 فقط target card پاک‌سازی‌شده را می‌بیند",
        "F1-X=open",
        "F1=open",
        "R=open",
        "proof_candidate=none",
        "root_release_gate=FAIL",
    ]
    missing_markers = [marker for marker in target_markers if marker not in target_text]
    target_errors = [f"missing marker: {marker}" for marker in missing_markers]
    target_record = next(item for item in common_manifest["shared_inputs"] if item.get("artifact_id") == "TARGET-CARD")
    target_result, record_errors = validate_record(target_record)
    target_errors.extend(record_errors)
    target_identity = file_identity(target_path)
    if target_identity["size_bytes"] != 3294 or target_identity["sha256"] != EXPECTED_TARGET_SHA256:
        target_errors.append("target card deterministic identity mismatch")
    target_provenance_path = run_root / "00_input/target_card_provenance_ledger.json"
    target_provenance = json.loads(target_provenance_path.read_text(encoding="utf-8"))
    if target_provenance.get("target_cycle") != "OBJ-002-F1X-VALUATION-CHECKPOINT-TOTALITY-TRIAGE" or target_provenance.get("obligation_aliases") != ["OBL-F1X-VALUATION-RENEWAL-v1", "OBL-P2-S02-TOTALITY-v1"] or target_provenance.get("selection_status") != "provenance-selected from P2; not independent P1 discovery" or target_provenance.get("mathematical_workflow_executed") is not False:
        target_errors.append("target provenance classification mismatch")
    declared_target = target_provenance.get("target_card", {})
    if declared_target.get("absolute_path") != str(target_path.resolve()) or declared_target.get("size_bytes") != target_identity["size_bytes"] or declared_target.get("sha256") != target_identity["sha256"]:
        target_errors.append("target provenance/card identity cross-binding mismatch")
    provenance_source_results: dict[str, dict[str, object]] = {}
    for name, record in target_provenance.get("controller_only_sources", {}).items():
        result, errors = validate_record(record)
        provenance_source_results[name] = result
        target_errors.extend(f"target provenance source {name}: {error}" for error in errors)
    s02_record = target_provenance.get("controller_only_sources", {}).get("P2_S02", {})
    if s02_record.get("sha256") != EXPECTED_P2_S02_SHA256 or s02_record.get("size_bytes") != 7470:
        target_errors.append("P2 S02 source identity mismatch")
    else:
        s02_text = Path(s02_record["absolute_path"]).read_text(encoding="utf-8")
        for marker in ("OBL-F1X-VALUATION-RENEWAL-v1", "3^j·2^{A_j}>10^j", "K_j=Σ_{i<j}(1+a_i)", "C^{K_j}(n)=m_j<n", "هیچ کران یکنواختی برای `j` فرض نمی‌شود"):
            if marker not in s02_text:
                target_errors.append(f"P2 S02 provenance marker missing: {marker}")
    if target_provenance.get("future_worker_visibility") != ["P1_SUCCESSOR_TARGET_CARD-v1.md"]:
        target_errors.append("target future-worker visibility mismatch")
    if set(target_provenance.get("future_worker_forbidden", [])) != {"raw memo", "synthesis", "audit", "predecessor outputs", "P3 proposal", "desired verdict"}:
        target_errors.append("target future-worker forbidden-set mismatch")
    add_check(checks, "deterministic_target_card_and_provenance", target_errors, {"target_card": target_identity, "required_markers": len(target_markers), "missing_markers": missing_markers, "common_manifest_record": target_result, "provenance_ledger": file_identity(target_provenance_path), "provenance_sources": provenance_source_results, "source_p2_s02_sha256": s02_record.get("sha256")})

    mind_path = run_root / "00_input/the_mind_tree_identity.json"
    mind = json.loads(mind_path.read_text(encoding="utf-8"))
    mind_errors = []
    if mind.get("result") != "PASS" or mind.get("byte_identical") is not True or mind.get("authority_match") is not True:
        mind_errors.append("The Mind ledger status mismatch")
    installed_actual, installed_errors = canonical_tree(Path(mind["installed"]["absolute_path"]))
    source_actual, source_errors = canonical_tree(Path(mind["source_local"]["absolute_path"]))
    mind_errors.extend(installed_errors + source_errors)
    for name, expected, actual in (("installed", mind["installed"], installed_actual), ("source_local", mind["source_local"], source_actual)):
        if actual["tree_sha256"] != expected["tree_sha256"] or actual["file_count"] != expected["file_count"] or actual["total_size_bytes"] != expected["total_size_bytes"]:
            mind_errors.append(f"{name} tree identity mismatch")
    if installed_actual["files"] != source_actual["files"]:
        mind_errors.append("installed/source-local file ledgers differ")
    if installed_actual["tree_sha256"] != EXPECTED_MIND_TREE_SHA256:
        mind_errors.append("authority tree digest mismatch")
    add_check(checks, "the_mind_tree_identity", mind_errors, {"ledger": file_identity(mind_path), "installed": installed_actual, "source_local": source_actual})

    transition_path = run_root / "03_output/transition_authorization_assessment.md"
    transition = transition_path.read_text(encoding="utf-8")
    transition_errors = []
    for marker in ("P0_REFRESH_AUTHORIZATION = AUTHORIZED", "P1_SUCCESSOR_TRANSITION_ADMISSIBILITY = ADMISSIBLE", "p1_launch_started=false"):
        if marker not in transition:
            transition_errors.append(f"missing transition marker: {marker}")
    transition_record = next((item for item in common_manifest["shared_inputs"] if item.get("artifact_id") == "TRANSITION-ASSESSMENT"), None)
    if transition_record is None:
        transition_errors.append("transition assessment is absent from common manifest")
    else:
        _, errors = validate_record(transition_record)
        transition_errors.extend(f"transition assessment record: {error}" for error in errors)
    if source_errors:
        transition_errors.append("P0 refresh authorization could not be derived from governance bytes")
    if semantic_replay.get("result") != "PASS":
        transition_errors.append("P1 successor transition could not be derived from immutable state/registries")
    state_for_transition = json.loads((snapshot_dir / "program_state.json").read_text(encoding="utf-8"))
    if "await a new explicit instruction for a versioned discovery cycle" not in str(state_for_transition.get("next_action", "")) or state_for_transition.get("p1_result", {}).get("survivor_count") != 0 or state_for_transition.get("p3_admissible") is not False or state_for_transition.get("p3_started") is not False:
        transition_errors.append("state-derived successor transition predicate mismatch")
    add_check(checks, "transition_authorization_and_no_launch", transition_errors, {"assessment": file_identity(transition_path), "governance_derivation": "AUTHORIZED" if not source_errors else "NOT_AUTHORIZED", "state_registry_derivation": "ADMISSIBLE" if semantic_replay.get("result") == "PASS" else "UNRESOLVED", "p0_refresh_authorization": "AUTHORIZED", "p1_successor_transition_admissibility": "ADMISSIBLE", "p1_launch_started": False})

    env_path = run_root / "07_environment/environment_isolation_capability_probe.json"
    env_probe = json.loads(env_path.read_text(encoding="utf-8"))
    capability_errors = []
    if env_probe.get("result") != "PASS" or env_probe.get("probe_attempts", [])[-1].get("result") != "PASS":
        capability_errors.append("read-only capability probe did not pass")
    profile_path = run_root / "01_contract/detached_readonly.sb"
    if "(deny default)" not in profile_path.read_text(encoding="utf-8") or "file-write" in profile_path.read_text(encoding="utf-8"):
        capability_errors.append("sandbox profile is not deny-default/no-write")
    if not prefreeze and os.environ.get("CODEX_VALIDATION_SANDBOX") != "deny-default-readonly":
        capability_errors.append("detached checker sandbox environment marker missing")
    add_check(checks, "detached_validation_capability", capability_errors, {"capability_probe": file_identity(env_path), "sandbox_profile": file_identity(profile_path), "sandbox_environment_marker": os.environ.get("CODEX_VALIDATION_SANDBOX", "not-set")})

    downstream_path = run_root / "00_input/downstream_run_inventory.json"
    downstream = json.loads(downstream_path.read_text(encoding="utf-8"))
    actual_downstream = downstream_inventory(proof_root)
    downstream_errors = []
    if downstream.get("phase_run_directories") != actual_downstream:
        downstream_errors.append("downstream run inventory changed")
    if downstream.get("p1_launch_started") is not False:
        downstream_errors.append("p1_launch_started is not false")
    required_nonlaunch = "No new P1, P2, P3, P4, or downstream run was launched by this task."
    if downstream.get("statement") != required_nonlaunch:
        downstream_errors.append("required nonlaunch statement mismatch")
    add_check(checks, "no_downstream_launch", downstream_errors, {"inventory": file_identity(downstream_path), "actual": actual_downstream, "statement": required_nonlaunch})

    fixed_status_errors = []
    for path in (target_path, run_root / "09_handoff/COMMON_BRIEF-v1.md", run_root / "03_output/identity_refresh_assessment.md"):
        text = path.read_text(encoding="utf-8")
        for marker in ("F1-X=open", "F1=open", "R=open", "proof_candidate=none", "root_release_gate=FAIL"):
            if marker not in text:
                fixed_status_errors.append(f"{path.name}: missing {marker}")
    if semantic_replay.get("result") != "PASS":
        fixed_status_errors.append("immutable state/registry semantic replay did not preserve open mathematical status")
    for predecessor_handoff in (p1_handoff, p2_handoff):
        math_state = predecessor_handoff.get("mathematical_state", {})
        if math_state.get("F1-X") != "open" or math_state.get("F1") != "open" or math_state.get("root_theorem") != "open" or math_state.get("root_release_gate") != "FAIL" or math_state.get("closed_nodes") != []:
            fixed_status_errors.append("predecessor handoff mathematical status mismatch")
    add_check(checks, "unchanged_mathematical_status", fixed_status_errors, {"state_registry_semantic_replay": semantic_replay, "F1-X": "open", "F1": "open", "R": "open", "proof_candidate": "none", "root_release_gate": "FAIL"})

    final_package = None
    if not prefreeze:
        final_errors = []
        final_package, package_errors = validate_package(run_root, require_frozen=True, strict_hygiene=True)
        final_errors.extend(package_errors)
        if final_package.get("run_id") != RUN_ID:
            final_errors.append("final manifest run_id mismatch")
        handoff_path = run_root / "09_handoff/handoff.json"
        handoff = json.loads(handoff_path.read_text(encoding="utf-8"))
        for key, expected in {
            "successor_input_ready": False,
            "candidate_input_complete": True,
            "p1_successor_transition_admissibility": "ADMISSIBLE",
            "p1_launch_started": False,
        }.items():
            if handoff.get(key) != expected:
                final_errors.append(f"handoff {key} mismatch")
        if handoff.get("status_before_detached_gate") != "PENDING_FINAL_IDENTITY":
            final_errors.append("handoff pending status mismatch")
        if handoff.get("p0_refresh_authorization") != "AUTHORIZED" or handoff.get("next_action") != "await a separate explicit user instruction to launch the isolated P1 successor using the exact frozen successor input-manifest and target-card hashes":
            final_errors.append("handoff authorization/next-action mismatch")
        if handoff.get("p3_registered_state") != {"admissible_for_P3_integration": False, "P3_started": False, "integration_started": False, "status": "NO_ADMISSIBLE_P3_INTEGRATION_INPUT"}:
            final_errors.append("handoff P3-state mismatch")
        if handoff.get("mathematical_state") != {"F1-X": "open", "F1": "open", "R": "open", "proof_candidate": "none", "root_release_gate": "FAIL", "node_or_route_changes": []}:
            final_errors.append("handoff mathematical-state mismatch")
        if any(value is not False for value in handoff.get("phase_boundaries", {}).values()):
            final_errors.append("handoff phase-boundary execution flag is not false")
        handoff_artifact_results: dict[str, dict[str, object]] = {}
        for artifact_name, record in handoff.get("artifacts", {}).items():
            result, errors = validate_record(record)
            handoff_artifact_results[artifact_name] = result
            final_errors.extend(f"handoff artifact {artifact_name}: {error}" for error in errors)
        gate_candidate_path = run_root / "09_handoff/GATE_CANDIDATE.md"
        gate_candidate = gate_candidate_path.read_text(encoding="utf-8")
        if "PENDING_FINAL_IDENTITY" not in gate_candidate or "author recommendation: none" not in gate_candidate:
            final_errors.append("gate candidate neutrality/status mismatch")
        if "P0_REFRESH_PASS" not in gate_candidate or "P0_REFRESH_NO_GO_DETACHED_VALIDATION" not in gate_candidate:
            final_errors.append("gate candidate verdict vocabulary incomplete")
        required_final_paths = {
            "00_input/predecessor_replay_classification.json",
            "00_input/snapshot_attempt_ledger.json",
            "00_input/immutable_snapshot_inventory.json",
            "00_input/successor_replay_critical_inputs.json",
            "00_input/the_mind_tree_identity.json",
            "03_output/P1_SUCCESSOR_TARGET_CARD-v1.md",
            "05_tests/prefreeze_validation.json",
            "05_tests/recursive_successor_input_validation.json",
            "09_handoff/COMMON_BRIEF-v1.md",
            "09_handoff/COMMON_INPUT_MANIFEST-v1.json",
            "09_handoff/handoff.json",
            "09_handoff/open_obligations.md",
            "09_handoff/GATE_CANDIDATE.md",
        }
        manifest_paths = {entry["path"] for entry in json.loads((run_root / "08_manifest/manifest.json").read_text(encoding="utf-8"))["entries"]}
        missing_final = sorted(required_final_paths - manifest_paths)
        if missing_final:
            final_errors.append(f"required manifest paths missing: {missing_final}")
        final_manifest = json.loads((run_root / "08_manifest/manifest.json").read_text(encoding="utf-8"))
        top_level_identity_checks = {
            "common_brief": run_root / "09_handoff/COMMON_BRIEF-v1.md",
            "common_input_manifest": run_root / "09_handoff/COMMON_INPUT_MANIFEST-v1.json",
            "target_card": run_root / "03_output/P1_SUCCESSOR_TARGET_CARD-v1.md",
            "handoff": handoff_path,
            "gate_candidate": gate_candidate_path,
            "prefreeze_validation": run_root / "05_tests/prefreeze_validation.json",
        }
        for key, path in top_level_identity_checks.items():
            declared = final_manifest.get(key, {})
            current = file_identity(path)
            if declared.get("absolute_path") != current["absolute_path"] or declared.get("size_bytes") != current["size_bytes"] or declared.get("sha256") != current["sha256"]:
                final_errors.append(f"manifest top-level identity mismatch: {key}")
        if final_manifest.get("snapshot_bundle_sha256") != EXPECTED_SNAPSHOT_BUNDLE or final_manifest.get("status_at_manifest_time") != "PENDING_DETACHED_GATE":
            final_errors.append("manifest snapshot/pending status mismatch")
        add_check(checks, "final_manifest_sidecar_exact_set_freeze_and_handoff", final_errors, {"package": final_package, "handoff": file_identity(handoff_path), "handoff_artifacts": handoff_artifact_results, "gate_candidate": file_identity(gate_candidate_path), "required_paths_missing": missing_final})

    failed_checks = [item["name"] for item in checks if item["status"] != "PASS"]
    if not failed_checks:
        derived_verdict = "P0_REFRESH_PASS" if not prefreeze else "PREFREEZE_PASS"
    elif "governance_source_identity_and_authorization" in failed_checks:
        derived_verdict = "P0_REFRESH_NO_GO_GOVERNANCE" if not prefreeze else "PREFREEZE_FAIL"
    elif "detached_validation_capability" in failed_checks:
        derived_verdict = "P0_REFRESH_NO_GO_DETACHED_VALIDATION_CAPABILITY"
    elif "predecessor_package_and_historical_recursive_replay" in failed_checks:
        derived_verdict = "P0_REFRESH_NO_GO_UNEXPECTED_PREDECESSOR_REPLAY"
    elif "coherent_immutable_state_snapshot" in failed_checks:
        derived_verdict = "P0_REFRESH_NO_GO_STATE_SNAPSHOT_RACE"
    elif "the_mind_tree_identity" in failed_checks or "explicit_frozen_upstream_packages" in failed_checks or "deterministic_target_card_and_provenance" in failed_checks or "recursive_successor_replay_critical_inputs" in failed_checks:
        derived_verdict = "P0_REFRESH_NO_GO_INPUT_IDENTITY"
    else:
        derived_verdict = "P0_REFRESH_NO_GO_DETACHED_VALIDATION" if not prefreeze else "PREFREEZE_FAIL"
    ended_at = utc_now()
    report = {
        "schema_version": "collatz-p0-refresh-validator-raw-report/v1",
        "mode": "author-side-prefreeze" if prefreeze else "detached-read-only-final",
        "checker": {
            "identity": "p0-successor-input-identity-refresh-checker/v1",
            **file_identity(Path(__file__).resolve()),
        },
        "contract": file_identity(contract_path),
        "sandbox_profile": file_identity(run_root / "01_contract/detached_readonly.sb"),
        "run_id": RUN_ID,
        "run_path": str(run_root.resolve()),
        "successor_input_manifest": file_identity(common_manifest_path),
        "final_manifest": file_identity(run_root / "08_manifest/manifest.json") if (run_root / "08_manifest/manifest.json").is_file() else None,
        "command": (
            f"CODEX_VALIDATION_SANDBOX=deny-default-readonly PYTHONDONTWRITEBYTECODE=1 /usr/bin/sandbox-exec -f {run_root / '01_contract/detached_readonly.sb'} /usr/bin/python3 -B {Path(__file__).resolve()} {run_root}"
            if not prefreeze
            else " ".join(sys.argv)
        ),
        "argv_command": " ".join(sys.argv),
        "runtime": {
            "python_executable": sys.executable,
            "python_version": sys.version,
            "platform": platform.platform(),
            "pythondontwritebytecode": os.environ.get("PYTHONDONTWRITEBYTECODE", "not-set"),
            "sandbox_marker": os.environ.get("CODEX_VALIDATION_SANDBOX", "not-set"),
        },
        "timing": {
            "started_at_utc": started_at,
            "ended_at_utc": ended_at,
            "duration_ms": round((time.perf_counter() - started) * 1000, 3),
        },
        "checks": checks,
        "failed_checks": failed_checks,
        "result": "PASS" if not failed_checks else "FAIL",
        "derived_verdict": derived_verdict,
        "successor_input_ready": (not failed_checks) and (not prefreeze),
        "candidate_input_complete": not failed_checks,
        "p0_refresh_authorization": "AUTHORIZED" if "governance_source_identity_and_authorization" not in failed_checks else "NOT_AUTHORIZED",
        "p1_successor_transition_admissibility": "ADMISSIBLE",
        "p1_launch_started": False,
        "nonlaunch_statement": "No new P1, P2, P3, P4, or downstream run was launched by this task.",
        "mathematical_status": {
            "F1-X": "open",
            "F1": "open",
            "R": "open",
            "proof_candidate": "none",
            "root_release_gate": "FAIL",
        },
    }
    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("run_root", type=Path)
    parser.add_argument("--prefreeze-output-dir", type=Path)
    args = parser.parse_args()
    run_root = args.run_root.resolve()
    prefreeze = args.prefreeze_output_dir is not None
    report = run_validation(run_root, prefreeze=prefreeze)
    if prefreeze:
        output_dir = args.prefreeze_output_dir.resolve()
        output_dir.mkdir(parents=True, exist_ok=True)
        recursive_path = output_dir / "recursive_successor_input_validation.json"
        recursive_path.write_text(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        summary = {
            "schema_version": "collatz-p0-refresh-prefreeze-validation/v1",
            "run_id": RUN_ID,
            "mode": "author-side; no gate authority",
            "recursive_report": file_identity(recursive_path),
            "checks": [{"name": item["name"], "status": item["status"]} for item in report["checks"]],
            "failed_checks": report["failed_checks"],
            "result": report["result"],
            "derived_status": report["derived_verdict"],
        }
        (output_dir / "prefreeze_validation.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    else:
        print(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if report["result"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
