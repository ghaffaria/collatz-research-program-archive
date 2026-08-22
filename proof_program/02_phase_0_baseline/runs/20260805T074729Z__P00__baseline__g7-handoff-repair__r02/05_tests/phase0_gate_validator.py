#!/usr/bin/env python3
"""Read-only detached Phase-0 gate checker for the r02 G7 repair.

The checker writes nothing. It emits one JSON object to stdout and exits 0 only
when all mechanical checks and G1--G10 pass.
"""

from __future__ import annotations

import csv
import datetime as dt
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import platform
import re
import stat
import sys
import time


RUN_ID = "20260805T074729Z__P00__baseline__g7-handoff-repair__r02"
PARENT_RUN_ID = "20260804T153207Z__P00__baseline__target-dag-lock__r01"
REQUIRED_COMMON_TOP = {
    "schema_version",
    "run_id",
    "common_brief",
    "shared_inputs",
    "visibility_policy",
    "leakage_policy",
    "acceptance_policy",
    "source_cutoff",
}
EXCLUSIONS = {"08_manifest/manifest.json", "08_manifest/manifest.sha256"}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def file_ref_errors(record: object, label: str) -> list[str]:
    errors: list[str] = []
    if not isinstance(record, dict):
        return [f"{label}:not-object"]
    required = {"absolute_path", "size_bytes", "sha256"}
    missing = required - set(record)
    if missing:
        return [f"{label}:missing:{','.join(sorted(missing))}"]
    path = Path(str(record["absolute_path"]))
    if not path.is_file() or path.is_symlink():
        return [f"{label}:not-regular-file"]
    if path.stat().st_size != record["size_bytes"]:
        errors.append(f"{label}:size")
    if digest(path) != record["sha256"]:
        errors.append(f"{label}:sha256")
    return errors


def marker_errors(text: str, markers: list[str], label: str) -> list[str]:
    return [f"{label}:missing-marker:{m}" for m in markers if m not in text]


