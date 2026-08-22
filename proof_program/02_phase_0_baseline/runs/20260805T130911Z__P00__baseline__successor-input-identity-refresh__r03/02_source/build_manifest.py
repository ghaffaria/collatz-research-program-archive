#!/usr/bin/env python3
"""Create the canonical manifest and sidecar for the P0 refresh run."""

from __future__ import annotations

import hashlib
import json
import os
import stat
import sys
from datetime import datetime, timezone
from pathlib import Path


RUN_ID = "20260805T130911Z__P00__baseline__successor-input-identity-refresh__r03"
EXCLUDED = {"08_manifest/manifest.json", "08_manifest/manifest.sha256"}
FORBIDDEN_NODE_NAMES = {".DS_Store", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", ".venv", "venv", "node_modules"}
FORBIDDEN_SUFFIXES = {".pyc", ".pyo", ".swp", ".swo", ".tmp", ".temp", "~"}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def scope_for(relative: str) -> str:
    prefix = relative.split("/", 1)[0]
    return {
        "00_input": "frozen input, identity replay or immutable state snapshot",
        "01_contract": "frozen run contract or detached validation boundary",
        "02_source": "author-side reproducibility source; not mathematical proof code",
        "03_output": "operational identity assessment, policy application or frozen target card",
        "04_certificate": "certificate area intentionally empty; no certificate generated",
        "05_tests": "prefreeze, recursive or detached-checker validation evidence",
        "06_logs": "commands, failures and retries",
        "07_environment": "environment and read-only isolation capability evidence",
        "09_handoff": "successor envelope, handoff, open obligations or neutral gate candidate",
    }.get(prefix, "run artifact")


def identity(path: Path) -> dict[str, object]:
    return {"absolute_path": str(path.resolve()), "size_bytes": path.stat().st_size, "sha256": sha256(path)}


def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("usage: build_manifest.py <run-root>")
    run_root = Path(sys.argv[1]).resolve()
    if run_root.name != RUN_ID:
        raise SystemExit("run id mismatch")
    manifest_path = run_root / "08_manifest/manifest.json"
    sidecar_path = run_root / "08_manifest/manifest.sha256"
    if manifest_path.exists() or sidecar_path.exists():
        raise SystemExit("manifest or sidecar already exists; use a fresh run")

    symlinks = [str(path.relative_to(run_root)) for path in run_root.rglob("*") if path.is_symlink()]
    if symlinks:
        raise SystemExit(f"symlinks forbidden: {symlinks}")

    nonregular_nodes: list[str] = []
    forbidden_nodes: list[str] = []
    opaque_binary_files: list[str] = []
    for path in run_root.rglob("*"):
        relative = path.relative_to(run_root).as_posix()
        mode = path.lstat().st_mode
        if not (stat.S_ISREG(mode) or stat.S_ISDIR(mode)):
            nonregular_nodes.append(relative)
        if path.name in FORBIDDEN_NODE_NAMES or any(path.name.endswith(suffix) for suffix in FORBIDDEN_SUFFIXES):
            forbidden_nodes.append(relative)
        if path.is_file() and relative not in EXCLUDED and b"\x00" in path.read_bytes()[:8192]:
            opaque_binary_files.append(relative)
    if nonregular_nodes:
        raise SystemExit(f"nonregular nodes forbidden: {sorted(nonregular_nodes)}")
    if forbidden_nodes:
        raise SystemExit(f"cache/temp/build nodes forbidden: {sorted(forbidden_nodes)}")
    if opaque_binary_files:
        raise SystemExit(f"unidentified binary files forbidden: {sorted(opaque_binary_files)}")

    entries: list[dict[str, object]] = []
    hardlinks: list[str] = []
    for path in sorted(run_root.rglob("*"), key=lambda item: item.relative_to(run_root).as_posix()):
        if not path.is_file():
            continue
        relative = path.relative_to(run_root).as_posix()
        if relative in EXCLUDED:
            continue
        info = path.stat()
        if info.st_nlink != 1:
            hardlinks.append(relative)
        entries.append(
            {
                "path": relative,
                "size_bytes": info.st_size,
                "sha256": sha256(path),
                "scope": scope_for(relative),
            }
        )
    if hardlinks:
        raise SystemExit(f"hardlinks forbidden: {hardlinks}")

    handoff = json.loads((run_root / "09_handoff/handoff.json").read_text(encoding="utf-8"))
    snapshots = json.loads((run_root / "00_input/immutable_snapshot_inventory.json").read_text(encoding="utf-8"))
    snapshot_by_id = {item["artifact_id"]: item for item in snapshots["snapshots"]}
    manifest = {
        "schema_version": "collatz-phase-run-manifest/v1",
        "run_id": RUN_ID,
        "task_id": "OBJ-002A-P0-SUCCESSOR-INPUT-IDENTITY-REFRESH",
        "phase": "P0-successor-input-identity-refresh",
        "created_at_utc": "2026-08-05T13:09:11Z",
        "finalized_at_utc": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "canonical_run_path": str(run_root),
        "parent_run_ids": handoff["parent_run_ids"],
        "repair_scope": "operational successor input identity refresh only; no mathematical status change",
        "previous_program_state_sha256": snapshot_by_id["STATE-SNAPSHOT-program_state.json"]["sha256"],
        "previous_current_state_sha256": snapshot_by_id["STATE-SNAPSHOT-CURRENT_STATE.md"]["sha256"],
        "snapshot_bundle_sha256": snapshots["bundle_sha256"],
        "status_at_manifest_time": "PENDING_DETACHED_GATE",
        "mathematical_claim": "none-new; F1-X, F1 and R remain open",
        "predecessor_manifest_sha256": "e4fcfd4e7b0ef8a90a8aae151c718c220e3425b6f0f20f1dbed8cf961486b81f",
        "predecessor_gate_attestation_sha256": "fb161fe3252e38d68e84143a813d7a02222ceb4332537173af741c225eb9705d",
        "common_brief": identity(run_root / "09_handoff/COMMON_BRIEF-v1.md"),
        "common_input_manifest": identity(run_root / "09_handoff/COMMON_INPUT_MANIFEST-v1.json"),
        "target_card": identity(run_root / "03_output/P1_SUCCESSOR_TARGET_CARD-v1.md"),
        "handoff": identity(run_root / "09_handoff/handoff.json"),
        "gate_candidate": identity(run_root / "09_handoff/GATE_CANDIDATE.md"),
        "prefreeze_validation": identity(run_root / "05_tests/prefreeze_validation.json"),
        "file_count": len(entries),
        "total_size_bytes": sum(int(entry["size_bytes"]) for entry in entries),
        "hash_algorithm": "SHA-256",
        "path_basis": "relative to canonical_run_path",
        "layout_directories": [
            "00_input",
            "01_contract",
            "02_source",
            "03_output",
            "04_certificate",
            "05_tests",
            "06_logs",
            "07_environment",
            "08_manifest",
            "09_handoff",
        ],
        "explicit_exclusions": [
            {"path": "08_manifest/manifest.json", "reason": "self-excluded to avoid circular identity; bound by detached sidecar"},
            {"path": "08_manifest/manifest.sha256", "reason": "sidecar excluded because it binds manifest.json"},
        ],
        "forbidden_content_attestation": {
            "scan_performed": True,
            "cache_or_build_nodes": sorted(forbidden_nodes),
            "nonregular_nodes": sorted(nonregular_nodes),
            "opaque_binary_files": sorted(opaque_binary_files),
            "symlinks_in_run": sorted(symlinks),
            "hardlinks_in_run": sorted(hardlinks),
            "new_P1_P2_P3_P4_or_downstream_outputs_in_entries": False,
            "proof_generator_solver_lean_certificate_audit_or_readiness_outputs_in_entries": False,
        },
        "entries": entries,
    }
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    manifest_sha = sha256(manifest_path)
    sidecar_path.write_text(f"{manifest_sha}  manifest.json\n", encoding="utf-8")
    print(json.dumps({"manifest": identity(manifest_path), "sidecar": identity(sidecar_path), "file_count": len(entries)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
