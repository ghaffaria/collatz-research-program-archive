#!/usr/bin/env python3
"""Bind final audit inputs, execution, outputs, and preserved failed attempt; then seal."""

import hashlib,json,sys
from datetime import datetime,timezone
from pathlib import Path
if len(sys.argv)!=2: raise SystemExit("usage: seal_audit.py RUN_ROOT")
root=Path(sys.argv[1]).resolve()
validation=json.loads((root/"05_tests/audit_validation.json").read_text())
if validation["status"]!="PASS": raise SystemExit("audit validation failed")
def sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def art(path): path=Path(path); return {"absolute_path":str(path),"size_bytes":path.stat().st_size,"sha256":sha(path)}
events=[json.loads(line) for line in (root/"06_logs/audit/events.jsonl").read_text().splitlines() if line]
thread=next(event["thread_id"] for event in events if event.get("type")=="thread.started")
usage=next(event["usage"] for event in events if event.get("type")=="turn.completed")
execution=json.loads((root/"06_logs/audit/execution.json").read_text())
response=json.loads((root/"02_source/audit_response.json").read_text())
output_paths=[root/"02_source/audit_response.json",root/"05_tests/audit_validation.json",root/"05_tests/role_prompt_replay_attempt02.json"]+sorted((root/"03_output/audit").glob("*"))+sorted((root/"06_logs/audit").glob("*"))
output_paths=[path for path in output_paths if path.is_file() and path.name not in {"audit_seal.json","audit_seal.sha256"}]
seal={
 "schema_version":"collatz-p2-independent-audit-seal/v1",
 "sealed_at_utc":datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00","Z"),
 "inputs":{"common_manifest_sha256":"87c0354d2cbe8d6ef4b313da300c0caba3caed1d7a959762d8634f3a1247aec1","memo_seal":art(root/"03_output/memo_seals.json"),"scout_packet_index":art(root/"03_output/scout_packets/index.json"),"synthesis_successor_packet":art(root/"03_output/synthesis_successor/synthesis_packet_v2.json"),"synthesis_successor_sidecar":art(root/"03_output/synthesis_successor/synthesis_packet_v2.sha256")},
 "execution":{"attempt":2,"thread_id":thread,"prompt_sha256":execution["prompt_sha256"],"prompt_size_bytes":execution["prompt_size_bytes"],"prompt_replay_match":True,"model":execution["model"],"reasoning_effort":execution["reasoning_effort"],"usage":usage,"monetary_cost":"not-observable-from-agent-harness","completed_external_action_items":execution["completed_external_action_items"]},
 "preserved_prior_attempt":{"response":art(root/"02_source/audit_response_attempt01.json"),"verdict":"FAIL","gate_recommendation":"P2_GATE_FAIL"},
 "final_verdict":response["independent_verdict"],"gate_recommendation":response["gate_recommendation"],"blocking_findings":response["blocking_findings"],"root_theorem":"open","root_release_gate":"FAIL","P3_started":False,
 "artifacts":[art(path) for path in output_paths]
}
seal_path=root/"03_output/audit/audit_seal.json"; seal_path.write_text(json.dumps(seal,indent=2,sort_keys=True)+"\n")
sidecar=root/"03_output/audit/audit_seal.sha256"; sidecar.write_text(f"{sha(seal_path)}  audit_seal.json\n")
for path in output_paths+[seal_path,sidecar]: path.chmod(0o444)
