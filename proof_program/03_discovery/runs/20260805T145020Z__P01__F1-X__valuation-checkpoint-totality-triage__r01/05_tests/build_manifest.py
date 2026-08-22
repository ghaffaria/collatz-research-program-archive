#!/usr/bin/env python3
"""Build the exact content manifest for a validated P1 successor run."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import stat
import tempfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Any


EXCLUDED_PATHS = {"08_manifest/manifest.json", "08_manifest/manifest.sha256"}
LAYOUT_DIRECTORIES = [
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
]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def atomic_write_json(path: Path, value: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() or path.is_symlink():
        info = path.lstat()
        if not stat.S_ISREG(info.st_mode) or stat.S_ISLNK(info.st_mode) or info.st_nlink != 1:
            raise ValueError(f"refusing to overwrite unsafe manifest path: {path}")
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


def run_created_at(run_id: str) -> str:
    match = re.match(r"^(\d{8}T\d{6}Z)__", run_id)
    if not match:
        raise ValueError("run ID does not begin with a canonical UTC timestamp")
    parsed = datetime.strptime(match.group(1), "%Y%m%dT%H%M%SZ").replace(tzinfo=timezone.utc)
    return parsed.isoformat().replace("+00:00", "Z")


def safe_relative_path(relative: str) -> bool:
    path = PurePosixPath(relative)
    return bool(relative) and not path.is_absolute() and ".." not in path.parts and "." not in path.parts


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_root", type=Path)
    parser.add_argument("output_json", nargs="?", type=Path)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = args.run_root.resolve(strict=True)
    output_path = (args.output_json or root / "08_manifest/manifest.json").resolve()
    if output_path != (root / "08_manifest/manifest.json").resolve():
        raise ValueError("canonical manifest output must be 08_manifest/manifest.json")
    sidecar_path = root / "08_manifest/manifest.sha256"
    if sidecar_path.exists() or sidecar_path.is_symlink():
        raise ValueError("manifest sidecar already exists; it must be created last")

    premanifest_path = root / "05_tests/premanifest_validation.json"
    handoff_path = root / "09_handoff/handoff.json"
    response_candidates = [root / "02_source/worker_response.json", root / "02_source/p1_agent_response.json"]
    response_path = next((path for path in response_candidates if path.is_file() and not path.is_symlink()), None)
    if response_path is None:
        raise FileNotFoundError("worker response is missing")
    premanifest = read_json(premanifest_path)
    handoff = read_json(handoff_path)
    response = read_json(response_path)
    if premanifest.get("status") != "PASS" or premanifest.get("ready_to_manifest") is not True:
        raise ValueError("premanifest validation is not PASS/ready_to_manifest")
    if handoff.get("run_id") != root.name:
        raise ValueError("handoff run_id mismatch")
    if response.get("metadata", {}).get("run_id") != root.name:
        raise ValueError("worker response run_id mismatch")

    survivor_count = len(response.get("survivor_packets", []))
    if survivor_count not in (0, 1, 2):
        raise ValueError("survivor count is outside 0-2")
    cycle_outcome = ("no-survivor", "one-survivor", "two-survivors")[survivor_count]
    if handoff.get("package_result") != "P1_SUCCESSOR_PACKAGE_PASS":
        raise ValueError("handoff package_result is not P1_SUCCESSOR_PACKAGE_PASS")
    if handoff.get("survivor_count") != survivor_count or handoff.get("cycle_outcome") != cycle_outcome:
        raise ValueError("handoff outcome does not match the worker result")
    if survivor_count == 0 and handoff.get("gate_verdict") != "P1_GATE_PASS_NO_SURVIVOR":
        raise ValueError("zero-survivor handoff lacks the existing gate vocabulary")
    if survivor_count > 0 and "gate_verdict" in handoff:
        raise ValueError("a survivor handoff must not invent a P1 gate verdict")

    for directory in LAYOUT_DIRECTORIES:
        path = root / directory
        if not path.is_dir() or path.is_symlink():
            raise ValueError(f"missing or unsafe layout directory: {directory}")

    scope_by_directory = {
        "00_input": "controller-validated frozen input identities and provenance",
        "01_contract": "outcome-neutral P1 contract, role, schema, and isolation policy",
        "02_source": "controller source and immutable raw worker response",
        "03_output": "mechanically materialized discovery outputs",
        "04_certificate": "explicit no-certificate boundary",
        "05_tests": "exact replays, validators, and validation reports",
        "06_logs": "commands, attempts, failures, events, and resource accounting",
        "07_environment": "runtime and worker-isolation capability evidence",
        "09_handoff": "P1 handoff and open obligations",
    }

    entries: list[dict[str, Any]] = []
    directories: list[str] = []
    for path in sorted(root.rglob("*"), key=lambda value: value.relative_to(root).as_posix()):
        info = path.lstat()
        relative = path.relative_to(root).as_posix()
        if stat.S_ISLNK(info.st_mode):
            raise ValueError(f"symlink forbidden: {relative}")
        if stat.S_ISDIR(info.st_mode):
            directories.append(relative)
            continue
        if not stat.S_ISREG(info.st_mode):
            raise ValueError(f"nonregular node forbidden: {relative}")
        if info.st_nlink != 1:
            raise ValueError(f"multi-linked file forbidden: {relative}")
        if relative in EXCLUDED_PATHS:
            continue
        if not safe_relative_path(relative):
            raise ValueError(f"unsafe manifest-relative path: {relative}")
        entries.append(
            {
                "path": relative,
                "size_bytes": info.st_size,
                "sha256": sha256(path),
                "scope": scope_by_directory.get(relative.split("/", 1)[0], "run artifact"),
            }
        )

    directories = sorted(directories)
    paths = [entry["path"] for entry in entries]
    if paths != sorted(paths) or len(paths) != len(set(paths)):
        raise ValueError("manifest paths are not a unique sorted exact set")
    content_set_digest = hashlib.sha256()
    for entry in entries:
        content_set_digest.update(
            f"{entry['path']}\0{entry['size_bytes']}\0{entry['sha256']}\n".encode("utf-8")
        )

    parent_manifest_sha256 = handoff.get("parent_manifest_sha256")
    if not isinstance(parent_manifest_sha256, str):
        raise ValueError("handoff lacks the authoritative current P0 refresh parent manifest identity")
    if not re.fullmatch(r"[0-9a-f]{64}", parent_manifest_sha256):
        raise ValueError("handoff parent_manifest_sha256 is not a SHA-256 digest")

    manifest: dict[str, Any] = {
        "schema_version": "collatz-phase-run-manifest/v1",
        "run_id": root.name,
        "phase": "P1 Discovery",
        "branch_id": handoff.get("branch_id"),
        "node_id": handoff.get("node_id"),
        "objective_id": handoff.get("objective_id"),
        "created_at_utc": run_created_at(root.name),
        "finalized_at_utc": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "canonical_run_path": str(root),
        "parent_run_ids": handoff.get("parent_run_ids", []),
        "parent_manifest_sha256": parent_manifest_sha256,
        "common_input_manifest_sha256": handoff.get("common_manifest_sha256"),
        "target_card_sha256": handoff.get("target_statement", {}).get("target_card", {}).get("sha256"),
        "status_at_manifest_time": "VALIDATED_READY_TO_FREEZE",
        "package_result": "P1_SUCCESSOR_PACKAGE_PASS",
        "cycle_outcome": cycle_outcome,
        "survivor_count": survivor_count,
        "mathematical_claim": "no mathematical node closed; P1 discovery outputs remain author-candidate evidence",
        "mathematical_state": {
            "F1-X": "open",
            "F1": "open",
            "R": "open",
            "proof_candidate": "none",
            "root_release_gate": "FAIL",
        },
        "external_detached_gate_required": False,
        "external_gate_artifact_created": False,
        "file_count": len(entries),
        "directory_count": len(directories),
        "directories": directories,
        "total_size_bytes": sum(entry["size_bytes"] for entry in entries),
        "content_set_sha256": content_set_digest.hexdigest(),
        "hash_algorithm": "SHA-256",
        "path_basis": "relative to canonical_run_path",
        "layout_directories": LAYOUT_DIRECTORIES,
        "explicit_exclusions": [
            {"path": "08_manifest/manifest.json", "reason": "self-excluded to avoid circular identity; bound by sidecar"},
            {"path": "08_manifest/manifest.sha256", "reason": "created last and binds manifest.json"},
        ],
        "forbidden_content_attestation": {
            "P2_started": False,
            "P3_admissible": False,
            "P3_started": False,
            "P4_started": False,
            "integration_started": False,
            "node_closure_claimed": False,
            "root_solution_claimed": False,
            "external_P1_gate_created": False,
        },
        "validation_bindings": {
            "premanifest_validation": {
                "path": "05_tests/premanifest_validation.json",
                "size_bytes": premanifest_path.stat().st_size,
                "sha256": sha256(premanifest_path),
            },
            "worker_output_validation": {
                "path": "05_tests/worker_output_validation.json",
                "size_bytes": (root / "05_tests/worker_output_validation.json").stat().st_size,
                "sha256": sha256(root / "05_tests/worker_output_validation.json"),
            },
            "exact_falsifier_replay": {
                "path": "05_tests/exact_falsifier_replay.json",
                "size_bytes": (root / "05_tests/exact_falsifier_replay.json").stat().st_size,
                "sha256": sha256(root / "05_tests/exact_falsifier_replay.json"),
            },
        },
        "entries": entries,
    }
    if survivor_count == 0:
        manifest["gate_verdict"] = "P1_GATE_PASS_NO_SURVIVOR"

    atomic_write_json(output_path, manifest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
