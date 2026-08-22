#!/usr/bin/env python3
"""Build deterministic neutral sentinels for the r04 fixture-identity repair."""
from __future__ import annotations

import copy
import hashlib
import json
import os
import shutil
import sys
from pathlib import Path

CONTENT_PATHS = [
    "00_input/input_identity_replay.json",
    "00_input/visibility_ledger.json",
    "01_contract/role_control.md",
    "01_contract/target_card_identity.json",
    "03_output/research_product.json",
    "03_output/research_product.md",
    "03_output/obstruction_ledger.json",
    "03_output/rejected_route_ledger.json",
    "09_handoff/checkpoint_ledger.json",
]
EXCLUDED_PATHS = [
    "08_manifest/manifest.json",
    "08_manifest/manifest.sha256",
    "09_handoff/postfreeze_replay.json",
]
FIXTURES = [
    "positive_complete",
    "negative_missing_mandatory_file",
    "negative_empty_required_section",
    "negative_wrong_falsifier_cardinality",
    "negative_representation_below_min",
    "negative_representation_above_max",
    "negative_survivor_above_max",
    "negative_oversize_file",
    "negative_manifest_identity_mismatch",
    "negative_symlink_or_nonregular",
    "negative_unfinished_checkpoint",
    "negative_postfreeze_replay_mismatch",
]
EXPECTED = {
    "positive_complete": {"verdict": "ACCEPT", "predicate": "ALL_PREDICATES_PASS"},
    "negative_missing_mandatory_file": {"verdict": "REJECT", "predicate": "MISSING_MANDATORY_FILE"},
    "negative_empty_required_section": {"verdict": "REJECT", "predicate": "EMPTY_REQUIRED_SECTION"},
    "negative_wrong_falsifier_cardinality": {"verdict": "REJECT", "predicate": "FALSIFIER_CARDINALITY"},
    "negative_representation_below_min": {"verdict": "REJECT", "predicate": "REPRESENTATION_CARDINALITY"},
    "negative_representation_above_max": {"verdict": "REJECT", "predicate": "REPRESENTATION_CARDINALITY"},
    "negative_survivor_above_max": {"verdict": "REJECT", "predicate": "SURVIVOR_CARDINALITY"},
    "negative_oversize_file": {"verdict": "REJECT", "predicate": "FILE_SIZE_LIMIT_EXCEEDED"},
    "negative_manifest_identity_mismatch": {"verdict": "REJECT", "predicate": "MANIFEST_IDENTITY_MISMATCH"},
    "negative_symlink_or_nonregular": {"verdict": "REJECT", "predicate": "NONREGULAR_NODE"},
    "negative_unfinished_checkpoint": {"verdict": "REJECT", "predicate": "CHECKPOINT_UNFINISHED"},
    "negative_postfreeze_replay_mismatch": {"verdict": "REJECT", "predicate": "POSTFREEZE_REPLAY_MISMATCH"},
}


def canonical_json(value: object) -> bytes:
    return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode("utf-8")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def write_json(path: Path, value: object) -> None:
    write_bytes(path, canonical_json(value))


def base_product() -> dict:
    return {
        "schema_version": "collatz-p1-artifact-product/v1",
        "falsifiers": [
            {"id": f"SENTINEL-F{i}", "predicate": f"neutral structural predicate {i}", "status": "OPEN"}
            for i in range(1, 9)
        ],
        "representations": [
            {"id": "SENTINEL-R1", "description": "neutral representation sentinel one", "status": "REJECTED"},
            {"id": "SENTINEL-R2", "description": "neutral representation sentinel two", "status": "REJECTED"},
            {"id": "SENTINEL-R3", "description": "neutral representation sentinel three", "status": "REJECTED"},
        ],
        "survivors": [],
        "zero_survivor_branch": {"valid": True, "next_action": "return a bounded discovery deficit without node closure"},
        "bridge_lemmas": [],
        "bridge_deficits": ["neutral bridge deficit sentinel remains open"],
        "proof_obligation_dag": {
            "nodes": [{"id": "SENTINEL-N1", "status": "OPEN", "claim": "neutral structural placeholder"}],
            "edges": [],
        },
        "claim_statuses": {"SENTINEL-N1": "OPEN"},
        "assumptions": ["fixture bytes are technical sentinels"],
        "excluded_scope": ["mathematical correctness and theorem implication"],
        "open_obligations": ["replace neutral sentinels with independently governed research artifacts"],
        "limitations": ["this fixture tests structure only"],
        "nonclaims": ["no mathematical result is asserted"],
        "root_state": {"F1-X": "open", "F1": "open", "R": "open", "proof_candidate": "none", "root_release_gate": "FAIL"},
    }


