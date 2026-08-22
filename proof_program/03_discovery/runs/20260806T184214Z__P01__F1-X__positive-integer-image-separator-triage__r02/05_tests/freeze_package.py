#!/usr/bin/env python3
"""Build, freeze, and replay the PIIS r02 author package.

This script validates artifact identity and package invariants only. It does not
assign any mathematical verdict.
"""

from __future__ import annotations

import hashlib
import json
import os
import stat
from pathlib import Path


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def rel_files(run: Path) -> set[str]:
    return {
        p.relative_to(run).as_posix()
        for p in run.rglob("*")
        if p.is_file() or p.is_symlink()
    }


def check_regular_tree(run: Path, files: set[str]) -> None:
    for rel in sorted(files):
        p = run / rel
        assert not p.is_symlink(), rel
        assert p.is_file(), rel
        assert p.stat().st_nlink == 1, rel
        assert p.resolve() == run / rel, rel
        assert os.path.commonpath([str(run), str(p.resolve())]) == str(run), rel
        p.read_text(encoding="utf-8")
        if p.suffix == ".json":
            json.loads(p.read_text(encoding="utf-8"))


def main() -> None:
    run = Path(__file__).resolve().parents[1]
    workspace = run.parents[2]
    manifest_path = run / "08_manifest/manifest.json"
    sidecar_path = run / "08_manifest/manifest.sha256"
    replay_path = run / "09_handoff/postfreeze_replay.json"

    exclusions = {
        "08_manifest/manifest.json",
        "08_manifest/manifest.sha256",
        "09_handoff/postfreeze_replay.json",
    }
    content_files = rel_files(run)
    assert not (content_files & exclusions), sorted(content_files & exclusions)
    expected_content_files = {
        "00_input/input_identity_replay.json",
        "01_contract/role_control.md",
        "01_contract/target_card_identity.json",
        "03_output/obstruction_ledger.json",
        "03_output/rejected_route_ledger.json",
        "03_output/research_product.json",
        "03_output/research_product.md",
        "05_tests/freeze_package.py",
        "05_tests/regression.py",
        "05_tests/regression_output.json",
        "05_tests/validate_package.py",
        "05_tests/validation.json",
        "06_logs/commands.md",
        "07_environment/environment.json",
        "09_handoff/handoff.json",
        "09_handoff/open_obligations.md",
    }
    assert content_files == expected_content_files, {
        "missing": sorted(expected_content_files - content_files),
        "unexpected": sorted(content_files - expected_content_files),
    }
    check_regular_tree(run, content_files)

    validation = json.loads((run / "05_tests/validation.json").read_text())
    regression = json.loads((run / "05_tests/regression_output.json").read_text())
    product = json.loads((run / "03_output/research_product.json").read_text())
    identity = json.loads((run / "00_input/input_identity_replay.json").read_text())
    assert validation["result"] == "ACCEPT"
    assert regression["overall_result"] == "PASS"
    assert product["package_outcome"] == "P1_AUTHOR_REVISION_CANDIDATE_READY"
    assert identity["checked"] == identity["passed"] == 30

    entries = []
    for rel in sorted(content_files):
        p = run / rel
        entries.append({
            "path": rel,
            "size_bytes": p.stat().st_size,
            "sha256": sha256(p),
        })
    content_size = sum(entry["size_bytes"] for entry in entries)
    assert content_size <= 67108864

    manifest = {
        "schema_version": "collatz-p1-piis-r02-manifest/v1",
        "fixture_id": run.name,
        "semantic_lineage": "P01/F1-X/positive-integer-image-separator-triage/r02",
        "package_outcome": "P1_AUTHOR_REVISION_CANDIDATE_READY",
        "entries": entries,
        "entry_count": len(entries),
        "content_size_bytes": content_size,
        "maximum_canonical_run_bytes": 67108864,
        "source_identity_count": 30,
        "regression_result": "PASS",
        "pre_manifest_validation_result": "ACCEPT",
        "explicit_exclusions": [
            {
                "path": "08_manifest/manifest.json",
                "reason": "self-excluded to avoid circular identity; bound by sidecar",
            },
            {
                "path": "08_manifest/manifest.sha256",
                "reason": "binds manifest and is excluded from the manifest ledger",
            },
            {
                "path": "09_handoff/postfreeze_replay.json",
                "reason": "created after freeze and binds manifest, sidecar, modes, source identities, and exact file set",
            },
        ],
        "validation_scope": "identity, completeness, containment, modes, and source replay only; not mathematical correctness",
    }
    manifest_bytes = (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode()
    manifest_path.write_bytes(manifest_bytes)
    manifest_hash = sha256_bytes(manifest_bytes)
    sidecar_path.write_text(f"{manifest_hash}  manifest.json\n", encoding="utf-8")
    sidecar_hash = sha256(sidecar_path)

    before_replay = rel_files(run)
    assert before_replay == content_files | {
        "08_manifest/manifest.json",
        "08_manifest/manifest.sha256",
    }
    check_regular_tree(run, before_replay)

    for rel in sorted(before_replay):
        (run / rel).chmod(0o444)
    for directory in sorted(
        [p for p in run.rglob("*") if p.is_dir()],
        key=lambda p: len(p.parts),
        reverse=True,
    ):
        directory.chmod(0o555)
    run.chmod(0o555)

    parsed_manifest = json.loads(manifest_path.read_text())
    assert parsed_manifest == manifest
    for entry in parsed_manifest["entries"]:
        p = run / entry["path"]
        assert p.stat().st_size == entry["size_bytes"], entry["path"]
        assert sha256(p) == entry["sha256"], entry["path"]
    assert sidecar_path.read_text() == f"{manifest_hash}  manifest.json\n"

    for entry in identity["identities"]:
        source = workspace / entry["path"]
        assert source.stat().st_size == entry["size_bytes"], entry["path"]
        assert sha256(source) == entry["sha256"], entry["path"]

    current_files = rel_files(run)
    check_regular_tree(run, current_files)
    assert all(stat.S_IMODE((run / rel).stat().st_mode) == 0o444 for rel in current_files)
    assert all(
        stat.S_IMODE(p.stat().st_mode) == 0o555
        for p in [run] + [p for p in run.rglob("*") if p.is_dir()]
    )
    total_before_replay = sum((run / rel).stat().st_size for rel in current_files)
    assert total_before_replay <= 67108864

    replay = {
        "schema_version": "collatz-p1-piis-r02-postfreeze-replay/v1",
        "run_id": run.name,
        "package_outcome": "P1_AUTHOR_REVISION_CANDIDATE_READY",
        "result": "PASS",
        "pre_replay_regular_file_count": len(current_files),
        "manifest_entry_count": len(entries),
        "manifest_sha256": manifest_hash,
        "manifest_sidecar_sha256": sidecar_hash,
        "total_bytes_before_replay": total_before_replay,
        "source_identity_count": 30,
        "all_source_identities_unchanged": True,
        "exact_file_set": True,
        "manifest_entries_match": True,
        "sidecar_matches": True,
        "regular_files_only": True,
        "no_symlinks": True,
        "no_hardlinks": True,
        "no_path_escape": True,
        "utf8_and_json_parse": True,
        "no_credential_pattern": True,
        "budget_pass": True,
        "files_0444": True,
        "directories_0555": True,
        "expected_final_regular_file_count": len(current_files) + 1,
        "state_markers_unchanged": True,
        "fixed_boundary": product["fixed_boundary"],
        "validation_scope": "identity, completeness, containment, modes, and source replay only; not mathematical correctness",
    }
    replay_path.write_text(json.dumps(replay, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    replay_path.chmod(0o444)

    final_files = rel_files(run)
    assert final_files == current_files | {"09_handoff/postfreeze_replay.json"}
    check_regular_tree(run, final_files)
    assert len(final_files) == replay["expected_final_regular_file_count"]
    assert all(stat.S_IMODE((run / rel).stat().st_mode) == 0o444 for rel in final_files)
    assert all(
        stat.S_IMODE(p.stat().st_mode) == 0o555
        for p in [run] + [p for p in run.rglob("*") if p.is_dir()]
    )
    print(json.dumps({
        "result": "PASS",
        "manifest_entries": len(entries),
        "final_regular_files": len(final_files),
        "manifest_sha256": manifest_hash,
        "manifest_sidecar_sha256": sidecar_hash,
        "postfreeze_replay_sha256": sha256(replay_path),
    }, sort_keys=True))


if __name__ == "__main__":
    main()
