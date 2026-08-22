#!/usr/bin/env python3
"""Read-only validation of the P0 common bundle and one pinned role tree."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--expected-manifest-sha256", required=True)
    parser.add_argument("--skill-ledger", type=Path, required=True)
    parser.add_argument("--skill", required=True)
    args = parser.parse_args()

    errors: list[str] = []
    manifest_sha = digest(args.manifest)
    if manifest_sha != args.expected_manifest_sha256:
        errors.append("common manifest SHA-256 mismatch")
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    expected_keys = {
        "schema_version",
        "run_id",
        "common_brief",
        "shared_inputs",
        "visibility_policy",
        "leakage_policy",
        "acceptance_policy",
        "source_cutoff",
    }
    if set(manifest) != expected_keys:
        errors.append("common manifest top-level field set mismatch")

    records = [dict(artifact_id="COMMON-BRIEF", **manifest["common_brief"])] + manifest["shared_inputs"]
    seen_paths: set[str] = set()
    seen_ids: set[str] = set()
    validated: list[dict[str, object]] = []
    for record in records:
        path = Path(record["absolute_path"])
        item_errors: list[str] = []
        if record["absolute_path"] in seen_paths:
            item_errors.append("duplicate path")
        if record["artifact_id"] in seen_ids:
            item_errors.append("duplicate artifact_id")
        seen_paths.add(record["absolute_path"])
        seen_ids.add(record["artifact_id"])
        if not path.is_file() or path.is_symlink():
            item_errors.append("not a regular non-symlink file")
            actual_size = None
            actual_sha = None
        else:
            actual_size = path.stat().st_size
            actual_sha = digest(path)
            if actual_size != record["size_bytes"]:
                item_errors.append("size mismatch")
            if actual_sha != record["sha256"]:
                item_errors.append("SHA-256 mismatch")
        errors.extend(f"{record['artifact_id']}: {message}" for message in item_errors)
        validated.append(
            {
                "artifact_id": record["artifact_id"],
                "absolute_path": str(path),
                "declared_size_bytes": record["size_bytes"],
                "actual_size_bytes": actual_size,
                "declared_sha256": record["sha256"],
                "actual_sha256": actual_sha,
                "status": "PASS" if not item_errors else "FAIL",
            }
        )

    ledger = json.loads(args.skill_ledger.read_text(encoding="utf-8"))
    matches = [entry for entry in ledger["trees"] if entry["skill"] == args.skill]
    if len(matches) != 1:
        errors.append("role skill missing or duplicated in skill ledger")
        skill_result = {"status": "FAIL"}
    else:
        pinned = matches[0]["installed"]
        root = Path(pinned["absolute_path"])
        rows: list[bytes] = []
        skill_errors: list[str] = []
        for file_record in sorted(pinned["files"], key=lambda item: item["relative_path"]):
            path = root / file_record["relative_path"]
            if not path.is_file() or path.is_symlink():
                skill_errors.append(f"missing/nonregular: {file_record['relative_path']}")
                continue
            actual_sha = digest(path)
            actual_size = path.stat().st_size
            if actual_sha != file_record["sha256"] or actual_size != file_record["size_bytes"]:
                skill_errors.append(f"identity mismatch: {file_record['relative_path']}")
            rows.append(f"{actual_sha}  {actual_size}  {file_record['relative_path']}\n".encode())
        tree_sha = hashlib.sha256(b"".join(rows)).hexdigest()
        if tree_sha != pinned["tree_sha256"]:
            skill_errors.append("tree SHA-256 mismatch")
        errors.extend(f"skill {args.skill}: {message}" for message in skill_errors)
        skill_result = {
            "skill": args.skill,
            "absolute_path": str(root),
            "declared_tree_sha256": pinned["tree_sha256"],
            "actual_tree_sha256": tree_sha,
            "file_count": len(pinned["files"]),
            "status": "PASS" if not skill_errors else "FAIL",
        }

    result = {
        "schema_version": "collatz-input-validation/v1",
        "manifest_path": str(args.manifest.resolve()),
        "manifest_sha256": manifest_sha,
        "common_records_expected": len(records),
        "common_records_passed": sum(item["status"] == "PASS" for item in validated),
        "total_common_bytes": sum(item["actual_size_bytes"] or 0 for item in validated),
        "records": validated,
        "role_skill": skill_result,
        "errors": errors,
        "overall": "PASS" if not errors else "FAIL",
    }
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
