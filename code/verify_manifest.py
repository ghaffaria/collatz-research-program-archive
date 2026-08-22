#!/usr/bin/env python3
"""Independent fail-closed verifier for a public source manifest."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify(root: Path, manifest_path: Path) -> dict[str, int]:
    root = root.resolve()
    manifest_path = manifest_path.resolve()
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    records = data.get("files")
    if not isinstance(records, list):
        raise ValueError("manifest files must be a list")
    if data.get("manifest_self_exclusion") is not True:
        raise ValueError("manifest self-exclusion must be explicit")
    expected_ephemeral = [".DS_Store", "._*", "__pycache__/"]
    if data.get("ephemeral_exclusions") != expected_ephemeral:
        raise ValueError("ephemeral exclusions must be explicit and exact")

    manifest_rel = manifest_path.relative_to(root).as_posix()
    sidecar_rel = data.get("sidecar_path")
    if not isinstance(sidecar_rel, str):
        raise ValueError("sidecar_path must be declared")
    sidecar_posix = PurePosixPath(sidecar_rel)
    if sidecar_posix.is_absolute() or ".." in sidecar_posix.parts:
        raise ValueError("sidecar_path must be a safe repository-relative path")
    excluded = {manifest_rel, sidecar_rel}

    sidecar_path = root / sidecar_rel
    if not sidecar_path.is_file() or sidecar_path.is_symlink():
        raise ValueError("manifest sidecar must be a regular file")
    expected_sidecar = f"{sha256_file(manifest_path)}  {manifest_rel}\n"
    if sidecar_path.read_text(encoding="utf-8") != expected_sidecar:
        raise ValueError("manifest sidecar hash or path mismatch")

    declared: dict[str, dict[str, object]] = {}
    for record in records:
        if not isinstance(record, dict):
            raise ValueError("manifest record must be an object")
        for field in ("relative_path", "size_bytes", "sha256", "classification", "source_relation"):
            if field not in record:
                raise ValueError(f"manifest record missing {field}")
        rel = record["relative_path"]
        if not isinstance(rel, str):
            raise ValueError("relative_path must be text")
        posix = PurePosixPath(rel)
        if posix.is_absolute() or ".." in posix.parts or rel in excluded:
            raise ValueError(f"unsafe or self-referential path: {rel}")
        if rel in declared:
            raise ValueError(f"duplicate manifest path: {rel}")
        size = record["size_bytes"]
        digest = record["sha256"]
        if isinstance(size, bool) or not isinstance(size, int) or size < 0:
            raise ValueError(f"invalid size: {rel}")
        if not isinstance(digest, str) or re.fullmatch(r"[0-9a-f]{64}", digest) is None:
            raise ValueError(f"invalid sha256: {rel}")
        if not isinstance(record["classification"], str) or not isinstance(record["source_relation"], str):
            raise ValueError(f"invalid provenance fields: {rel}")
        declared[rel] = record

    for path in root.rglob("*"):
        relative = path.relative_to(root)
        if ".git" not in relative.parts and path.is_symlink():
            raise ValueError(f"symbolic links are forbidden: {relative.as_posix()}")

    actual = {
        path.relative_to(root).as_posix()
        for path in root.rglob("*")
        if path.is_file() and ".git" not in path.relative_to(root).parts
        and "__pycache__" not in path.relative_to(root).parts
        and path.name != ".DS_Store"
        and not path.name.startswith("._")
        and path.relative_to(root).as_posix() not in excluded
    }
    if actual != set(declared):
        missing = sorted(actual - set(declared))
        extra = sorted(set(declared) - actual)
        raise ValueError(f"manifest path mismatch: missing={missing[:5]}, extra={extra[:5]}")

    total = 0
    for rel, record in declared.items():
        path = root / rel
        if path.is_symlink():
            raise ValueError(f"symbolic links are forbidden: {rel}")
        size = path.stat().st_size
        if size != record["size_bytes"]:
            raise ValueError(f"size mismatch: {rel}")
        if sha256_file(path) != record["sha256"]:
            raise ValueError(f"sha256 mismatch: {rel}")
        total += size
    if data.get("file_count") != len(records) or data.get("total_bytes") != total:
        raise ValueError("manifest summary mismatch")
    return {"file_count": len(records), "total_bytes": total}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        result = verify(args.root, args.manifest)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"PUBLIC_MANIFEST_FAIL: {exc}", file=sys.stderr)
        return 1
    print(json.dumps({"status": "PUBLIC_MANIFEST_PASS", **result}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
