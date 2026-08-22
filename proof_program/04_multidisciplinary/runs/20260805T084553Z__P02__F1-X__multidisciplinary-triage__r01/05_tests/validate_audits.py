#!/usr/bin/env python3
"""Validate both preserved audit attempts and the final independent gate recommendation."""

import json
import sys
from pathlib import Path


def resolve(schema, root_schema):
    if "$ref" not in schema: return schema
    ref = schema["$ref"]
    if not ref.startswith("#/"): raise ValueError("unsupported ref")
    node = root_schema
    for part in ref[2:].split("/"): node = node[part]
    return node


def validate(instance, schema, root_schema, where="$"):
    schema = resolve(schema, root_schema)
    errors = []
    if "const" in schema and instance != schema["const"]: errors.append(f"{where}: const mismatch")
    if "enum" in schema and instance not in schema["enum"]: errors.append(f"{where}: enum mismatch")
    expected = schema.get("type")
    checks = {"object":isinstance(instance,dict),"array":isinstance(instance,list),"string":isinstance(instance,str),"boolean":isinstance(instance,bool),"integer":isinstance(instance,int) and not isinstance(instance,bool)}
    if expected and not checks.get(expected, True): return [f"{where}: expected {expected}"]
    if isinstance(instance, dict):
        props = schema.get("properties", {})
        errors += [f"{where}: missing {key}" for key in schema.get("required", []) if key not in instance]
        if schema.get("additionalProperties") is False: errors += [f"{where}: unexpected {key}" for key in instance if key not in props]
        for key,value in instance.items():
            if key in props: errors += validate(value, props[key], root_schema, f"{where}.{key}")
    if isinstance(instance,list):
        if len(instance)<schema.get("minItems",0): errors.append(f"{where}: below minItems")
        if "maxItems" in schema and len(instance)>schema["maxItems"]: errors.append(f"{where}: above maxItems")
        if "items" in schema:
            for index,value in enumerate(instance): errors += validate(value,schema["items"],root_schema,f"{where}[{index}]")
    if isinstance(instance,str):
        if len(instance)<schema.get("minLength",0): errors.append(f"{where}: below minLength")
        if "maxLength" in schema and len(instance)>schema["maxLength"]: errors.append(f"{where}: above maxLength")
    return errors


if len(sys.argv)!=3: raise SystemExit("usage: validate_audits.py RUN_ROOT OUTPUT")
root=Path(sys.argv[1]).resolve(); output=Path(sys.argv[2])
schema=json.loads((root/"01_contract/auditor_output_schema.json").read_text())
attempts=[]; global_errors=[]
specs=[
    (1,root/"02_source/audit_response_attempt01.json",root/"06_logs/audit/events_attempt01.jsonl",root/"06_logs/audit/stderr_attempt01.log",root/"06_logs/audit/execution_attempt01.json",root/"06_logs/audit/prompt_preflight_attempt01.json"),
    (2,root/"02_source/audit_response.json",root/"06_logs/audit/events.jsonl",root/"06_logs/audit/stderr.log",root/"06_logs/audit/execution.json",root/"06_logs/audit/prompt_preflight.json"),
]
for number,response_path,events_path,stderr_path,execution_path,preflight_path in specs:
    response=json.loads(response_path.read_text()); errors=validate(response,schema,schema)
    events=[json.loads(line) for line in events_path.read_text().splitlines() if line]
    completed=[event["item"] for event in events if event.get("type")=="item.completed"]
    external=[item for item in completed if item.get("type")!="agent_message"]
    messages=[item.get("text","") for item in completed if item.get("type")=="agent_message"]
    if external: errors.append("completed external item")
    if len(messages)!=1: errors.append("agent message count not one")
    elif json.loads(messages[0])!=response: errors.append("response differs from final message")
    if stderr_path.read_text().strip(): errors.append("nonempty stderr")
    execution=json.loads(execution_path.read_text()); preflight=json.loads(preflight_path.read_text())
    if execution["exit_code"]!=0 or execution["completed_external_action_items"]!=0: errors.append("execution gate failed")
    if preflight["status"]!="PASS" or preflight["injected_p1_hits"]!=0: errors.append("preflight gate failed")
    expected_ids=[f"P2-S0{i}-v1" for i in range(1,7)]
    if [item["memo_id"] for item in response["memo_by_memo_audit"]]!=expected_ids: errors.append("memo audit identity/order mismatch")
    serialized=json.dumps(response,ensure_ascii=False)
    if "20260805T084552Z__P01__F1-X__mechanism-triage__r01" in serialized: errors.append("forbidden exact P1 identifier")
    attempts.append({"attempt":number,"structural_status":"PASS" if not errors else "FAIL","errors":errors,"independent_verdict":response["independent_verdict"],"gate_recommendation":response["gate_recommendation"],"blocking_count":len(response["blocking_findings"]),"memo_statuses":{item["memo_id"]:item["audit_status"] for item in response["memo_by_memo_audit"]},"completed_external_action_items":len(external)})
    global_errors += [f"attempt {number}: {error}" for error in errors]

final=json.loads((root/"02_source/audit_response.json").read_text())
if final["independent_verdict"] not in {"PASS","PASS_WITH_LIMITATIONS"}: global_errors.append("final audit did not pass")
if final["gate_recommendation"]!="P2_GATE_PASS_SEALED_AUDITED": global_errors.append("final gate recommendation not pass")
if final["blocking_findings"]: global_errors.append("final audit has blocking findings")
replay=json.loads((root/"05_tests/role_prompt_replay_attempt02.json").read_text())
if replay["status"]!="PASS" or replay["records"][-1]["role"]!="audit-attempt02" or not replay["records"][-1]["match"]: global_errors.append("audit attempt02 prompt replay failed")
report={"schema_version":"collatz-p2-audit-validation/v1","status":"PASS" if not global_errors else "FAIL","errors":global_errors,"attempts":attempts,"final_independent_verdict":final["independent_verdict"],"final_gate_recommendation":final["gate_recommendation"],"final_blocking_count":len(final["blocking_findings"]),"root_state":final["metadata"]["root_state"],"root_release_gate":final["metadata"]["root_release_gate"]}
output.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
if global_errors: raise SystemExit(1)
