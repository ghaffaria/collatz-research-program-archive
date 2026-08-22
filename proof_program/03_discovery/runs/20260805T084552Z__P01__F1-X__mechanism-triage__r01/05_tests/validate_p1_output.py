#!/usr/bin/env python3
"""Validate the P1 structured response and isolation event stream without third-party packages."""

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
        "object": isinstance(instance, dict),
        "array": isinstance(instance, list),
        "string": isinstance(instance, str),
        "boolean": isinstance(instance, bool),
    }.get(expected, True)
    if not type_ok:
        return errors + [f"{where}: expected {expected}"]
    if isinstance(instance, dict):
        required = schema.get("required", [])
        errors.extend(f"{where}: missing {key}" for key in required if key not in instance)
        properties = schema.get("properties", {})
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
        if "pattern" in schema and re.search(schema["pattern"], instance) is None:
            errors.append(f"{where}: pattern mismatch")
    return errors


if len(sys.argv) != 6:
    raise SystemExit("usage: validate_p1_output.py RESPONSE SCHEMA EVENTS STDERR OUTPUT")

response_path, schema_path, events_path, stderr_path, output_path = map(Path, sys.argv[1:])
response = json.loads(response_path.read_text(encoding="utf-8"))
schema = json.loads(schema_path.read_text(encoding="utf-8"))
errors = validate_schema(response, schema)

representation_ids = [packet["representation_id"] for packet in response["representation_packets"]]
if len(representation_ids) != len(set(representation_ids)):
    errors.append("representation IDs are not unique")
titles = " ".join(packet["title"].lower() for packet in response["representation_packets"])
for direction in ("inverse", "rank", "2-adic", "binary-word"):
    if direction not in titles:
        errors.append(f"missing required representation direction: {direction}")
if response["metadata"]["p2_seen"] is not False:
    errors.append("p2_seen is not false")
if "2^N-1" not in response["falsifier_report_markdown"]:
    errors.append("mandatory 2^N-1 falsifier missing")
if "7,11,15" not in response["target_lock_markdown"].replace(" ", ""):
    errors.append("target residue set missing")
if len(response["survivor_packets"]) > 2:
    errors.append("survivor cap exceeded")

events = [json.loads(line) for line in events_path.read_text(encoding="utf-8").splitlines() if line]
completed_items = [event["item"] for event in events if event.get("type") == "item.completed"]
completed_external = [item for item in completed_items if item.get("type") != "agent_message"]
if completed_external:
    errors.append("completed external/tool item present")
agent_messages = [item.get("text", "") for item in completed_items if item.get("type") == "agent_message"]
if not agent_messages:
    errors.append("no completed agent message")
else:
    try:
        final_event_object = json.loads(agent_messages[-1])
        if final_event_object != response:
            errors.append("response is not the final completed agent message")
    except json.JSONDecodeError:
        errors.append("final completed agent message is not JSON")

stderr_text = stderr_path.read_text(encoding="utf-8")
failed_collaboration_attempts = stderr_text.count("collab spawn failed: no thread with id")
stderr_remainder = "\n".join(
    line for line in stderr_text.splitlines() if "collab spawn failed: no thread with id" not in line
)
if stderr_remainder.strip():
    errors.append("unexpected stderr content")

result = {
    "schema_version": "collatz-p1-output-validation/v1",
    "status": "PASS" if not errors else "FAIL",
    "schema_errors": errors,
    "representation_count": len(representation_ids),
    "representation_ids": representation_ids,
    "survivor_count": len(response["survivor_packets"]),
    "completed_external_action_items": len(completed_external),
    "completed_agent_messages": len(agent_messages),
    "failed_collaboration_attempts": failed_collaboration_attempts,
    "failed_collaboration_effect": "no child/thread created; no completed tool item; no data returned",
    "root_state": response["metadata"]["root_state"],
    "root_release_gate": response["metadata"]["root_release_gate"],
}
output_path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
if errors:
    raise SystemExit(1)
