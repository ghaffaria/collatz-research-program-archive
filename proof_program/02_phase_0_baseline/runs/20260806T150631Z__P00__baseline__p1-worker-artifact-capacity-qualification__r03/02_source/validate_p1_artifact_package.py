#!/usr/bin/env python3
"""Outcome-neutral validator for a P1 artifact package or neutral fixture."""
from __future__ import annotations

import hashlib
import json
import os
import re
import stat
import sys
from pathlib import Path

RUN_ROOT = Path(__file__).resolve().parents[1]
CONTRACT_ROOT = RUN_ROOT / "01_contract"
BUDGET = json.loads((CONTRACT_ROOT / "artifact_budget.json").read_text(encoding="utf-8"))
MANDATORY = json.loads((CONTRACT_ROOT / "mandatory_file_contract.json").read_text(encoding="utf-8"))
CONTENT_PATHS = list(MANDATORY["manifest_content_paths"])
EXCLUDED_PATHS = list(MANDATORY["identity_exclusions"])
ALL_PATHS = CONTENT_PATHS + EXCLUDED_PATHS


class ValidationError(Exception):
    def __init__(self, predicate: str, detail: str):
        super().__init__(detail)
        self.predicate = predicate
        self.detail = detail


def fail(predicate: str, detail: str) -> None:
    raise ValidationError(predicate, detail)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path, predicate: str = "JSON_SCHEMA_INVALID") -> object:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(predicate, f"{path}: {exc}")


def exact_keys(value: object, keys: set[str], label: str) -> dict:
    if not isinstance(value, dict):
        fail("JSON_SCHEMA_INVALID", f"{label} must be an object")
    actual = set(value)
    if actual != keys:
        fail("JSON_UNDECLARED_OR_MISSING_FIELD", f"{label} keys expected {sorted(keys)}, got {sorted(actual)}")
    return value


def nonempty_string(value: object, label: str) -> None:
    if not isinstance(value, str) or not value.strip():
        fail("JSON_SCHEMA_INVALID", f"{label} must be a nonempty string")


def scan_nodes(root: Path) -> set[str]:
    regular: set[str] = set()
    for base, dirs, files in os.walk(root, topdown=True, followlinks=False):
        for name in dirs + files:
            path = Path(base) / name
            rel = path.relative_to(root).as_posix()
            info = path.lstat()
            if stat.S_ISLNK(info.st_mode):
                fail("NONREGULAR_NODE", f"symlink forbidden: {rel}")
            if stat.S_ISDIR(info.st_mode):
                continue
            if not stat.S_ISREG(info.st_mode):
                fail("NONREGULAR_NODE", f"special node forbidden: {rel}")
            if info.st_nlink != 1:
                fail("NONREGULAR_NODE", f"hardlink count must be one: {rel}")
            regular.add(rel)
    return regular


def validate_exact_set(root: Path, regular: set[str]) -> None:
    required = set(ALL_PATHS)
    missing = sorted(required - regular)
    if missing:
        fail("MISSING_MANDATORY_FILE", ",".join(missing))
    extra = sorted(regular - required)
    if extra:
        fail("UNDECLARED_FILE", ",".join(extra))
    for rel in required:
        path = root / rel
        try:
            path.resolve(strict=True).relative_to(root.resolve(strict=True))
        except Exception:
            fail("PATH_ESCAPE", rel)


def validate_budgets(root: Path) -> None:
    ceilings = BUDGET["file_ceilings"]
    if set(ceilings) != set(ALL_PATHS):
        fail("BUDGET_CONTRACT_INVALID", "budget paths differ from mandatory paths")
    total = 0
    for rel, ceiling in ceilings.items():
        if not isinstance(ceiling, int) or ceiling <= 0:
            fail("BUDGET_CONTRACT_INVALID", rel)
        size = (root / rel).lstat().st_size
        total += size
        if size > ceiling:
            fail("FILE_SIZE_LIMIT_EXCEEDED", f"{rel}: {size}>{ceiling}")
    if total > BUDGET["maximum_canonical_run_bytes"]:
        fail("CANONICAL_BUDGET_EXCEEDED", str(total))