def canonical_tree(tree: dict) -> tuple[str, list[dict], list[str]]:
    errors: list[str] = []
    root = Path(str(tree.get("absolute_path", "")))
    if not root.is_dir() or root.is_symlink():
        return "", [], ["tree:not-directory"]
    files = sorted(
        (p for p in root.rglob("*") if p.is_file() and not p.is_symlink()),
        key=lambda p: p.relative_to(root).as_posix(),
    )
    rows = [
        {
            "relative_path": p.relative_to(root).as_posix(),
            "size_bytes": p.stat().st_size,
            "sha256": digest(p),
        }
        for p in files
    ]
    payload = "".join(
        f"{r['sha256']}  {r['size_bytes']}  {r['relative_path']}\n" for r in rows
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest(), rows, errors


def main() -> int:
    if len(sys.argv) != 2:
        print(json.dumps({"result": "FAIL", "error": "usage: checker RUN_PATH"}))
        return 2

    started = dt.datetime.now(dt.timezone.utc)
    t0 = time.monotonic()
    root = Path(sys.argv[1]).resolve()
    checks: list[dict] = []
    gates: list[dict] = []

    def add_check(name: str, evidence: object, errors: list[str]) -> None:
        checks.append(
            {
                "name": name,
                "status": "PASS" if not errors else "FAIL",
                "evidence": evidence,
                "errors": errors,
            }
        )

    def add_gate(gate_id: str, evidence: str, errors: list[str]) -> None:
        gates.append(
            {
                "id": gate_id,
                "status": "PASS" if not errors else "FAIL",
                "evidence": evidence,
                "errors": errors,
            }
        )

    manifest_path = root / "08_manifest/manifest.json"
    sidecar_path = root / "08_manifest/manifest.sha256"
    common_path = root / "09_handoff/COMMON_INPUT_MANIFEST-v1.json"
    handoff_path = root / "09_handoff/handoff.json"
    skill_path = root / "00_input/skill_tree_ledger.json"
    inventory_path = root / "00_input/input_inventory.jsonl"

    parse_errors: list[str] = []
    loaded: dict[str, object] = {}
    for label, path in {
        "manifest": manifest_path,
        "common": common_path,
        "handoff": handoff_path,
        "skill_ledger": skill_path,
    }.items():
        try:
            loaded[label] = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:  # fail closed
            parse_errors.append(f"{label}:{type(exc).__name__}:{exc}")
    add_check("core_json_parsing", {"files": 4}, parse_errors)
    if parse_errors:
        output = {
            "schema_version": "collatz-phase0-detached-checker-result/v1",
            "result": "FAIL",
            "failed_checks": ["core_json_parsing"],
            "checks": checks,
            "gates": gates,
        }
        print(json.dumps(output, ensure_ascii=False, sort_keys=True))
        return 1

    manifest = loaded["manifest"]
    common = loaded["common"]
    handoff = loaded["handoff"]
    skill_ledger = loaded["skill_ledger"]
    assert isinstance(manifest, dict)
    assert isinstance(common, dict)
    assert isinstance(handoff, dict)
    assert isinstance(skill_ledger, dict)

    manifest_hash = digest(manifest_path)
    sidecar_hash = digest(sidecar_path)
    entries = manifest.get("entries", [])
    manifest_errors: list[str] = []
    if manifest.get("schema_version") != "collatz-phase-run-manifest/v1":
        manifest_errors.append("schema_version")
    if manifest.get("run_id") != RUN_ID:
        manifest_errors.append("run_id")
    if manifest.get("canonical_run_path") != str(root):
        manifest_errors.append("canonical_run_path")
    if not isinstance(entries, list):
        manifest_errors.append("entries:not-array")
        entries = []
    entry_paths = [e.get("path") for e in entries if isinstance(e, dict)]
    if len(entry_paths) != len(entries):
        manifest_errors.append("entry:not-object")
    if len(entry_paths) != len(set(entry_paths)):
        manifest_errors.append("duplicate-entry-path")
    if manifest.get("file_count") != len(entries):
        manifest_errors.append("file_count")
    if manifest.get("total_size_bytes") != sum(
        e.get("size_bytes", -1) for e in entries if isinstance(e, dict)
    ):
        manifest_errors.append("total_size_bytes")
    exclusion_paths = {
        e.get("path") for e in manifest.get("explicit_exclusions", []) if isinstance(e, dict)
    }
    if exclusion_paths != EXCLUSIONS:
        manifest_errors.append("explicit_exclusions")
    if manifest.get("common_input_manifest_sha256") != digest(common_path):
        manifest_errors.append("common_input_manifest_sha256")
    if manifest.get("gate_candidate_sha256") != digest(
        root / "09_handoff/GATE_CANDIDATE.md"
    ):
        manifest_errors.append("gate_candidate_sha256")
    add_check(
        "manifest_json",
        {"entries": len(entries), "total_size_bytes": manifest.get("total_size_bytes")},
        manifest_errors,
    )

    expected_sidecar = f"{manifest_hash}  manifest.json\n".encode("utf-8")
    sidecar_errors = [] if sidecar_path.read_bytes() == expected_sidecar else ["sidecar-bytes"]
    add_check(
        "manifest_sidecar",
        {"manifest_sha256": manifest_hash, "sidecar_sha256": sidecar_hash},
        sidecar_errors,
    )

    nodes = [root]
    for directory, dirnames, filenames in os.walk(root, followlinks=False):
        nodes.extend(Path(directory) / name for name in dirnames + filenames)
    symlinks = [str(p.relative_to(root)) for p in nodes if p.is_symlink()]
    write_bits = [
        "." if p == root else str(p.relative_to(root))
        for p in nodes
        if p.lstat().st_mode & 0o222
    ]
    regular_files = [p for p in nodes if stat.S_ISREG(p.lstat().st_mode)]
    actual_files = {str(p.relative_to(root)) for p in regular_files}
    covered_files = actual_files - EXCLUSIONS
    set_errors: list[str] = []
    expected_files = set(entry_paths)
    if covered_files != expected_files:
        set_errors.extend(f"missing:{p}" for p in sorted(expected_files - covered_files))
        set_errors.extend(f"extra:{p}" for p in sorted(covered_files - expected_files))
    add_check(
        "exact_manifest_file_set",
        {"actual": len(actual_files), "covered": len(covered_files), "excluded": 2},
        set_errors,
    )

    entry_errors: list[str] = []
    for entry in entries:
        if not isinstance(entry, dict):
            continue
        required = {"path", "size_bytes", "sha256", "scope"}
        if not required <= set(entry):
            entry_errors.append(f"{entry.get('path')}:entry-schema")
            continue
        rel = PurePosixPath(str(entry["path"]))
        if rel.is_absolute() or ".." in rel.parts or "." in rel.parts:
            entry_errors.append(f"{entry['path']}:unsafe-path")
            continue
        path = root / entry["path"]
        if not path.is_file() or path.is_symlink():
            entry_errors.append(f"{entry['path']}:not-regular")
            continue
        if path.stat().st_size != entry["size_bytes"]:
            entry_errors.append(f"{entry['path']}:size")
        if digest(path) != entry["sha256"]:
            entry_errors.append(f"{entry['path']}:sha256")
    add_check("manifest_entries", {"validated": len(entries)}, entry_errors)

    banned_parts = {
        "__pycache__",
        ".pytest_cache",
        ".mypy_cache",
        ".cache",
        ".venv",
        "venv",
        ".lake",
        "build",
        "dist",
        "tmp",
        "temp",
        "node_modules",
        ".ds_store",
    }
    banned_suffix = (
        ".pyc",
        ".pyo",
        ".tmp",
        ".temp",
        ".swp",
        ".swo",
        ".o",
        ".a",
        ".so",
        ".dylib",
        ".exe",
        ".class",
        ".jar",
        "~",
    )
    banned: list[str] = []
    binary: list[str] = []
    magics = (
        b"\x7fELF",
        b"MZ",
        b"PK\x03\x04",
        b"\xfe\xed\xfa\xce",
        b"\xce\xfa\xed\xfe",
        b"\xfe\xed\xfa\xcf",
        b"\xcf\xfa\xed\xfe",
        b"\xca\xfe\xba\xbe",
    )
    for path in nodes[1:]:
        rel = path.relative_to(root)
        if any(part.lower() in banned_parts for part in rel.parts) or str(rel).lower().endswith(
            banned_suffix
        ):
            banned.append(str(rel))
    for path in regular_files:
        raw = path.read_bytes()
        if b"\0" in raw or raw.startswith(magics):
            binary.append(str(path.relative_to(root)))
    hygiene_errors = symlinks + write_bits + banned + binary
    add_check(
        "package_hygiene_and_freeze",
        {
            "symlinks": symlinks,
            "write_bits": write_bits,
            "banned_paths": banned,
            "binary_files": binary,
        },
        hygiene_errors,
    )

    required_files = {
        "00_input/inherited_sources.sha256",
        "00_input/input_inventory.jsonl",
        "00_input/skill_tree_ledger.json",
        "01_contract/phase_0_contract.md",
        "01_contract/handoff_schemas.md",
        "01_contract/claim_and_status_policy.md",
        "01_contract/role_independence_and_budget_plan.md",
        "01_contract/run_record.md",
        "03_output/repair_assessment.md",
        "05_tests/phase0_gate_validator.py",
        "06_logs/commands.jsonl",
        "06_logs/discrepancies.md",
        "06_logs/failures.md",
        "07_environment/platform_snapshot.txt",
        "07_environment/toolchain_probe.json",
        "08_manifest/manifest.json",
        "08_manifest/manifest.sha256",
        "09_handoff/COMMON_BRIEF-v1.md",
        "09_handoff/COMMON_INPUT_MANIFEST-v1.json",
        "09_handoff/GATE_CANDIDATE.md",
        "09_handoff/handoff.json",
        "09_handoff/open_obligations.md",
        "09_handoff/phase_1_and_2_execution_plan.md",
    }
    required_errors = sorted(required_files - actual_files)
    add_check("required_files", {"required": len(required_files)}, required_errors)

    structured_errors: list[str] = []
    json_files = jsonl_records = csv_rows = 0
    inventory: list[dict] = []
    for path in regular_files:
        try:
            if path.suffix == ".json":
                json.loads(path.read_text(encoding="utf-8"))
                json_files += 1
            elif path.suffix == ".jsonl":
                records = [
                    json.loads(line)
                    for line in path.read_text(encoding="utf-8").splitlines()
                    if line.strip()
                ]
                jsonl_records += len(records)
                if path.name == "input_inventory.jsonl":
                    inventory = records
            elif path.suffix == ".csv":
                reader = csv.DictReader(io.StringIO(path.read_text(encoding="utf-8")))
                rows = list(reader)
                csv_rows += len(rows)
                if not reader.fieldnames or not rows:
                    raise ValueError("empty-csv")
        except Exception as exc:
            structured_errors.append(
                f"{path.relative_to(root)}:{type(exc).__name__}:{exc}"
            )
    add_check(
        "structured_parsing",
        {"json_files": json_files, "jsonl_records": jsonl_records, "csv_rows": csv_rows},
        structured_errors,
    )

    inherited_errors: list[str] = []
    inherited_lines = (root / "00_input/inherited_sources.sha256").read_text(
        encoding="utf-8"
    ).splitlines()
    seen_inherited: set[str] = set()
    for index, line in enumerate(inherited_lines, 1):
        match = re.fullmatch(r"([0-9a-f]{64})  (/.+)", line)
        if not match:
            inherited_errors.append(f"line-{index}:syntax")
            continue
        expected, path_text = match.groups()
        path = Path(path_text)
        if path_text in seen_inherited:
            inherited_errors.append(f"line-{index}:duplicate")
        seen_inherited.add(path_text)
        if not path.is_file() or path.is_symlink():
            inherited_errors.append(f"line-{index}:not-regular")
        elif digest(path) != expected:
            inherited_errors.append(f"line-{index}:sha256")
    add_check("inherited_hash_lines", {"lines": len(inherited_lines)}, inherited_errors)

    inventory_errors: list[str] = []
    inventory_ids: set[str] = set()
    for record in inventory:
        if not isinstance(record, dict):
            inventory_errors.append("record:not-object")
            continue
        artifact_id = str(record.get("artifact_id", ""))
        if not artifact_id or artifact_id in inventory_ids:
            inventory_errors.append(f"artifact-id:{artifact_id or 'missing'}")
        inventory_ids.add(artifact_id)
        if record.get("kind") == "file":
            inventory_errors.extend(file_ref_errors(record, f"inventory.{artifact_id}"))
    add_check("input_inventory_references", {"records": len(inventory)}, inventory_errors)

    schema_errors: list[str] = []
    observed_common = set(common)
    if common.get("schema_version") != "collatz-common-input/v1":
        schema_errors.append("schema_version")
    if common.get("run_id") != RUN_ID:
        schema_errors.append("run_id")
    missing_common = REQUIRED_COMMON_TOP - observed_common
    extra_common = observed_common - REQUIRED_COMMON_TOP
    if missing_common:
        schema_errors.append(f"missing:{','.join(sorted(missing_common))}")
    if extra_common:
        schema_errors.append(f"unexpected:{','.join(sorted(extra_common))}")
    if not isinstance(common.get("shared_inputs"), list):
        schema_errors.append("shared_inputs:not-array")
    add_check(
        "common_manifest_schema",
        {
            "required_fields": sorted(REQUIRED_COMMON_TOP),
            "observed_fields": sorted(observed_common),
        },
        schema_errors,
    )

    common_ref_errors: list[str] = []
    common_ref_errors.extend(file_ref_errors(common.get("common_brief"), "common_brief"))
    shared_inputs = common.get("shared_inputs", [])
    shared_ids: list[str] = []
    if isinstance(shared_inputs, list):
        for index, record in enumerate(shared_inputs):
            if not isinstance(record, dict):
                common_ref_errors.append(f"shared_inputs[{index}]:not-object")
                continue
            item_required = {"artifact_id", "absolute_path", "size_bytes", "sha256", "scope"}
            if set(record) != item_required:
                common_ref_errors.append(f"shared_inputs[{index}]:item-fields")
            shared_ids.append(str(record.get("artifact_id", "")))
            common_ref_errors.extend(
                file_ref_errors(record, f"shared_inputs.{record.get('artifact_id', index)}")
            )
    if len(shared_ids) != len(set(shared_ids)) or "" in shared_ids:
        common_ref_errors.append("shared_inputs:duplicate-or-empty-artifact-id")
    add_check(
        "common_manifest_references",
        {"shared_inputs": len(shared_ids), "common_manifest_sha256": digest(common_path)},
        common_ref_errors,
    )

    skill_errors: list[str] = []
    tree_count = 0
    for skill in skill_ledger.get("trees", []):
        if not isinstance(skill, dict):
            skill_errors.append("skill-record:not-object")
            continue
        if skill.get("comparison") != "byte-identical":
            skill_errors.append(f"{skill.get('skill')}:comparison")
        realized: list[list[tuple[str, int, str]]] = []
        for copy_name in ("source_local", "installed"):
            declared = skill.get(copy_name, {})
            if not isinstance(declared, dict):
                skill_errors.append(f"{skill.get('skill')}.{copy_name}:not-object")
                continue
            computed_hash, rows, errors = canonical_tree(declared)
            skill_errors.extend(f"{skill.get('skill')}.{copy_name}:{e}" for e in errors)
            if declared.get("file_count") != len(rows):
                skill_errors.append(f"{skill.get('skill')}.{copy_name}:file_count")
            if declared.get("total_size_bytes") != sum(r["size_bytes"] for r in rows):
                skill_errors.append(f"{skill.get('skill')}.{copy_name}:total_size_bytes")
            if declared.get("tree_sha256") != computed_hash:
                skill_errors.append(f"{skill.get('skill')}.{copy_name}:tree_sha256")
            if declared.get("files") != rows:
                skill_errors.append(f"{skill.get('skill')}.{copy_name}:file-ledger")
            skill_md = next((r for r in rows if r["relative_path"] == "SKILL.md"), None)
            if not skill_md or declared.get("skill_md_sha256") != skill_md["sha256"]:
                skill_errors.append(f"{skill.get('skill')}.{copy_name}:skill_md_sha256")
            realized.append(
                [(r["relative_path"], r["size_bytes"], r["sha256"]) for r in rows]
            )
            tree_count += 1
        if len(realized) == 2 and realized[0] != realized[1]:
            skill_errors.append(f"{skill.get('skill')}:source-installed-difference")
    if len(skill_ledger.get("trees", [])) != 7 or tree_count != 14:
        skill_errors.append("skill-tree-count")
    add_check("skill_tree_replay", {"skills": 7, "trees": tree_count}, skill_errors)

    handoff_errors: list[str] = []
    if handoff.get("schema_version") != "collatz-phase-handoff/v1":
        handoff_errors.append("schema_version")
    if handoff.get("run_id") != RUN_ID:
        handoff_errors.append("run_id")
    if handoff.get("parent_run_ids") != [PARENT_RUN_ID]:
        handoff_errors.append("parent_run_ids")
    for label, record in handoff.get("primary_files", {}).items():
        handoff_errors.extend(file_ref_errors(record, f"handoff.{label}"))
    if digest(common_path) not in handoff.get("common_manifest_consumption_rule", ""):
        handoff_errors.append("common_manifest_consumption_rule")
    boundaries = handoff.get("phase_boundaries", {})
    if boundaries.get("P1_executed") is not False or boundaries.get("P2_executed") is not False:
        handoff_errors.append("P1/P2-execution-state")
    parent_run = handoff.get("repair_source", {})
    if parent_run.get("run_id") != PARENT_RUN_ID:
        handoff_errors.append("repair_source.run_id")
    for label in ("manifest", "common_manifest", "gate_attestation", "gate_attestation_sidecar"):
        handoff_errors.extend(file_ref_errors(parent_run.get(label), f"repair_source.{label}"))
    add_check(
        "handoff_references",
        {"primary_refs": len(handoff.get("primary_files", {}))},
        handoff_errors,
    )

    by_id = {
        record["artifact_id"]: Path(record["absolute_path"])
        for record in shared_inputs
        if isinstance(record, dict)
        and isinstance(record.get("artifact_id"), str)
        and isinstance(record.get("absolute_path"), str)
    }

    def text_for(artifact_id: str) -> str:
        path = by_id.get(artifact_id)
        return path.read_text(encoding="utf-8") if path and path.is_file() else ""

    g1_errors = []
    g1_errors += marker_errors(
        text_for("TARGET-NEGATION"),
        ["Z_{>0}", "R:", "C^k(n) = 1", "¬R", "∀ k ∈ Z_{≥0}"],
        "target",
    )
    g1_errors += marker_errors(
        text_for("MAP-CONVENTIONS"),
        ["C^0", "3n+1", "hitting", "shortcut", "odd-only"],
        "map",
    )
    add_gate(
        "G1",
        "Replayed target/map files lock positive integers, raw C, iteration, terminal hitting, R, and exact negation.",
        g1_errors,
    )

    g2_errors: list[str] = []
    node_path = by_id.get("NODE-LEDGER")
    rows: list[dict] = []
    if node_path and node_path.is_file():
        rows = list(csv.DictReader(io.StringIO(node_path.read_text(encoding="utf-8"))))
    else:
        g2_errors.append("node-ledger:missing")
    row_text = json.dumps(rows, ensure_ascii=False)
    for marker in ("R", "F1", "F1-X", "E1", "E2", "L13/16"):
        if marker not in row_text:
            g2_errors.append(f"node-ledger:missing:{marker}")
    dag_text = text_for("BASELINE-DAG")
    g2_errors += marker_errors(
        dag_text,
        ["R", "F1-X", "E1", "E2", "no-candidate", "local only"],
        "dag",
    )
    add_gate(
        "G2",
        "Replayed parent DAG/node ledger preserve all open nodes, D no-candidate, and L13/16 local-only.",
        g2_errors,
    )

    g3_errors = marker_errors(
        text_for("ROUTE-ARCHIVE"),
        ["minimum-CRT", "2^N-1", "strategy-blocked"],
        "route-archive",
    )
    g3_errors += marker_errors(
        text_for("ADVERSARIAL-SUITE"),
        ["2^N-1", "finite-to-infinite", "terminal", "NaN", "junk", "universal"],
        "adversarial-suite",
    )
    add_gate(
        "G3",
        "Replayed route archive and adversarial suite preserve scoped obstructions and mandatory falsifiers.",
        g3_errors,
    )

    g4_errors = marker_errors(
        text_for("CLAIM-POLICY"),
        ["generator", "Verifier", "Auditor", "Readiness", "Forbidden inferences"],
        "claim-policy",
    )
    g4_errors += marker_errors(
        text_for("ROLE-BUDGET-PLAN"),
        ["Mind", "P2", "detached validator", "not launched"],
        "role-plan",
    )
    add_gate(
        "G4",
        "Claim vocabulary and Discovery/Integration/Builder/Verifier/Auditor/Readiness authorities remain separated.",
        g4_errors,
    )

    environment = json.loads(text_for("ENVIRONMENT-PROBE") or "{}")
    g5_errors: list[str] = []
    if environment.get("installations_performed") is not False:
        g5_errors.append("installations_performed")
    if environment.get("solver_instances_executed") is not False:
        g5_errors.append("solver_instances_executed")
    if environment.get("lean_authoring_executed") is not False:
        g5_errors.append("lean_authoring_executed")
    if environment.get("lean_build_executed") is not False:
        g5_errors.append("lean_build_executed")
    g5_errors += file_ref_errors(environment.get("parent_probe"), "environment.parent_probe")
    current_checks = environment.get("current_spot_checks", {})
    if not isinstance(current_checks, dict) or not {
        "platform",
        "python",
        "c",
        "cxx",
        "lean",
        "lake",
        "lp",
        "sat_smt",
    } <= set(current_checks):
        g5_errors.append("current_spot_checks")
    add_gate(
        "G5",
        "Current targeted capability identities and explicit missing tools/non-actions are recorded; full parent probe replays.",
        g5_errors,
    )

    g6_errors = marker_errors(
        text_for("CYCLE-DECISION"),
        ["OBJ-001-F1X-MECHANISM-TRIAGE", "ALT-E", "ALT-P6", "ALT-D"],
        "cycle-decision",
    )
    add_gate(
        "G6",
        "The bounded objective and all alternatives are byte-identical parent evidence.",
        g6_errors,
    )

    g7_errors = schema_errors + common_ref_errors + handoff_errors + skill_errors
    brief_text = (root / "09_handoff/COMMON_BRIEF-v1.md").read_text(encoding="utf-8")
    g7_errors += marker_errors(
        brief_text,
        [
            "COLLATZ-P1P2-COMMON-BRIEF-v1-r02",
            "P1 prompt",
            "P2 specialist prompt",
            "Visibility and leakage policy",
            "P1 and P2 are not executed",
        ],
        "common-brief",
    )
    if common.get("common_brief", {}).get("absolute_path") != str(
        root / "09_handoff/COMMON_BRIEF-v1.md"
    ):
        g7_errors.append("common_brief:path-not-fresh-run")
    add_gate(
        "G7",
        "Fresh common envelope has exactly all eight authoritative top-level fields; run_id/shared_inputs, brief, policies, skill identities, handoff hash rule, and no-execution state replay.",
        g7_errors,
    )

    g8_errors = manifest_errors + sidecar_errors + set_errors + entry_errors + required_errors
    add_gate(
        "G8",
        "Fresh manifest/sidecar cover every substantive repair-run file except their two explicit exclusions.",
        g8_errors,
    )

    checker_rel = "05_tests/phase0_gate_validator.py"
    checker_entry = next(
        (e for e in entries if isinstance(e, dict) and e.get("path") == checker_rel), None
    )
    g9_errors = hygiene_errors.copy()
    if not checker_entry or checker_entry.get("sha256") != digest(root / checker_rel):
        g9_errors.append("checker-not-manifest-bound")
    add_gate(
        "G9",
        "Run is read-only, hygienic, final-identity bound, and replayed by the manifest-bound checker in a separate role.",
        g9_errors,
    )

    discrepancy_text = (root / "06_logs/discrepancies.md").read_text(encoding="utf-8")
    g10_errors = []
    g10_errors += marker_errors(
        discrepancy_text,
        [
            "Gate-critical unresolved discrepancy before detached validation: `none identified by the repair author`",
            "provenance drift",
            "no mathematical/DAG effect",
        ],
        "discrepancies",
    )
    detected_gate_critical = (
        g1_errors + g2_errors + g3_errors + g4_errors + g5_errors + g6_errors + g7_errors
    )
    if detected_gate_critical:
        g10_errors.append("detected-gate-critical-mismatch")
    add_gate(
        "G10",
        "All disclosed non-G7 gaps are scoped; independent checks detect no unresolved target/map/DAG/role-authority mismatch when this gate passes.",
        g10_errors,
    )

    failed_checks = [c["name"] for c in checks if c["status"] == "FAIL"]
    failed_gates = [g["id"] for g in gates if g["status"] == "FAIL"]
    ended = dt.datetime.now(dt.timezone.utc)
    checker_path = Path(__file__).resolve()
    output = {
        "schema_version": "collatz-phase0-detached-checker-result/v1",
        "checker": {
            "identity": "phase0-g7-repair-readonly-checker/v1",
            "absolute_path": str(checker_path),
            "size_bytes": checker_path.stat().st_size,
            "sha256": digest(checker_path),
        },
        "runtime": {
            "executable": sys.executable,
            "implementation": platform.python_implementation(),
            "version": platform.python_version(),
            "version_full": sys.version,
            "pythondontwritebytecode": os.environ.get("PYTHONDONTWRITEBYTECODE"),
        },
        "timing": {
            "started_at_utc": started.isoformat().replace("+00:00", "Z"),
            "ended_at_utc": ended.isoformat().replace("+00:00", "Z"),
            "duration_ms": round((time.monotonic() - t0) * 1000, 3),
        },
        "inputs": {
            "run_path": str(root),
            "manifest_path": str(manifest_path),
            "manifest_sha256": manifest_hash,
            "sidecar_path": str(sidecar_path),
            "sidecar_sha256": sidecar_hash,
        },
        "command": f"PYTHONDONTWRITEBYTECODE=1 {sys.executable} {checker_path} {root}",
        "checks": checks,
        "gates": gates,
        "failed_checks": failed_checks,
        "failed_gates": failed_gates,
        "result": "PASS" if not failed_checks and not failed_gates else "FAIL",
    }
    print(json.dumps(output, ensure_ascii=False, sort_keys=True, separators=(",", ":")))
    return 0 if output["result"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
