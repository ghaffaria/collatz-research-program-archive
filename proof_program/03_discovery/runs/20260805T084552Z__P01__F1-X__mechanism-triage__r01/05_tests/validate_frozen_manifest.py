#!/usr/bin/env python3
"""Read-only validation of a frozen run manifest and detached sidecar."""

import hashlib
import json
import os
import stat
import sys
from pathlib import Path


if len(sys.argv) != 2:
    raise SystemExit("usage: validate_frozen_manifest.py RUN_ROOT")

root = Path(sys.argv[1]).resolve()
manifest_path = root / "08_manifest/manifest.json"
sidecar_path = root / "08_manifest/manifest.sha256"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


errors = []
manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
expected_sidecar = f"{sha256(manifest_path)}  manifest.json"
if sidecar_path.read_text(encoding="utf-8").strip() != expected_sidecar:
    errors.append("manifest sidecar mismatch")
paths = [entry["path"] for entry in manifest["entries"]]
if paths != sorted(paths) or len(paths) != len(set(paths)):
    errors.append("manifest paths unsorted or duplicated")
for entry in manifest["entries"]:
    path = root / entry["path"]
    if not path.is_file() or path.is_symlink():
        errors.append(f"missing/nonregular entry: {entry['path']}")
        continue
    if path.stat().st_size != entry["size_bytes"]:
        errors.append(f"size mismatch: {entry['path']}")
    if sha256(path) != entry["sha256"]:
        errors.append(f"hash mismatch: {entry['path']}")
if manifest["file_count"] != len(manifest["entries"]):
    errors.append("file_count mismatch")
if manifest["total_size_bytes"] != sum(entry["size_bytes"] for entry in manifest["entries"]):
    errors.append("total_size_bytes mismatch")
if os.access(root, os.W_OK):
    errors.append("run root remains writable")
if errors:
    print(json.dumps({"status": "FAIL", "errors": errors}, indent=2))
    raise SystemExit(1)
print(json.dumps({"status": "PASS", "run_id": manifest["run_id"], "file_count": manifest["file_count"], "manifest_sha256": sha256(manifest_path), "sidecar": expected_sidecar, "root_writable": False}, indent=2))
