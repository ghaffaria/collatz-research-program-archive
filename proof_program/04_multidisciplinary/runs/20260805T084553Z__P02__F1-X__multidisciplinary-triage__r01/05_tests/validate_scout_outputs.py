#!/usr/bin/env python3
"""Validate all six independent structured scout outputs and execution traces."""

import json
import re
import sys
from pathlib import Path


def validate_schema(instance, schema, where="$"):
    errors = []
    if "const" in schema and instance != schema["const"]:
        errors.append(f"{where}: const mismatch")
    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"{where}: enum mismatch")
    expected = schema.get("type")
    type_ok = {
        "object": isinstance(instance, dict), "array": isinstance(instance, list),
        "string": isinstance(instance, str), "boolean": isinstance(instance, bool),
    }.get(expected, True)
    if not type_ok:
        return errors + [f"{where}: expected {expected}"]
    if isinstance(instance, dict):
        properties = schema.get("properties", {})
        errors.extend(f"{where}: missing {key}" for key in schema.get("required", []) if key not in instance)
        if schema.get("additionalProperties") is False:
            errors.extend(f"{where}: unexpected {key}" for key in instance if key not in properties)
        for key, value in instance.items():
            if key in properties:
                errors.extend(validate_schema(value, properties[key], f"{where}.{key}"))
    if isinstance(instance, list):
        if len(instance) < schema.get("minItems", 0):
            errors.append(f"{where}: below minItems")
        if "maxItems" in schema and len(instance) > schema["maxItems"]:
            errors.append(f"{where}: above maxItems")
        if "items" in schema:
            for index, value in enumerate(instance):
                errors.extend(validate_schema(value, schema["items"], f"{where}[{index}]"))
    if isinstance(instance, str):
        if len(instance) < schema.get("minLength", 0):
            errors.append(f"{where}: below minLength")
        if "maxLength" in schema and len(instance) > schema["maxLength"]:
            errors.append(f"{where}: above maxLength")
    return errors


if len(sys.argv) != 3:
    raise SystemExit("usage: validate_scout_outputs.py RUN_ROOT OUTPUT_JSON")

root = Path(sys.argv[1]).resolve()
output = Path(sys.argv[2])
identities = json.loads((root / "01_contract/scout_identities.json").read_text(encoding="utf-8"))["scouts"]
results = []
global_errors = []
for identity in identities:
    scout_id = identity["scout_id"]
    response_path = root / f"02_source/raw_scout_responses/{scout_id}.json"
    schema_path = root / f"01_contract/scout_schemas/{scout_id}.json"
    events_path = root / f"06_logs/scouts/{scout_id}/events.jsonl"
    stderr_path = root / f"06_logs/scouts/{scout_id}/stderr.log"
    execution_path = root / f"06_logs/scouts/{scout_id}/execution.json"
    preflight_path = root / f"06_logs/scouts/{scout_id}/prompt_preflight.json"
    errors = []
    response = json.loads(response_path.read_text(encoding="utf-8"))
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    errors.extend(validate_schema(response, schema))
    execution = json.loads(execution_path.read_text(encoding="utf-8"))
    preflight = json.loads(preflight_path.read_text(encoding="utf-8"))
    if execution.get("exit_code") != 0:
        errors.append("nonzero role exit")
    if execution.get("completed_external_action_items") != 0:
        errors.append("completed external action")
    if preflight.get("status") != "PASS" or any(
        preflight.get(field) != 0 for field in (
            "remaining_skill_instruction_blocks", "platform_forbidden_hits",
            "injected_p1_hits", "injected_peer_card_hits",
        )
    ):
        errors.append("preflight visibility failure")
    if stderr_path.read_text(encoding="utf-8").strip():
        errors.append("nonempty stderr")

    events = [json.loads(line) for line in events_path.read_text(encoding="utf-8").splitlines() if line]
    completed = [event["item"] for event in events if event.get("type") == "item.completed"]
    external = [item for item in completed if item.get("type") != "agent_message"]
    agent_messages = [item.get("text", "") for item in completed if item.get("type") == "agent_message"]
    if external:
        errors.append("completed tool/external item in event stream")
    if len(agent_messages) != 1:
        errors.append("expected exactly one completed agent message")
    else:
        try:
            if json.loads(agent_messages[0]) != response:
                errors.append("response differs from completed agent message")
        except json.JSONDecodeError:
            errors.append("completed agent message is not JSON")

    serialized = json.dumps(response, ensure_ascii=False)
    if "20260805T084552Z__P01__F1-X__mechanism-triage__r01" in serialized:
        errors.append("forbidden exact P1 run identifier in response")
    for peer in identities:
        if peer["scout_id"] != scout_id and (
            f"SCOUT-{peer['scout_id']}" in serialized or peer["memo_id"] in serialized
        ):
            errors.append(f"peer identifier present: {peer['scout_id']}")
    if not re.search(r"2\^N\s*[-−]\s*1", serialized):
        errors.append("mandatory 2^N-1 family absent")
    memo_words = len(re.findall(r"\S+", response["memo_markdown"]))
    if not 450 <= memo_words <= 1150:
        errors.append(f"memo markdown word budget out of range: {memo_words}")

    thread_events = [event for event in events if event.get("type") == "thread.started"]
    usage_events = [event for event in events if event.get("type") == "turn.completed"]
    result = {
        "scout_id": scout_id,
        "memo_id": identity["memo_id"],
        "lens_id": identity["lens_id"],
        "status": "PASS" if not errors else "FAIL",
        "errors": errors,
        "memo_markdown_words": memo_words,
        "thread_id": thread_events[0].get("thread_id") if len(thread_events) == 1 else None,
        "usage": usage_events[-1].get("usage") if usage_events else None,
        "completed_external_action_items": len(external),
        "agent_message_count": len(agent_messages),
    }
    results.append(result)
    global_errors.extend(f"{scout_id}: {error}" for error in errors)

report = {
    "schema_version": "collatz-p2-scout-validation/v1",
    "status": "PASS" if not global_errors else "FAIL",
    "errors": global_errors,
    "scout_count": len(results),
    "scouts": results,
}
output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
if global_errors:
    raise SystemExit(1)