def validate_markdown(root: Path) -> None:
    for rel, sections in MANDATORY["required_markdown_sections"].items():
        text = (root / rel).read_text(encoding="utf-8")
        for section in sections:
            match = re.search(rf"(?ms)^# {re.escape(section)}\s*$\n(.*?)(?=^# |\Z)", text)
            if not match or not match.group(1).strip():
                fail("EMPTY_REQUIRED_SECTION", f"{rel}#{section}")
        for marker in MANDATORY["required_markers"][rel]:
            if marker not in text:
                fail("MARKDOWN_MARKER_MISSING", f"{rel}:{marker}")


def validate_product(root: Path) -> None:
    product = exact_keys(read_json(root / "03_output/research_product.json"), {
        "schema_version", "falsifiers", "representations", "survivors", "zero_survivor_branch",
        "bridge_lemmas", "bridge_deficits", "proof_obligation_dag", "claim_statuses", "assumptions",
        "excluded_scope", "open_obligations", "limitations", "nonclaims", "root_state",
    }, "research_product")
    if product["schema_version"] != "collatz-p1-artifact-product/v1":
        fail("JSON_SCHEMA_INVALID", "product schema_version")
    falsifiers = product["falsifiers"]
    if not isinstance(falsifiers, list) or len(falsifiers) != 8:
        fail("FALSIFIER_CARDINALITY", f"observed={len(falsifiers) if isinstance(falsifiers, list) else 'non-list'}")
    for index, row in enumerate(falsifiers):
        row = exact_keys(row, {"id", "predicate", "status"}, f"falsifier[{index}]")
        nonempty_string(row["id"], "falsifier.id")
        nonempty_string(row["predicate"], "falsifier.predicate")
        if row["status"] not in {"OPEN", "TRIGGERED", "NOT_TRIGGERED"}:
            fail("JSON_SCHEMA_INVALID", "falsifier.status")
    representations = product["representations"]
    if not isinstance(representations, list) or not 3 <= len(representations) <= 6:
        fail("REPRESENTATION_CARDINALITY", f"observed={len(representations) if isinstance(representations, list) else 'non-list'}")
    for index, row in enumerate(representations):
        row = exact_keys(row, {"id", "description", "status"}, f"representation[{index}]")
        nonempty_string(row["id"], "representation.id")
        nonempty_string(row["description"], "representation.description")
        if row["status"] not in {"CANDIDATE", "REJECTED", "SURVIVOR"}:
            fail("JSON_SCHEMA_INVALID", "representation.status")
    survivors = product["survivors"]
    if not isinstance(survivors, list) or len(survivors) > 2:
        fail("SURVIVOR_CARDINALITY", f"observed={len(survivors) if isinstance(survivors, list) else 'non-list'}")
    zero = exact_keys(product["zero_survivor_branch"], {"valid", "next_action"}, "zero_survivor_branch")
    if not survivors and zero["valid"] is not True:
        fail("ZERO_SURVIVOR_BRANCH_INVALID", "zero-survivor path must be valid")
    nonempty_string(zero["next_action"], "zero_survivor_branch.next_action")
    for key in ("bridge_lemmas", "bridge_deficits", "assumptions", "excluded_scope", "open_obligations", "limitations", "nonclaims"):
        if not isinstance(product[key], list):
            fail("JSON_SCHEMA_INVALID", key)
    if not product["bridge_lemmas"] and not product["bridge_deficits"]:
        fail("BRIDGE_STATUS_MISSING", "lemma or deficit required")
    for key in ("assumptions", "excluded_scope", "open_obligations", "limitations", "nonclaims"):
        if not product[key] or any(not isinstance(x, str) or not x.strip() for x in product[key]):
            fail("JSON_SCHEMA_INVALID", key)
    dag = exact_keys(product["proof_obligation_dag"], {"nodes", "edges"}, "proof_obligation_dag")
    if not isinstance(dag["nodes"], list) or not dag["nodes"] or not isinstance(dag["edges"], list):
        fail("DAG_SNAPSHOT_INVALID", "nodes or edges")
    if not isinstance(product["claim_statuses"], dict) or not product["claim_statuses"]:
        fail("CLAIM_STATUS_MISSING", "claim_statuses")
    root_state = exact_keys(product["root_state"], {"F1-X", "F1", "R", "proof_candidate", "root_release_gate"}, "root_state")
    expected_root = {"F1-X": "open", "F1": "open", "R": "open", "proof_candidate": "none", "root_release_gate": "FAIL"}
    if root_state != expected_root:
        fail("ROOT_STATE_CHANGED", json.dumps(root_state, sort_keys=True))


