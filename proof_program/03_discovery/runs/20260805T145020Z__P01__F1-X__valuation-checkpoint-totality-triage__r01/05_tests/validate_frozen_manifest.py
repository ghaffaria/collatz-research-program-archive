#!/usr/bin/env python3
"""Read-only exact-set replay of a frozen P1 successor manifest."""

from __future__ import annotations

import hashlib
import json
import os
import re
import stat
import sys
from pathlib import Path, PurePosixPath
from typing import Any


EXCLUDED_PATHS = {"08_manifest/manifest.json", "08_manifest/manifest.sha256"}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def safe_relative_path(relative: str) -> bool:
    path = PurePosixPath(relative)
    return bool(relative) and not path.is_absolute() and ".." not in path.parts and "." not in path.parts


def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("usage: validate_frozen_manifest.py RUN_ROOT")
    root = Path(sys.argv[1]).resolve(strict=True)
    manifest_path = root / "08_manifest/manifest.json"
    sidecar_path = root / "08_manifest/manifest.sha256"
    errors: list[str] = []

    if not manifest_path.is_file() or manifest_path.is_symlink():
        errors.append("manifest is missing or unsafe")
    if not sidecar_path.is_file() or sidecar_path.is_symlink():
        errors.append("manifest sidecar is missing or unsafe")
    if errors:
        print(json.dumps({"status": "FAIL", "errors": errors}, indent=2, sort_keys=True))
        return 1

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest_digest = sha256(manifest_path)
    expected_sidecar = f"{manifest_digest}  manifest.json\n"
    try:
        sidecar_bytes = sidecar_path.read_bytes()
        expected_sidecar_bytes = expected_sidecar.encode("ascii")
    except UnicodeEncodeError:
        errors.append("manifest digest cannot be represented in canonical ASCII sidecar")
        sidecar_bytes = b""
        expected_sidecar_bytes = b""
    if sidecar_bytes != expected_sidecar_bytes:
        errors.append("manifest sidecar bytes are not the exact canonical binding")

    if manifest.get("run_id") != root.name:
        errors.append("manifest run_id mismatch")
    if manifest.get("canonical_run_path") != str(root):
        errors.append("manifest canonical_run_path mismatch")
    if manifest.get("status_at_manifest_time") != "VALIDATED_READY_TO_FREEZE":
        errors.append("manifest was not created from a validated prefreeze state")
    if manifest.get("package_result") != "P1_SUCCESSOR_PACKAGE_PASS":
        errors.append("manifest package_result mismatch")
    if manifest.get("external_detached_gate_required") is not False or manifest.get("external_gate_artifact_created") is not False:
        errors.append("manifest invents or requires an external P1 gate")
    if manifest.get("explicit_exclusions") != [
        {"path": "08_manifest/manifest.json", "reason": "self-excluded to avoid circular identity; bound by sidecar"},
        {"path": "08_manifest/manifest.sha256", "reason": "created last and binds manifest.json"},
    ]:
        errors.append("manifest explicit exclusions are not exact")

    entries = manifest.get("entries")
    if not isinstance(entries, list):
        errors.append("manifest entries is not an array")
        entries = []
    manifest_paths: list[str] = []
    for index, entry in enumerate(entries):
        if not isinstance(entry, dict):
            errors.append(f"manifest entry {index} is not an object")
            continue
        relative = entry.get("path")
        if not isinstance(relative, str) or not safe_relative_path(relative):
            errors.append(f"unsafe manifest entry path at index {index}: {relative!r}")
            continue
        if relative in EXCLUDED_PATHS:
            errors.append(f"self-excluded path appears in content entries: {relative}")
        manifest_paths.append(relative)
    if manifest_paths != sorted(manifest_paths) or len(manifest_paths) != len(set(manifest_paths)):
        errors.append("manifest paths are not sorted and unique")

    actual_file_paths: list[str] = []
    actual_directory_paths: list[str] = []
    symlink_count = 0
    hardlink_violations = 0
    nonregular_count = 0
    writable_mode_count = 0
    writable_access_count = 0
    external_gate_paths: list[str] = []
    for path in [root, *root.rglob("*")]:
        info = path.lstat()
        relative = "." if path == root else path.relative_to(root).as_posix()
        lowered_name = path.name.casefold()
        if "gate_candidate" in lowered_name or "gate-attestation" in lowered_name or "external_gate" in lowered_name:
            external_gate_paths.append(relative)
        if stat.S_ISLNK(info.st_mode):
            symlink_count += 1
            errors.append(f"symlink forbidden in frozen run: {relative}")
            continue
        if stat.S_ISREG(info.st_mode):
            if path != root:
                actual_file_paths.append(relative)
            if info.st_nlink != 1:
                hardlink_violations += 1
                errors.append(f"multi-linked frozen file: {relative} (nlink={info.st_nlink})")
        elif stat.S_ISDIR(info.st_mode):
            if path != root:
                actual_directory_paths.append(relative)
        else:
            nonregular_count += 1
            errors.append(f"nonregular frozen node: {relative}")
        if info.st_mode & 0o222:
            writable_mode_count += 1
            errors.append(f"write mode bit remains set after freeze: {relative}")
        if os.access(path, os.W_OK):
            writable_access_count += 1
            errors.append(f"path remains writable by checker identity after freeze: {relative}")

    if external_gate_paths:
        errors.append(f"external P1 gate artifacts are forbidden: {sorted(external_gate_paths)}")

    actual_content_paths = sorted(set(actual_file_paths) - EXCLUDED_PATHS)
    if actual_content_paths != manifest_paths:
        missing = sorted(set(manifest_paths) - set(actual_content_paths))
        extra = sorted(set(actual_content_paths) - set(manifest_paths))
        errors.append(f"exact file-set mismatch; missing={missing}, extra={extra}")

    declared_directories = manifest.get("directories")
    if declared_directories is not None:
        if not isinstance(declared_directories, list) or declared_directories != sorted(actual_directory_paths):
            errors.append("exact directory-set mismatch")
    if manifest.get("directory_count") not in (None, len(actual_directory_paths)):
        errors.append("directory_count mismatch")

    total_size = 0
    content_set_digest = hashlib.sha256()
    entry_by_path = {entry.get("path"): entry for entry in entries if isinstance(entry, dict) and isinstance(entry.get("path"), str)}
    for relative in manifest_paths:
        entry = entry_by_path[relative]
        path = root / relative
        try:
            info = path.lstat()
        except FileNotFoundError:
            continue
        if not stat.S_ISREG(info.st_mode) or stat.S_ISLNK(info.st_mode):
            errors.append(f"manifest entry is not a regular file: {relative}")
            continue
        actual_sha = sha256(path)
        if entry.get("size_bytes") != info.st_size:
            errors.append(f"size mismatch: {relative}")
        if entry.get("sha256") != actual_sha:
            errors.append(f"SHA-256 mismatch: {relative}")
        total_size += info.st_size
        content_set_digest.update(f"{relative}\0{info.st_size}\0{actual_sha}\n".encode("utf-8"))

    if manifest.get("file_count") != len(entries):
        errors.append("manifest file_count mismatch")
    if manifest.get("total_size_bytes") != total_size:
        errors.append("manifest total_size_bytes mismatch")
    if manifest.get("content_set_sha256") != content_set_digest.hexdigest():
        errors.append("manifest content_set_sha256 mismatch")

    handoff_path = root / "09_handoff/handoff.json"
    response_candidates = [root / "02_source/worker_response.json", root / "02_source/p1_agent_response.json"]
    response_path = next((path for path in response_candidates if path.is_file()), None)
    if handoff_path.is_file() and response_path is not None:
        handoff = json.loads(handoff_path.read_text(encoding="utf-8"))
        response = json.loads(response_path.read_text(encoding="utf-8"))
        survivor_count = len(response.get("survivor_packets", []))
        expected_outcome = ("no-survivor", "one-survivor", "two-survivors")[survivor_count] if survivor_count in (0, 1, 2) else None
        if manifest.get("survivor_count") != survivor_count or manifest.get("cycle_outcome") != expected_outcome:
            errors.append("manifest outcome does not match worker response")
        if handoff.get("survivor_count") != survivor_count or handoff.get("cycle_outcome") != expected_outcome:
            errors.append("handoff outcome does not match worker response")
        if survivor_count == 0:
            if manifest.get("gate_verdict") != "P1_GATE_PASS_NO_SURVIVOR" or handoff.get("gate_verdict") != "P1_GATE_PASS_NO_SURVIVOR":
                errors.append("zero-survivor package lacks the existing gate verdict")
        elif "gate_verdict" in manifest or "gate_verdict" in handoff:
            errors.append("survivor package invents a gate verdict")
    else:
        errors.append("handoff or worker response is missing from frozen run")

    report = {
        "schema_version": "collatz-p1-successor-frozen-manifest-replay/v1",
        "status": "PASS" if not errors else "FAIL",
        "errors": errors,
        "run_id": manifest.get("run_id"),
        "manifest_sha256": manifest_digest,
        "manifest_size_bytes": manifest_path.stat().st_size,
        "sidecar_sha256": sha256(sidecar_path),
        "sidecar_size_bytes": sidecar_path.stat().st_size,
        "file_count": len(actual_content_paths),
        "directory_count": len(actual_directory_paths),
        "symlink_count": symlink_count,
        "hardlink_violation_count": hardlink_violations,
        "nonregular_node_count": nonregular_count,
        "writable_mode_path_count": writable_mode_count,
        "writable_access_path_count": writable_access_count,
        "external_gate_artifact_count": len(external_gate_paths),
        "exact_file_set": actual_content_paths == manifest_paths,
        "root_writable": os.access(root, os.W_OK),
        "checker": {
            "absolute_path": str(Path(__file__).resolve(strict=True)),
            "size_bytes": Path(__file__).resolve(strict=True).stat().st_size,
            "sha256": sha256(Path(__file__).resolve(strict=True)),
            "python_executable": sys.executable,
            "python_version": sys.version.replace("\n", " "),
            "argv": sys.argv,
        },
        "mathematical_verdict_issued": False,
        "external_gate_verdict_issued": False,
        "registry_state_mutation_performed": False,
    }
    print(json.dumps(report, indent=2, sort_keys=True, ensure_ascii=False))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
