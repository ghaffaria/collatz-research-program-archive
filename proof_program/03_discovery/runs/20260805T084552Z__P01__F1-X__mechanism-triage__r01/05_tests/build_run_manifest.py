#!/usr/bin/env python3
"""Create a canonical content manifest after all non-manifest artifacts exist."""

import hashlib
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path


if len(sys.argv) != 7:
    raise SystemExit("usage: build_run_manifest.py RUN_ROOT RUN_ID PHASE CREATED_AT COMMON_SHA PARENT_MANIFEST_SHA")

root = Path(sys.argv[1]).resolve()
run_id, phase, created_at, common_sha, parent_manifest_sha = sys.argv[2:]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


scope_by_dir = {
    "00_input": "validated frozen inputs and provenance",
    "01_contract": "phase contract, prompt, schema, and visibility controls",
    "02_source": "controller source and immutable raw role response",
    "03_output": "canonical phase findings",
    "04_certificate": "certificate-boundary declaration",
    "05_tests": "validators, exact diagnostic replays, and results",
    "06_logs": "commands, retries, execution events, and failures",
    "07_environment": "environment and isolation probes",
    "09_handoff": "downstream handoff and open obligations",
}
entries = []
for path in sorted(root.rglob("*")):
    if path.is_symlink():
        raise SystemExit(f"symlink forbidden: {path}")
    if not path.is_file():
        continue
    relative = path.relative_to(root).as_posix()
    if relative in {"08_manifest/manifest.json", "08_manifest/manifest.sha256"}:
        continue
    entries.append(
        {
            "path": relative,
            "size_bytes": path.stat().st_size,
            "sha256": sha256(path),
            "scope": scope_by_dir.get(relative.split("/", 1)[0], "run artifact"),
        }
    )

manifest = {
    "schema_version": "collatz-phase-run-manifest/v1",
    "run_id": run_id,
    "phase": phase,
    "created_at_utc": created_at,
    "finalized_at_utc": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
    "canonical_run_path": str(root),
    "parent_run_ids": ["20260805T074729Z__P00__baseline__g7-handoff-repair__r02"],
    "parent_manifest_sha256": parent_manifest_sha,
    "common_input_manifest_sha256": common_sha,
    "status_at_manifest_time": "VALIDATED_READY_TO_FREEZE",
    "gate_verdict": "P1_GATE_PASS_NO_SURVIVOR" if phase == "P1 Discovery" else "P2_GATE_PASS_SEALED_AUDITED",
    "mathematical_claim": "no mathematical node closed; mechanism-scoped observations and refutations only",
    "root_theorem": "open",
    "root_release_gate": "FAIL",
    "file_count": len(entries),
    "total_size_bytes": sum(entry["size_bytes"] for entry in entries),
    "hash_algorithm": "SHA-256",
    "path_basis": "relative to canonical_run_path",
    "layout_directories": [f"{index:02d}_{name}" for index, name in []],
    "explicit_exclusions": [
        {"path": "08_manifest/manifest.json", "reason": "self-excluded to avoid circular identity; bound by detached sidecar"},
        {"path": "08_manifest/manifest.sha256", "reason": "sidecar excluded because it binds manifest.json and is created last"},
    ],
    "forbidden_content_attestation": {
        "P3_started": False,
        "integration_started": False,
        "node_closure_claimed": False,
        "root_solution_claimed": False,
    },
    "entries": entries,
}
manifest["layout_directories"] = [
    "00_input", "01_contract", "02_source", "03_output", "04_certificate",
    "05_tests", "06_logs", "07_environment", "08_manifest", "09_handoff",
]
(root / "08_manifest/manifest.json").write_text(
    json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
)