def validate_auxiliary_json(root: Path) -> None:
    input_replay = exact_keys(read_json(root / "00_input/input_identity_replay.json"), {"schema_version", "result", "input_sha256", "path_basis"}, "input_identity_replay")
    if input_replay["result"] != "PASS" or not re.fullmatch(r"[0-9a-f]{64}", input_replay["input_sha256"]):
        fail("INPUT_IDENTITY_INVALID", "input replay")
    visibility = exact_keys(read_json(root / "00_input/visibility_ledger.json"), {"schema_version", "visible_artifacts", "hidden_surfaces"}, "visibility_ledger")
    if not isinstance(visibility["visible_artifacts"], list) or not isinstance(visibility["hidden_surfaces"], list):
        fail("VISIBILITY_LEDGER_INVALID", "lists required")
    target = exact_keys(read_json(root / "01_contract/target_card_identity.json"), {"schema_version", "path", "size_bytes", "sha256"}, "target_card_identity")
    if not isinstance(target["size_bytes"], int) or target["size_bytes"] <= 0 or not re.fullmatch(r"[0-9a-f]{64}", target["sha256"]):
        fail("TARGET_IDENTITY_INVALID", "target identity")
    for rel, schema, fields in (
        ("03_output/obstruction_ledger.json", "sentinel-obstruction-ledger/v1", {"id", "status", "detail"}),
        ("03_output/rejected_route_ledger.json", "sentinel-rejected-route-ledger/v1", {"id", "reason", "witness"}),
    ):
        ledger = exact_keys(read_json(root / rel), {"schema_version", "entries"}, rel)
        if ledger["schema_version"] != schema or not isinstance(ledger["entries"], list):
            fail("LEDGER_INVALID", rel)
        for row in ledger["entries"]:
            exact_keys(row, fields, rel + ".entry")


def validate_checkpoint(root: Path) -> None:
    checkpoint = exact_keys(read_json(root / "09_handoff/checkpoint_ledger.json"), {"schema_version", "stages", "lifecycle"}, "checkpoint")
    if checkpoint["schema_version"] != "collatz-p1-checkpoint-ledger/v1":
        fail("JSON_SCHEMA_INVALID", "checkpoint schema_version")
    required = [
        "scaffold_created", "input_identity_replayed", "representations_recorded", "falsifiers_recorded",
        "survivor_selection_recorded", "ledgers_recorded", "dag_snapshot_recorded", "package_validated",
        "manifest_frozen", "postfreeze_replay_passed",
    ]
    stages = checkpoint["stages"]
    if not isinstance(stages, list) or len(stages) != len(required):
        fail("CHECKPOINT_UNFINISHED", "stage count")
    observed = []
    for row in stages:
        row = exact_keys(row, {"stage", "status"}, "checkpoint.stage")
        observed.append(row["stage"])
        if row["status"] != "COMPLETE":
            fail("CHECKPOINT_UNFINISHED", f"{row['stage']}={row['status']}")
    if observed != required:
        fail("CHECKPOINT_UNFINISHED", "stage order or identity")
    lifecycle = exact_keys(checkpoint["lifecycle"], {"scaffold_created", "work_started", "package_frozen", "postfreeze_replay_completed", "postfreeze_replay_passed"}, "checkpoint.lifecycle")
    if any(value is not True for value in lifecycle.values()):
        fail("CHECKPOINT_UNFINISHED", "lifecycle")