def checkpoint() -> dict:
    stages = [
        "scaffold_created", "input_identity_replayed", "representations_recorded", "falsifiers_recorded",
        "survivor_selection_recorded", "ledgers_recorded", "dag_snapshot_recorded", "package_validated",
        "manifest_frozen", "postfreeze_replay_passed",
    ]
    return {
        "schema_version": "collatz-p1-checkpoint-ledger/v1",
        "stages": [{"stage": stage, "status": "COMPLETE"} for stage in stages],
        "lifecycle": {
            "scaffold_created": True,
            "work_started": True,
            "package_frozen": True,
            "postfreeze_replay_completed": True,
            "postfreeze_replay_passed": True,
        },
    }


def product_markdown() -> str:
    return """# Scope

Neutral artifact-contract sentinel; no research proposition is evaluated.

# Representations

Three neutral representation slots are present and structurally complete.

# Falsifiers

Exactly eight neutral falsifier slots are present.

# Survivors

ZERO_SURVIVOR_BRANCH: active and valid for this sentinel.

# Bridge Status

BRIDGE_DEFICIT: one neutral deficit remains open.

# Limitations and Nonclaims

NO_MATHEMATICAL_CORRECTNESS_CLAIM. Structure and identities only.
"""


def populate_positive(root: Path) -> None:
    write_json(root / "00_input/input_identity_replay.json", {
        "schema_version": "sentinel-input-identity/v1", "result": "PASS",
        "input_sha256": "0" * 64, "path_basis": "fixture-relative",
    })
    write_json(root / "00_input/visibility_ledger.json", {
        "schema_version": "sentinel-visibility-ledger/v1",
        "visible_artifacts": ["neutral target sentinel"],
        "hidden_surfaces": ["skills", "peer outputs", "provider telemetry"],
    })
    write_bytes(root / "01_contract/role_control.md", b"# Role control\n\nNeutral obstruction-first structural sentinel.\n")
    write_json(root / "01_contract/target_card_identity.json", {
        "schema_version": "sentinel-target-identity/v1", "path": "neutral-target-sentinel.md",
        "size_bytes": 1, "sha256": "1" * 64,
    })
    write_json(root / "03_output/research_product.json", base_product())
    write_bytes(root / "03_output/research_product.md", product_markdown().encode("utf-8"))
    write_json(root / "03_output/obstruction_ledger.json", {
        "schema_version": "sentinel-obstruction-ledger/v1",
        "entries": [{"id": "OBS-SENTINEL", "status": "OPEN", "detail": "neutral obstruction placeholder"}],
    })
    write_json(root / "03_output/rejected_route_ledger.json", {
        "schema_version": "sentinel-rejected-route-ledger/v1",
        "entries": [{"id": "REJ-SENTINEL", "reason": "neutral fixture route", "witness": "structural sentinel"}],
    })
    write_json(root / "09_handoff/checkpoint_ledger.json", checkpoint())
    finalize_fixture(root)


def finalize_fixture(root: Path) -> None:
    manifest = {
        "schema_version": "collatz-p1-fixture-manifest/v1",
        "fixture_id": root.name,
        "entries": [
            {"path": rel, "size_bytes": (root / rel).stat().st_size, "sha256": sha256(root / rel)}
            for rel in CONTENT_PATHS
        ],
        "explicit_exclusions": [
            {"path": EXCLUDED_PATHS[0], "reason": "self-excluded"},
            {"path": EXCLUDED_PATHS[1], "reason": "binds manifest"},
            {"path": EXCLUDED_PATHS[2], "reason": "post-freeze binding record"},
        ],
    }
    write_json(root / "08_manifest/manifest.json", manifest)
    manifest_hash = sha256(root / "08_manifest/manifest.json")
    write_bytes(root / "08_manifest/manifest.sha256", f"{manifest_hash}  manifest.json\n".encode("ascii"))
    replay = {
        "schema_version": "collatz-p1-postfreeze-replay/v1",
        "result": "PASS",
        "manifest_sha256": manifest_hash,
        "manifest_sidecar_sha256": sha256(root / "08_manifest/manifest.sha256"),
        "exact_file_set": True,
        "identities_match": True,
        "regular_files_only": True,
        "no_path_escape": True,
        "budget_pass": True,
        "state_markers_unchanged": True,
    }
    write_json(root / "09_handoff/postfreeze_replay.json", replay)


def verify_valid_baseline(root: Path) -> None:
    """Fail closed unless a cloned destination is valid before mutation."""
    manifest_path = root / "08_manifest/manifest.json"
    sidecar_path = root / "08_manifest/manifest.sha256"
    replay_path = root / "09_handoff/postfreeze_replay.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("fixture_id") != root.name:
        raise RuntimeError(f"fixture header was not rebound: {root.name}")
    entries = {row["path"]: row for row in manifest.get("entries", [])}
    if set(entries) != set(CONTENT_PATHS):
        raise RuntimeError(f"baseline entry set mismatch: {root.name}")
    for rel, row in entries.items():
        path = root / rel
        if path.stat().st_size != row["size_bytes"] or sha256(path) != row["sha256"]:
            raise RuntimeError(f"baseline entry identity mismatch: {root.name}:{rel}")
    manifest_hash = sha256(manifest_path)
    if sidecar_path.read_text(encoding="ascii") != f"{manifest_hash}  manifest.json\n":
        raise RuntimeError(f"baseline sidecar mismatch: {root.name}")
    replay = json.loads(replay_path.read_text(encoding="utf-8"))
    if replay.get("manifest_sha256") != manifest_hash or replay.get("manifest_sidecar_sha256") != sha256(sidecar_path):
        raise RuntimeError(f"baseline replay mismatch: {root.name}")


