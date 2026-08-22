#!/usr/bin/env python3
"""Mechanically validate a P1 successor response and its isolation evidence.

This checker issues only a package-validation result. It does not verify a
mathematical proof, close a node, or authorize a downstream phase.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import stat
import tempfile
from pathlib import Path
from typing import Any, Iterable


TOP_LEVEL_FIELDS = {
    "metadata",
    "target_lock",
    "morphology_and_initial_dag",
    "mandatory_falsifiers",
    "obstruction_first_report_markdown",
    "representations",
    "duplicate_family_ledger",
    "survivor_packets",
    "process_outcome",
    "bridge_deficit_markdown",
    "tool_invention_packets",
    "proof_architecture_packets",
    "forbidden_architecture_check",
    "branch_scope",
    "open_obligations",
    "calibrated_conclusion_markdown",
    "computation_boundary",
    "external_action_report",
    "claim_boundary",
    "downstream_transition",
}

REPRESENTATION_FIELDS = {
    "representation_id",
    "version",
    "exact_object_and_admissible_states",
    "encoding_and_image_characterization",
    "dynamics_property_correspondence",
    "narrow_claim",
    "status",
    "exact_theorem_level_advantage",
    "information_preserved",
    "information_lost",
    "assumptions",
    "translation_raw_map_contract",
    "bridge_obligations",
    "cheapest_falsifier",
    "falsifier_result",
    "duplicate_family_result",
    "universal_coverage_status",
    "terminal_original_start_bridge",
    "root_implication",
    "bridge_deficit",
    "tournament_gates",
    "decision",
}

SURVIVOR_FIELDS = {
    "representation_id",
    "version",
    "status",
    "decision",
    "exact_advantage_markdown",
    "mandatory_falsifier_disposition_markdown",
    "all_lifts_bridge_markdown",
    "raw_map_original_start_bridge_markdown",
    "narrow_falsifiable_obligation_markdown",
    "bridge_deficit_markdown",
    "packet_markdown",
}
BRANCH_FIELDS = {"F_first_descent", "E_failure_modes", "D_direct_or_new", "X_exploratory_nonroute"}
ALLOWED_STATUSES = {"OBS", "ANA", "HYP", "DEF-C", "LEM-C", "OBL", "REF"}
ALLOWED_SURVIVOR_STATUSES = {"HYP", "DEF-C", "LEM-C", "OBL"}
ALLOWED_DECISIONS = {"pursue", "rework", "kill"}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def file_identity(path: Path) -> dict[str, Any]:
    path = path.resolve(strict=True)
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or stat.S_ISLNK(info.st_mode) or info.st_nlink != 1:
        raise ValueError(f"not a singly-linked regular file: {path}")
    return {"absolute_path": str(path), "size_bytes": info.st_size, "sha256": sha256(path)}


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def first_existing(root: Path, candidates: list[str], required: bool = True) -> Path | None:
    for relative in candidates:
        candidate = root / relative
        if candidate.is_file() and not candidate.is_symlink():
            return candidate
    if required:
        raise FileNotFoundError(f"none of the expected artifacts exists: {candidates}")
    return None


def walk_objects(value: Any) -> Iterable[dict[str, Any]]:
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from walk_objects(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk_objects(child)


def artifact_path_from_ledgers(root: Path, artifact_ids: set[str]) -> Path | None:
    for relative in (
        "00_input/consumed_input_identity_ledger.json",
        "00_input/consumed_inputs_identity_ledger.json",
        "00_input/controller_input_inventory.json",
        "00_input/successor_envelope_validation.json",
    ):
        ledger_path = root / relative
        if not ledger_path.is_file() or ledger_path.is_symlink():
            continue
        try:
            ledger = read_json(ledger_path)
        except (OSError, json.JSONDecodeError):
            continue
        for record in walk_objects(ledger):
            if record.get("artifact_id") in artifact_ids and isinstance(record.get("absolute_path"), str):
                candidate = Path(record["absolute_path"])
                if candidate.is_file() and not candidate.is_symlink():
                    return candidate
    return None


def resolve_local_ref(schema_root: Any, reference: str) -> Any:
    if not reference.startswith("#/"):
        raise ValueError(f"only local JSON Schema references are supported: {reference}")
    current = schema_root
    for raw_part in reference[2:].split("/"):
        part = raw_part.replace("~1", "/").replace("~0", "~")
        current = current[part]
    return current


def type_matches(instance: Any, expected: str) -> bool:
    if expected == "object":
        return isinstance(instance, dict)
    if expected == "array":
        return isinstance(instance, list)
    if expected == "string":
        return isinstance(instance, str)
    if expected == "boolean":
        return isinstance(instance, bool)
    if expected == "null":
        return instance is None
    if expected == "integer":
        return isinstance(instance, int) and not isinstance(instance, bool)
    if expected == "number":
        return isinstance(instance, (int, float)) and not isinstance(instance, bool)
    return True


def validate_schema(instance: Any, schema: Any, schema_root: Any, where: str = "$") -> list[str]:
    if schema is True:
        return []
    if schema is False:
        return [f"{where}: forbidden by false schema"]
    if not isinstance(schema, dict):
        return [f"{where}: invalid schema node"]
    if "$ref" in schema:
        return validate_schema(instance, resolve_local_ref(schema_root, schema["$ref"]), schema_root, where)

    errors: list[str] = []
    if "allOf" in schema:
        for index, subschema in enumerate(schema["allOf"]):
            errors.extend(validate_schema(instance, subschema, schema_root, f"{where}.allOf[{index}]"))
    if "anyOf" in schema:
        branches = [validate_schema(instance, subschema, schema_root, where) for subschema in schema["anyOf"]]
        if not any(not branch for branch in branches):
            errors.append(f"{where}: no anyOf branch matched")
    if "oneOf" in schema:
        matches = sum(not validate_schema(instance, subschema, schema_root, where) for subschema in schema["oneOf"])
        if matches != 1:
            errors.append(f"{where}: expected exactly one oneOf match, found {matches}")
    if "not" in schema and not validate_schema(instance, schema["not"], schema_root, where):
        errors.append(f"{where}: matched forbidden not schema")
    if "if" in schema:
        condition_matches = not validate_schema(instance, schema["if"], schema_root, where)
        if condition_matches and "then" in schema:
            errors.extend(validate_schema(instance, schema["then"], schema_root, f"{where}.then"))
        if not condition_matches and "else" in schema:
            errors.extend(validate_schema(instance, schema["else"], schema_root, f"{where}.else"))
    if "const" in schema and instance != schema["const"]:
        errors.append(f"{where}: const mismatch")
    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"{where}: enum mismatch")

    expected = schema.get("type")
    if isinstance(expected, list):
        if not any(type_matches(instance, item) for item in expected):
            return errors + [f"{where}: expected one of {expected}"]
    elif isinstance(expected, str) and not type_matches(instance, expected):
        return errors + [f"{where}: expected {expected}"]

    if isinstance(instance, dict):
        required = schema.get("required", [])
        errors.extend(f"{where}: missing {key}" for key in required if key not in instance)
        if len(instance) < schema.get("minProperties", 0):
            errors.append(f"{where}: below minProperties")
        if "maxProperties" in schema and len(instance) > schema["maxProperties"]:
            errors.append(f"{where}: above maxProperties")
        properties = schema.get("properties", {})
        pattern_properties = schema.get("patternProperties", {})
        for key, value in instance.items():
            matched = False
            if key in properties:
                matched = True
                errors.extend(validate_schema(value, properties[key], schema_root, f"{where}.{key}"))
            for pattern, subschema in pattern_properties.items():
                if re.search(pattern, key):
                    matched = True
                    errors.extend(validate_schema(value, subschema, schema_root, f"{where}.{key}"))
            additional = schema.get("additionalProperties", True)
            if not matched and additional is False:
                errors.append(f"{where}: unexpected property {key}")
            elif not matched and isinstance(additional, dict):
                errors.extend(validate_schema(value, additional, schema_root, f"{where}.{key}"))

    if isinstance(instance, list):
        if len(instance) < schema.get("minItems", 0):
            errors.append(f"{where}: below minItems")
        if "maxItems" in schema and len(instance) > schema["maxItems"]:
            errors.append(f"{where}: above maxItems")
        if schema.get("uniqueItems"):
            serialized = [json.dumps(item, sort_keys=True, ensure_ascii=False) for item in instance]
            if len(serialized) != len(set(serialized)):
                errors.append(f"{where}: duplicate items")
        items = schema.get("items")
        if isinstance(items, dict):
            for index, value in enumerate(instance):
                errors.extend(validate_schema(value, items, schema_root, f"{where}[{index}]"))
        if "contains" in schema and not any(
            not validate_schema(value, schema["contains"], schema_root, f"{where}[{index}]")
            for index, value in enumerate(instance)
        ):
            errors.append(f"{where}: no item matched contains")

    if isinstance(instance, str):
        if len(instance) < schema.get("minLength", 0):
            errors.append(f"{where}: below minLength")
        if "maxLength" in schema and len(instance) > schema["maxLength"]:
            errors.append(f"{where}: above maxLength")
        if "pattern" in schema and re.search(schema["pattern"], instance) is None:
            errors.append(f"{where}: pattern mismatch")

    if isinstance(instance, (int, float)) and not isinstance(instance, bool):
        if "minimum" in schema and instance < schema["minimum"]:
            errors.append(f"{where}: below minimum")
        if "maximum" in schema and instance > schema["maximum"]:
            errors.append(f"{where}: above maximum")
    return errors


def atomic_write_json(path: Path, value: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() or path.is_symlink():
        info = path.lstat()
        if not stat.S_ISREG(info.st_mode) or stat.S_ISLNK(info.st_mode) or info.st_nlink != 1:
            raise ValueError(f"refusing to overwrite unsafe output path: {path}")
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


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_root", type=Path)
    parser.add_argument("--response", type=Path)
    parser.add_argument("--schema", type=Path)
    parser.add_argument("--events", type=Path)
    parser.add_argument("--stderr", type=Path)
    parser.add_argument("--prompt-preflight", type=Path)
    parser.add_argument("--execution", type=Path)
    parser.add_argument("--target-card", type=Path)
    parser.add_argument("--common-manifest", type=Path)
    parser.add_argument("--exact-replay", type=Path)
    parser.add_argument("--output", type=Path)
    return parser.parse_args()


def marker_present(text: str, alternatives: tuple[str, ...]) -> bool:
    lowered = text.casefold()
    return any(alternative.casefold() in lowered for alternative in alternatives)


def main() -> int:
    args = parse_args()
    root = args.run_root.resolve(strict=True)
    response_path = (args.response or first_existing(root, ["02_source/worker_response.json", "02_source/p1_agent_response.json"])).resolve(strict=True)
    schema_path = (args.schema or first_existing(root, ["01_contract/p1_output_schema.json"])).resolve(strict=True)
    events_path = (args.events or first_existing(root, ["06_logs/worker_events.jsonl", "06_logs/p1_agent_events.jsonl"])).resolve(strict=True)
    stderr_path = (args.stderr or first_existing(root, ["06_logs/worker_stderr.log", "06_logs/p1_agent_stderr.log"])).resolve(strict=True)
    preflight_path = (args.prompt_preflight or first_existing(root, ["06_logs/model_visible_prompt_preflight.json", "06_logs/prompt_preflight.json"])).resolve(strict=True)
    execution_path = (args.execution or first_existing(root, ["06_logs/worker_execution.json", "06_logs/p1_execution.json"])).resolve(strict=True)
    exact_replay_path = (args.exact_replay or first_existing(root, ["05_tests/exact_falsifier_replay.json", "05_tests/falsifier_replay_results.json"])).resolve(strict=True)
    output_path = (args.output or root / "05_tests/worker_output_validation.json").resolve()

    response = read_json(response_path)
    schema = read_json(schema_path)
    preflight = read_json(preflight_path)
    execution = read_json(execution_path)
    exact_replay = read_json(exact_replay_path)
    errors = validate_schema(response, schema, schema)

    if not isinstance(response, dict) or set(response) != TOP_LEVEL_FIELDS:
        actual = set(response) if isinstance(response, dict) else set()
        errors.append(f"top-level field mismatch; missing={sorted(TOP_LEVEL_FIELDS-actual)}, extra={sorted(actual-TOP_LEVEL_FIELDS)}")
        response = response if isinstance(response, dict) else {}
    metadata = response.get("metadata", {})
    if not isinstance(metadata, dict) or metadata.get("run_id") != root.name:
        errors.append("metadata.run_id is not exactly bound to the current run directory")

    common_candidate = args.common_manifest
    if common_candidate is None and isinstance(metadata, dict) and isinstance(metadata.get("common_manifest_path"), str):
        common_candidate = Path(metadata["common_manifest_path"])
    if common_candidate is None:
        common_candidate = artifact_path_from_ledgers(root, {"COMMON-INPUT-MANIFEST", "SUCCESSOR-COMMON-INPUT", "COMMON_MANIFEST"})
    if common_candidate is None:
        errors.append("common manifest path could not be resolved")
        common_manifest_path = None
        common_manifest: dict[str, Any] = {}
    else:
        common_manifest_path = common_candidate.resolve(strict=True)
        common_manifest = read_json(common_manifest_path)

    target_candidate = args.target_card
    if target_candidate is None and isinstance(metadata, dict) and isinstance(metadata.get("target_card_path"), str):
        target_candidate = Path(metadata["target_card_path"])
    if target_candidate is None:
        target_candidate = artifact_path_from_ledgers(root, {"TARGET-CARD", "P1-SUCCESSOR-TARGET-CARD"})
    if target_candidate is None and common_manifest:
        records = [item for item in common_manifest.get("shared_inputs", []) if item.get("artifact_id") == "TARGET-CARD"]
        if len(records) == 1 and isinstance(records[0].get("absolute_path"), str):
            target_candidate = Path(records[0]["absolute_path"])
    if target_candidate is None:
        errors.append("target card path could not be resolved")
        target_path = None
    else:
        target_path = target_candidate.resolve(strict=True)

    if common_manifest_path is not None and target_path is not None:
        target_identity = file_identity(target_path)
        target_records = [item for item in common_manifest.get("shared_inputs", []) if item.get("artifact_id") == "TARGET-CARD"]
        if len(target_records) != 1:
            errors.append("common manifest does not contain exactly one TARGET-CARD")
        else:
            record = target_records[0]
            if (
                record.get("absolute_path") != str(target_path)
                or record.get("size_bytes") != target_identity["size_bytes"]
                or record.get("sha256") != target_identity["sha256"]
            ):
                errors.append("TARGET-CARD identity mismatch")

        raw_response_text = response_path.read_text(encoding="utf-8")
        forbidden_tokens: set[str] = {str(common_manifest_path), sha256(common_manifest_path)}
        common_brief = common_manifest.get("common_brief", {})
        for key in ("absolute_path", "sha256"):
            value = common_brief.get(key)
            if isinstance(value, str) and len(value) >= 12:
                forbidden_tokens.add(value)
        for record in common_manifest.get("shared_inputs", []):
            if record.get("artifact_id") == "TARGET-CARD":
                continue
            for key in ("absolute_path", "sha256"):
                value = record.get(key)
                if isinstance(value, str) and len(value) >= 12:
                    forbidden_tokens.add(value)
        leaked_tokens = sorted(token for token in forbidden_tokens if token in raw_response_text)
        if leaked_tokens:
            errors.append(f"controller-only token leakage in worker response: {len(leaked_tokens)} hit(s)")
    else:
        leaked_tokens = []

    representations = response.get("representation_packets", [])
    survivors = response.get("survivor_packets", [])
    if not isinstance(representations, list) or not 3 <= len(representations) <= 6:
        errors.append("post-collapse representation count is outside 3-6")
        representations = representations if isinstance(representations, list) else []
    if not isinstance(survivors, list) or not 0 <= len(survivors) <= 2:
        errors.append("survivor count is outside 0-2")
        survivors = survivors if isinstance(survivors, list) else []

    representation_by_key: dict[tuple[Any, Any], dict[str, Any]] = {}
    for index, packet in enumerate(representations):
        if not isinstance(packet, dict):
            errors.append(f"representation_packets[{index}] is not an object")
            continue
        for aliases in REPRESENTATION_FIELD_GROUPS:
            present = [name for name in aliases if name in packet]
            if len(present) != 1:
                errors.append(f"representation_packets[{index}] requires exactly one of {aliases}")
        key = (packet.get("representation_id"), packet.get("version"))
        if key in representation_by_key:
            errors.append(f"duplicate representation ID/version: {key}")
        representation_by_key[key] = packet
        if packet.get("status") not in ALLOWED_STATUSES:
            errors.append(f"invalid representation status for {key}")
        if packet.get("decision") not in ALLOWED_DECISIONS:
            errors.append(f"invalid representation decision for {key}")
        for aliases in REPRESENTATION_FIELD_GROUPS:
            value = next((packet[name] for name in aliases if name in packet), None)
            if isinstance(value, str) and not value.strip():
                errors.append(f"empty representation field {aliases} for {key}")
            if isinstance(value, list) and not value:
                errors.append(f"empty representation list {aliases} for {key}")

    survivor_keys: set[tuple[Any, Any]] = set()
    for index, packet in enumerate(survivors):
        if not isinstance(packet, dict) or set(packet) != SURVIVOR_FIELDS:
            errors.append(f"survivor_packets[{index}] field mismatch")
            continue
        key = (packet.get("representation_id"), packet.get("version"))
        if key in survivor_keys:
            errors.append(f"duplicate survivor ID/version: {key}")
        survivor_keys.add(key)
        representation = representation_by_key.get(key)
        if representation is None:
            errors.append(f"survivor does not match a representation: {key}")
        else:
            if representation.get("decision") != "pursue":
                errors.append(f"survivor representation decision is not pursue: {key}")
            if representation.get("status") != packet.get("status"):
                errors.append(f"survivor status mismatch: {key}")
        if packet.get("status") not in ALLOWED_SURVIVOR_STATUSES:
            errors.append(f"invalid survivor status: {key}")

    duplicate_ledger = response.get("duplicate_family_ledger_markdown", "")
    for key in representation_by_key:
        if str(key[0]) not in duplicate_ledger or str(key[1]) not in duplicate_ledger:
            errors.append(f"duplicate-family ledger does not bind representation {key}")

    branches = response.get("branch_packets", {})
    if not isinstance(branches, dict) or set(branches) != BRANCH_FIELDS:
        errors.append("branch_packets exact field set mismatch")
    else:
        for branch in ("E_failure_modes", "D_direct_or_new", "X_exploratory_nonroute"):
            if not marker_present(branches[branch], ("not launched", "اجرا نشد", "راه‌اندازی نشد", "آغاز نشد")):
                errors.append(f"{branch} does not explicitly say not launched")

    target_lock = response.get("target_lock_markdown", "")
    combined_text = "\n".join(str(value) for key, value in response.items() if key != "metadata")
    compact_target = re.sub(r"\s+", "", target_lock)
    for residue in ("7", "11", "15"):
        if residue not in compact_target:
            errors.append(f"target lock omits residue {residue}")
    if not marker_present(target_lock, ("all lift", "every lift", "تمام lift", "همهٔ lift", "همه lift")):
        errors.append("target lock does not preserve all-lifts scope")
    if not marker_present(combined_text, ("nonuniform", "non-uniform", "no uniform", "بدون کران یکنواخت", "هیچ کران یکنواخت", "نامحدود")):
        errors.append("nonuniform-j semantics are not explicit")
    if not marker_present(combined_text, ("raw map", "raw-map", "نگاشت خام", "c^{")):
        errors.append("raw-map bridge is not explicit")
    if not marker_present(combined_text, ("original start", "شروع اصلی")):
        errors.append("original-start descent is not explicit")
    for marker in ("2^N-1", "27", "density", "probability", "universal"):
        alternatives = (marker,)
        if marker == "density":
            alternatives = ("density", "چگالی")
        elif marker == "probability":
            alternatives = ("probability", "احتمال")
        elif marker == "universal":
            alternatives = ("universal", "همگانی")
        if not marker_present(response.get("falsifier_report_markdown", ""), alternatives):
            errors.append(f"mandatory falsifier boundary missing: {marker}")

    if exact_replay.get("status", exact_replay.get("result")) != "PASS":
        errors.append("exact falsifier replay is not PASS")
    mandatory_replay = exact_replay.get("mandatory_falsifiers", {})
    required_replay_keys = {
        "symbolic_2_power_family",
        "odd_N_first_renewal_failure",
        "odd_only_witness",
        "raw_map_witness",
        "distinct_lifts",
        "all_three_residue_classes",
        "raw_map_expansions",
        "original_start_bridge",
        "terminal_bridge",
        "exceptional_set_boundary",
    }
    if not isinstance(mandatory_replay, dict) or not required_replay_keys.issubset(mandatory_replay):
        errors.append("exact replay does not cover the complete mandatory witness set")
    if exact_replay.get("proof_claim") is not False or exact_replay.get("target_totality_closed") is not False:
        errors.append("exact replay inflates its mathematical scope")

    affirmative_claim_patterns = (
        r"\b(?:F1-X|F1|R|Collatz)\s+(?:is|has been)\s+(?:proved|verified|machine-checked|closed)\b",
        r"(?:F1-X|F1|R|کولاتز).{0,20}(?:اثبات شد|حل شد|تأیید شد|بسته شد)",
        r"\bP3\s+(?:is\s+)?(?:admitted|authorized|started)\b",
    )
    for pattern in affirmative_claim_patterns:
        if re.search(pattern, combined_text, flags=re.IGNORECASE | re.DOTALL):
            errors.append(f"forbidden affirmative claim matched: {pattern}")
    for key in ("p3_admissible", "p3_started", "integration_started", "node_closed", "proof_candidate"):
        value = metadata.get(key) if isinstance(metadata, dict) else None
        if value is True or (key == "proof_candidate" and value not in (None, "none")):
            errors.append(f"forbidden metadata state: {key}={value!r}")
    for key, expected in (("F1-X", "open"), ("F1", "open"), ("R", "open"), ("root_release_gate", "FAIL")):
        value = metadata.get(key) if isinstance(metadata, dict) else None
        if value is not None and value != expected:
            errors.append(f"metadata changes fixed mathematical state: {key}={value!r}")

    events: list[dict[str, Any]] = []
    for line_number, line in enumerate(events_path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"events JSONL line {line_number} is invalid: {exc}")
            continue
        if isinstance(event, dict):
            events.append(event)
    completed_items = [event.get("item", {}) for event in events if event.get("type") == "item.completed"]
    completed_external = [item for item in completed_items if item.get("type") != "agent_message"]
    if completed_external:
        errors.append(f"successful external/tool item count is {len(completed_external)}")
    agent_messages = [item.get("text", "") for item in completed_items if item.get("type") == "agent_message"]
    if not agent_messages:
        errors.append("event stream has no completed agent message")
    else:
        try:
            if json.loads(agent_messages[-1]) != response:
                errors.append("raw response is not the final completed agent message")
        except json.JSONDecodeError:
            errors.append("final completed agent message is not JSON")

    if execution.get("exit_code") != 0:
        errors.append("worker execution exit_code is not zero")
    if execution.get("run_id") not in (None, root.name):
        errors.append("worker execution run_id mismatch")
    execution_external = execution.get("successful_external_action_count", 0)
    if execution_external not in (0, None):
        errors.append("execution ledger records a successful external action")

    if preflight.get("status", preflight.get("result")) != "PASS":
        errors.append("model-visible prompt preflight is not PASS")
    for key in ("forbidden_hit_count", "forbidden_path_token_hit_count", "forbidden_sibling_hits"):
        value = preflight.get(key)
        if value not in (None, 0):
            errors.append(f"prompt preflight reports forbidden hits: {key}={value}")
    for key in ("forbidden_hits", "forbidden_path_token_hits"):
        value = preflight.get(key)
        if value not in (None, []):
            errors.append(f"prompt preflight reports forbidden tokens: {key}")
    prompt_sha = execution.get("complete_model_visible_prompt_sha256", execution.get("prompt_sha256"))
    preflight_sha = preflight.get("complete_model_visible_prompt_sha256", preflight.get("verified_prompt_sha256"))
    if not isinstance(prompt_sha, str) or not re.fullmatch(r"[0-9a-f]{64}", prompt_sha):
        errors.append("execution lacks a valid complete model-visible prompt SHA-256")
    if preflight_sha is not None and prompt_sha != preflight_sha:
        errors.append("execution prompt hash does not match prompt preflight")
    prompt_size = execution.get("complete_model_visible_prompt_size_bytes", execution.get("prompt_size_bytes"))
    if not isinstance(prompt_size, int) or prompt_size <= 0:
        errors.append("execution lacks a positive complete model-visible prompt size")

    result = {
        "schema_version": "collatz-p1-successor-worker-output-validation/v1",
        "status": "PASS" if not errors else "FAIL",
        "errors": errors,
        "run_id": root.name,
        "response": file_identity(response_path),
        "schema": file_identity(schema_path),
        "events": file_identity(events_path),
        "stderr": file_identity(stderr_path),
        "prompt_preflight": file_identity(preflight_path),
        "execution": file_identity(execution_path),
        "exact_falsifier_replay": file_identity(exact_replay_path),
        "common_manifest": file_identity(common_manifest_path) if common_manifest_path else None,
        "target_card": file_identity(target_path) if target_path else None,
        "representation_count_after_duplicate_collapse": len(representations),
        "representation_keys": [list(key) for key in representation_by_key],
        "survivor_count": len(survivors),
        "cycle_outcome": ("no-survivor", "one-survivor", "two-survivors")[len(survivors)] if len(survivors) <= 2 else None,
        "completed_external_action_items": len(completed_external),
        "completed_agent_messages": len(agent_messages),
        "controller_only_token_hits": len(leaked_tokens),
        "target_card_only_visibility": not leaked_tokens,
        "leakage_status": "PASS" if not leaked_tokens else "FAIL",
        "mathematical_verdict_issued": False,
        "node_closure_authorized": False,
        "downstream_launch_authorized": False,
    }
    atomic_write_json(output_path, result)
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