def validate_manifest(root: Path) -> tuple[str, str]:
    manifest_path = root / "08_manifest/manifest.json"
    manifest = exact_keys(read_json(manifest_path), {"schema_version", "fixture_id", "entries", "explicit_exclusions"}, "manifest")
    if manifest["schema_version"] != "collatz-p1-fixture-manifest/v1" or manifest["fixture_id"] != root.name:
        fail("MANIFEST_SCHEMA_INVALID", "header")
    if not isinstance(manifest["entries"], list):
        fail("MANIFEST_SCHEMA_INVALID", "entries")
    rows = {}
    for row in manifest["entries"]:
        row = exact_keys(row, {"path", "size_bytes", "sha256"}, "manifest.entry")
        if row["path"] in rows:
            fail("MANIFEST_SCHEMA_INVALID", "duplicate path")
        rows[row["path"]] = row
    if set(rows) != set(CONTENT_PATHS):
        fail("MANIFEST_FILE_SET_MISMATCH", "content path set")
    exclusions = manifest["explicit_exclusions"]
    if not isinstance(exclusions, list) or {row.get("path") for row in exclusions if isinstance(row, dict)} != set(EXCLUDED_PATHS):
        fail("MANIFEST_FILE_SET_MISMATCH", "exclusions")
    for rel, row in rows.items():
        path = root / rel
        if path.stat().st_size != row["size_bytes"] or sha256(path) != row["sha256"]:
            fail("MANIFEST_IDENTITY_MISMATCH", rel)
    manifest_hash = sha256(manifest_path)
    sidecar_path = root / "08_manifest/manifest.sha256"
    expected_line = f"{manifest_hash}  manifest.json\n"
    if sidecar_path.read_text(encoding="ascii") != expected_line:
        fail("MANIFEST_SIDECAR_MISMATCH", "manifest.sha256")
    return manifest_hash, sha256(sidecar_path)


def validate_replay(root: Path, manifest_hash: str, sidecar_hash: str) -> None:
    replay = exact_keys(read_json(root / "09_handoff/postfreeze_replay.json"), {
        "schema_version", "result", "manifest_sha256", "manifest_sidecar_sha256", "exact_file_set",
        "identities_match", "regular_files_only", "no_path_escape", "budget_pass", "state_markers_unchanged",
    }, "postfreeze_replay")
    expected = {
        "schema_version": "collatz-p1-postfreeze-replay/v1", "result": "PASS",
        "manifest_sha256": manifest_hash, "manifest_sidecar_sha256": sidecar_hash,
        "exact_file_set": True, "identities_match": True, "regular_files_only": True,
        "no_path_escape": True, "budget_pass": True, "state_markers_unchanged": True,
    }
    if replay != expected:
        fail("POSTFREEZE_REPLAY_MISMATCH", "record does not bind current manifest and sidecar")


def validate(root: Path) -> dict:
    if not root.is_dir() or root.is_symlink():
        fail("PACKAGE_ROOT_INVALID", str(root))
    regular = scan_nodes(root)
    validate_exact_set(root, regular)
    validate_budgets(root)
    validate_markdown(root)
    validate_product(root)
    validate_auxiliary_json(root)
    validate_checkpoint(root)
    manifest_hash, sidecar_hash = validate_manifest(root)
    validate_replay(root, manifest_hash, sidecar_hash)
    return {
        "schema_version": "collatz-p1-artifact-validator-result/v1",
        "verdict": "ACCEPT",
        "predicate": "ALL_PREDICATES_PASS",
        "fixture_or_package": root.name,
        "regular_file_count": len(regular),
        "manifest_sha256": manifest_hash,
        "manifest_sidecar_sha256": sidecar_hash,
    }


def main() -> int:
    if len(sys.argv) != 2:
        print(json.dumps({"verdict": "ERROR", "predicate": "USAGE", "detail": "validate_p1_artifact_package.py PACKAGE"}, sort_keys=True))
        return 3
    root = Path(sys.argv[1]).resolve()
    try:
        result = validate(root)
    except ValidationError as exc:
        print(json.dumps({
            "schema_version": "collatz-p1-artifact-validator-result/v1",
            "verdict": "REJECT", "predicate": exc.predicate, "detail": exc.detail,
            "fixture_or_package": root.name,
        }, sort_keys=True))
        return 2
    except Exception as exc:
        print(json.dumps({"verdict": "ERROR", "predicate": "VALIDATOR_INTERNAL_ERROR", "detail": repr(exc)}, sort_keys=True))
        return 3
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