def clone(positive: Path, destination: Path) -> None:
    shutil.copytree(positive, destination)
    # DECISION-0005: rebind the unmutated destination before any negative mutation.
    finalize_fixture(destination)
    verify_valid_baseline(destination)


def mutate_json(path: Path, mutator) -> None:
    value = json.loads(path.read_text(encoding="utf-8"))
    mutator(value)
    write_json(path, value)


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: build_neutral_fixtures.py FIXTURE_ROOT", file=sys.stderr)
        return 2
    fixture_root = Path(sys.argv[1]).resolve()
    fixture_root.mkdir(parents=True, exist_ok=True)
    if any(fixture_root.iterdir()):
        print("fixture root must be empty", file=sys.stderr)
        return 2

    positive = fixture_root / "positive_complete"
    positive.mkdir()
    populate_positive(positive)

    for name in FIXTURES[1:]:
        clone(positive, fixture_root / name)

    missing = fixture_root / "negative_missing_mandatory_file"
    (missing / "03_output/obstruction_ledger.json").unlink()

    empty = fixture_root / "negative_empty_required_section"
    text = (empty / "03_output/research_product.md").read_text(encoding="utf-8")
    text = text.replace("# Bridge Status\n\nBRIDGE_DEFICIT: one neutral deficit remains open.", "# Bridge Status\n\n")
    write_bytes(empty / "03_output/research_product.md", text.encode("utf-8"))
    finalize_fixture(empty)

    wrong_f = fixture_root / "negative_wrong_falsifier_cardinality"
    mutate_json(wrong_f / "03_output/research_product.json", lambda v: v["falsifiers"].pop())
    finalize_fixture(wrong_f)

    below = fixture_root / "negative_representation_below_min"
    mutate_json(below / "03_output/research_product.json", lambda v: v.__setitem__("representations", v["representations"][:2]))
    finalize_fixture(below)

    above = fixture_root / "negative_representation_above_max"
    def add_representations(value: dict) -> None:
        value["representations"] = [
            {"id": f"SENTINEL-R{i}", "description": f"neutral representation sentinel {i}", "status": "REJECTED"}
            for i in range(1, 8)
        ]
    mutate_json(above / "03_output/research_product.json", add_representations)
    finalize_fixture(above)

    survivors = fixture_root / "negative_survivor_above_max"
    mutate_json(survivors / "03_output/research_product.json", lambda v: v.__setitem__("survivors", ["S1", "S2", "S3"]))
    finalize_fixture(survivors)

    oversize = fixture_root / "negative_oversize_file"
    write_bytes(oversize / "03_output/research_product.md", ("X" * (8388608 + 1)).encode("ascii"))
    finalize_fixture(oversize)

    mismatch = fixture_root / "negative_manifest_identity_mismatch"
    mutate_json(mismatch / "03_output/obstruction_ledger.json", lambda v: v["entries"][0].__setitem__("detail", "tampered after manifest"))

    nonregular = fixture_root / "negative_symlink_or_nonregular"
    write_json(nonregular / "mutation_recipe.json", {
        "schema_version": "collatz-nonregular-fixture-recipe/v1",
        "operation": "replace_with_relative_symlink",
        "path": "03_output/obstruction_ledger.json",
        "target": "rejected_route_ledger.json",
        "materialize_only_under": "98_scratch/not_evidence",
    })

    unfinished = fixture_root / "negative_unfinished_checkpoint"
    mutate_json(unfinished / "09_handoff/checkpoint_ledger.json", lambda v: v["stages"][7].__setitem__("status", "IN_PROGRESS"))
    finalize_fixture(unfinished)

    replay_bad = fixture_root / "negative_postfreeze_replay_mismatch"
    mutate_json(replay_bad / "09_handoff/postfreeze_replay.json", lambda v: v.__setitem__("manifest_sha256", "f" * 64))

    write_json(fixture_root / "expected_outcomes.json", {
        "schema_version": "collatz-p1-neutral-fixture-expectations/v1",
        "neutral_technical_sentinels": True,
        "contains_discovery_claim": False,
        "fixtures": EXPECTED,
    })
    print(json.dumps({"result": "PASS", "fixture_count": len(FIXTURES), "fixture_root": str(fixture_root)}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
