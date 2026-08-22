#!/usr/bin/env python3
"""Validate the non-integrative synthesis response, provenance, and event stream."""

import json
import sys
from pathlib import Path


def validate(instance, schema, where="$"):
    errors = []
    if "const" in schema and instance != schema["const"]:
        errors.append(f"{where}: const mismatch")
    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"{where}: enum mismatch")
    expected = schema.get("type")
    checks = {
        "object": isinstance(instance, dict), "array": isinstance(instance, list),
        "string": isinstance(instance, str), "boolean": isinstance(instance, bool),
        "integer": isinstance(instance, int) and not isinstance(instance, bool),
    }
    if expected and not checks.get(expected, True):
        return [f"{where}: expected {expected}"]
    if isinstance(instance, dict):
        props = schema.get("properties", {})
        errors += [f"{where}: missing {key}" for key in schema.get("required", []) if key not in instance]
        if schema.get("additionalProperties") is False:
            errors += [f"{where}: unexpected {key}" for key in instance if key not in props]
        for key, value in instance.items():
            if key in props:
                errors += validate(value, props[key], f"{where}.{key}")
    if isinstance(instance, list):
        if len(instance) < schema.get("minItems", 0): errors.append(f"{where}: below minItems")
        if "maxItems" in schema and len(instance) > schema["maxItems"]: errors.append(f"{where}: above maxItems")
        if "items" in schema:
            for index, value in enumerate(instance): errors += validate(value, schema["items"], f"{where}[{index}]")
    if isinstance(instance, str):
        if len(instance) < schema.get("minLength", 0): errors.append(f"{where}: below minLength")
        if "maxLength" in schema and len(instance) > schema["maxLength"]: errors.append(f"{where}: above maxLength")
    return errors


if len(sys.argv) != 3:
    raise SystemExit("usage: validate_synthesis.py RUN_ROOT OUTPUT")
root = Path(sys.argv[1]).resolve()
output = Path(sys.argv[2])
response = json.loads((root / "02_source/synthesis_response.json").read_text(encoding="utf-8"))
schema = json.loads((root / "01_contract/synthesis_output_schema.json").read_text(encoding="utf-8"))
errors = validate(response, schema)
seals = json.loads((root / "03_output/memo_seals.json").read_text(encoding="utf-8"))["memos"]
expected_ids = [item["memo_id"] for item in seals]
actual_ids = [item["memo_id"] for item in response["memo_inventory"]]
if actual_ids != expected_ids:
    errors.append("memo inventory order/identity differs from seal ledger")
if not all(item["preserved_separately"] for item in response["memo_inventory"]):
    errors.append("memo collapsed in inventory")
for scout_id in ("S01", "S02", "S03", "S04", "S05", "S06"):
    if scout_id not in response["dissent_matrix_markdown"]:
        errors.append(f"dissent matrix omits {scout_id}")
serialized = json.dumps(response, ensure_ascii=False)
if "20260805T084552Z__P01__F1-X__mechanism-triage__r01" in serialized:
    errors.append("exact forbidden P1 identifier present")

events = [json.loads(line) for line in (root / "06_logs/synthesis/events.jsonl").read_text(encoding="utf-8").splitlines() if line]
completed = [event["item"] for event in events if event.get("type") == "item.completed"]
external = [item for item in completed if item.get("type") != "agent_message"]
messages = [item.get("text", "") for item in completed if item.get("type") == "agent_message"]
if external: errors.append("completed external action in synthesis")
if len(messages) != 1: errors.append("synthesis agent-message count is not one")
elif json.loads(messages[0]) != response: errors.append("response differs from final synthesis message")
if (root / "06_logs/synthesis/stderr.log").read_text(encoding="utf-8").strip(): errors.append("nonempty synthesis stderr")
execution = json.loads((root / "06_logs/synthesis/execution.json").read_text(encoding="utf-8"))
preflight = json.loads((root / "06_logs/synthesis/prompt_preflight.json").read_text(encoding="utf-8"))
if execution["exit_code"] != 0 or execution["completed_external_action_items"] != 0: errors.append("synthesis execution gate failed")
if preflight["status"] != "PASS" or not preflight["memos_presealed"] or preflight["audit_visible"]: errors.append("synthesis visibility gate failed")

report = {
    "schema_version": "collatz-p2-synthesis-validation/v1",
    "status": "PASS" if not errors else "FAIL",
    "errors": errors,
    "memo_inventory_exact": actual_ids == expected_ids,
    "memo_count": len(actual_ids),
    "dissent_all_scouts_present": all(s in response["dissent_matrix_markdown"] for s in ("S01","S02","S03","S04","S05","S06")),
    "completed_external_action_items": len(external),
    "integration_started": response["metadata"]["integration_started"],
    "root_state": response["metadata"]["root_state"],
    "root_release_gate": response["metadata"]["root_release_gate"],
}
output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
if errors: raise SystemExit(1)
