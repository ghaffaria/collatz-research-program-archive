#!/usr/bin/env python3
"""Freeze and independently replay the literature-refresh package."""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path


ROOT = Path("[LOCAL_PROJECT_ROOT]/proof_program")
RUN = ROOT / "01_knowledge_base/literature_refresh/runs/20260813T084539Z__KB__literature-refresh__chang-v6-crosswalk__r01"
MANIFEST = RUN / "08_manifest/manifest.json"
SIDECAR = RUN / "08_manifest/manifest.sha256"
SOURCE_HASHES = RUN / "03_output/intake/SOURCE_HASHES.sha256"
FREEZE = RUN / "08_manifest/FREEZE.json"
REPLAY = RUN / "09_handoff/POSTFREEZE_READ_ONLY_REPLAY.json"


def sha(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_once(path: Path, text: str) -> None:
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    descriptor = os.open(path, flags, 0o444)
    with os.fdopen(descriptor, "w", encoding="utf-8") as stream:
        stream.write(text)
        stream.flush()
        os.fsync(stream.fileno())


def included_files() -> list[Path]:
    excluded = {MANIFEST, SIDECAR, FREEZE, REPLAY}
    return [
        path for path in sorted(RUN.rglob("*"))
        if path.is_file()
        and path not in excluded
        and "__pycache__" not in path.parts
        and path.name != ".DS_Store"
    ]


if any(path.exists() for path in (MANIFEST, SIDECAR, FREEZE, REPLAY)):
    raise SystemExit("PACKAGE_ALREADY_FROZEN_REFUSE_OVERWRITE")

source_rows = []
for path in sorted((RUN / "00_input").rglob("*")):
    if path.is_file() and path.name != ".DS_Store":
        source_rows.append(f"{sha(path)}  {path.relative_to(RUN).as_posix()}")
write_once(SOURCE_HASHES, "\n".join(source_rows) + "\n")

rows = []
for path in included_files():
    rows.append({
        "path": path.relative_to(RUN).as_posix(),
        "sha256": sha(path),
        "size_bytes": path.stat().st_size,
    })
manifest = {
    "schema_version": "collatz-literature-refresh-manifest/v1",
    "run_id": RUN.name,
    "created_at_utc": "2026-08-13T09:50:00Z",
    "file_count": len(rows),
    "files": rows,
    "package_semantics": {
        "identity_and_provenance_validity_only": True,
        "mathematical_claims_auto_validated": False,
        "historical_runs_modified": False,
        "secrets_included": False,
    },
}
write_once(MANIFEST, json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
manifest_hash = sha(MANIFEST)
write_once(SIDECAR, f"{manifest_hash}  manifest.json\n")
freeze = {
    "schema_version": "collatz-literature-refresh-freeze/v1",
    "run_id": RUN.name,
    "frozen_at_utc": "2026-08-13T09:50:00Z",
    "manifest_path": str(MANIFEST.relative_to(ROOT)),
    "manifest_sha256": manifest_hash,
    "manifest_sidecar_sha256": sha(SIDECAR),
    "frozen_file_count": len(rows),
    "freeze_rule": "Do not alter this run. Any correction requires a fresh versioned run.",
}
write_once(FREEZE, json.dumps(freeze, ensure_ascii=False, indent=2, sort_keys=True) + "\n")

# Detached read-only replay: no file inside the manifested set may be missing or drifted.
loaded = json.loads(MANIFEST.read_text(encoding="utf-8"))
failures = []
for row in loaded["files"]:
    path = RUN / row["path"]
    if not path.is_file():
        failures.append({"path": row["path"], "reason": "missing"})
    elif path.stat().st_size != row["size_bytes"]:
        failures.append({"path": row["path"], "reason": "size-mismatch"})
    elif sha(path) != row["sha256"]:
        failures.append({"path": row["path"], "reason": "sha256-mismatch"})
sidecar_ok = SIDECAR.read_text(encoding="utf-8").split()[0] == sha(MANIFEST)
replay = {
    "schema_version": "collatz-literature-refresh-postfreeze-replay/v1",
    "replayed_at_utc": "2026-08-13T09:50:01Z",
    "manifest_sha256": sha(MANIFEST),
    "checked_file_count": len(loaded["files"]),
    "sidecar_match": sidecar_ok,
    "failures": failures,
    "read_only_validation": True,
    "mathematical_correctness_claimed": False,
    "result": "PASS" if sidecar_ok and not failures else "FAIL",
}
write_once(REPLAY, json.dumps(replay, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
print("PACKAGE_FROZEN", manifest_hash, replay["result"], len(rows))
raise SystemExit(0 if replay["result"] == "PASS" else 1)
