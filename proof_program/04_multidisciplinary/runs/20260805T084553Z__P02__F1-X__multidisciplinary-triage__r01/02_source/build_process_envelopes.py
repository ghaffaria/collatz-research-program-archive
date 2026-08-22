#!/usr/bin/env python3
"""Wrap immutable scout/synthesis bytes in complete versioned process envelopes."""

import hashlib
import json
import sys
from datetime import datetime
from pathlib import Path


if len(sys.argv) != 2: raise SystemExit("usage: build_process_envelopes.py RUN_ROOT")
root = Path(sys.argv[1]).resolve()


def sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def artifact(path):
    path = Path(path)
    return {"absolute_path": str(path), "size_bytes": path.stat().st_size, "sha256": sha(path)}
def seconds(start, finish):
    a = datetime.fromisoformat(start.replace("Z", "+00:00")); b = datetime.fromisoformat(finish.replace("Z", "+00:00")); return int((b-a).total_seconds())


input_validation = json.loads((root / "00_input/input_validation.json").read_text())
identities = json.loads((root / "01_contract/scout_identities.json").read_text())["scouts"]
seals = {item["scout_id"]: item for item in json.loads((root / "03_output/memo_seals.json").read_text())["memos"]}
scout_validation = {item["scout_id"]: item for item in json.loads((root / "05_tests/scout_validation.json").read_text())["scouts"]}
prompt_replay = {item["role"]: item for item in json.loads((root / "05_tests/role_prompt_replay.json").read_text())["records"]}
packet_dir = root / "03_output/scout_packets"
packet_dir.mkdir(exist_ok=True)
packet_index = []

for identity in identities:
    scout_id = identity["scout_id"]
    response = json.loads((root / f"02_source/raw_scout_responses/{scout_id}.json").read_text())
    execution = json.loads((root / f"06_logs/scouts/{scout_id}/execution.json").read_text())
    preflight = json.loads((root / f"06_logs/scouts/{scout_id}/prompt_preflight.json").read_text())
    events = [json.loads(line) for line in (root / f"06_logs/scouts/{scout_id}/events.jsonl").read_text().splitlines() if line]
    usage = next(event["usage"] for event in events if event.get("type") == "turn.completed")
    thread_id = next(event["thread_id"] for event in events if event.get("type") == "thread.started")
    common_inputs = [{"artifact_id": record["artifact_id"], "absolute_path": record["absolute_path"], "size_bytes": record["actual_size_bytes"], "sha256": record["actual_sha256"]} for record in input_validation["records"]]
    packet = {
        "schema_version": "collatz-p2-specialist-memo-packet/v1",
        "run_id": "20260805T084553Z__P02__F1-X__multidisciplinary-triage__r01",
        "memo_id": identity["memo_id"],
        "scout_id": scout_id,
        "discipline_card_hash": identity["card_sha256"],
        "common_manifest_sha256": "87c0354d2cbe8d6ef4b313da300c0caba3caed1d7a959762d8634f3a1247aec1",
        "sealed_input_list": {
            "common_manifest": artifact("[LOCAL_PROJECT_ROOT]/proof_program/02_phase_0_baseline/runs/20260805T074729Z__P00__baseline__g7-handoff-repair__r02/09_handoff/COMMON_INPUT_MANIFEST-v1.json"),
            "common_records": common_inputs,
            "own_card": artifact(identity["card_path"]),
            "own_schema": artifact(identity["schema_path"]),
            "role_prompt": artifact(root / "01_contract/scout_role_prompt.md"),
            "role_skill_tree": {"absolute_path":"[LOCAL_USER_HOME]/.codex/skills/collatz-multidisciplinary","tree_sha256":"591e67406fa57d5b98c11e54b77129c46c52ab1478dc30f70eee59587b6c980f","file_count":5},
        },
        "question_answered": "From the assigned lens, propose or refute one precise bounded mechanism/sub-obligation for raw F1-X over every lift of 7,11,15 mod 16, with 2^N-1 mandatory.",
        "definitions": response["mathematical_object"],
        "assumptions": response["assumptions"],
        "contribution": {"proposal":response["proposal"],"possible_relation_to_f1x":response["possible_relation_to_f1x"],"exact_advantage":response["exact_advantage"],"status":response["proposed_status"]},
        "exact_limitation": {"claim_scope_limit":response["claim_scope_limit"],"why_not_proof":response["why_not_proof"],"missing_bridge":response["missing_bridge"]},
        "obstruction": response["falsifier_result_or_protocol"],
        "falsifier": response["falsifier"],
        "candidate_proof_obligation": response["candidate_obligation"],
        "forbidden_inference_check": response["forbidden_inference_check"],
        "rejected_candidates": response["rejected_ideas"],
        "prompt": {"role_prompt":artifact(root / "01_contract/scout_role_prompt.md"),"injected_prompt_sha256":execution["prompt_sha256"],"injected_prompt_size_bytes":execution["prompt_size_bytes"],"replay":prompt_replay[f"scout-{scout_id}"]},
        "model_runtime_context_policy": {"model":execution["model"],"reasoning_effort":execution["reasoning_effort"],"runtime":"codex-cli 0.146.0-alpha.9.2; binary sha256 d96ae1ca1ff6fc8587842fa04c92d3ee4d31651a811c2f89b65fcfd9c28473e2","thread_id":thread_id,"context":"fresh ephemeral zero-read; no resume/fork; no model-controlled paths","platform_instruction_tcb":preflight["platform_instruction_tcb"]},
        "word_time_budget": {"memo":"approximately 800 Persian words plus exact definitions/obligations","canonical_word_count":seals[scout_id]["canonical_word_count"],"time":"one bounded turn; no continuation"},
        "latency_seconds": seconds(execution["started_at_utc"], execution["finished_at_utc"]),
        "token_cost_or_not_observable": {"usage":usage,"monetary_cost":"not-observable-from-agent-harness"},
        "leakage_check": {"permitted_research_inputs":"29 common records + own card + role controls only","model_controlled_filesystem":"root denied","attempted_model_path_reads":0,"completed_external_action_items":execution["completed_external_action_items"],"injected_p1_hits":preflight["injected_p1_hits"],"injected_peer_card_hits":preflight["injected_peer_card_hits"],"p1_seen":False,"peer_memos_seen":False,"synthesis_seen":False,"event_log":artifact(root / f"06_logs/scouts/{scout_id}/events.jsonl"),"preflight":artifact(root / f"06_logs/scouts/{scout_id}/prompt_preflight.json")},
        "output": {"canonical_memo":artifact(root / f"03_output/memos/{scout_id}.md"),"raw_response":artifact(root / f"02_source/raw_scout_responses/{scout_id}.json"),"sealed_at_utc":seals[scout_id]["sealed_at_utc"],"immutable":True},
    }
    path = packet_dir / f"{scout_id}.json"
    path.write_text(json.dumps(packet, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    packet_index.append({"scout_id":scout_id,"memo_id":identity["memo_id"],"packet":artifact(path)})

index_path = packet_dir / "index.json"
index_path.write_text(json.dumps({"schema_version":"collatz-p2-specialist-packet-index/v1","packet_count":6,"packets":packet_index}, indent=2, sort_keys=True) + "\n", encoding="utf-8")

synthesis_execution = json.loads((root / "06_logs/synthesis/execution.json").read_text())
synthesis_events = [json.loads(line) for line in (root / "06_logs/synthesis/events.jsonl").read_text().splitlines() if line]
synthesis_usage = next(event["usage"] for event in synthesis_events if event.get("type") == "turn.completed")
synthesis_thread = next(event["thread_id"] for event in synthesis_events if event.get("type") == "thread.started")
synthesis_seal = json.loads((root / "03_output/synthesis/synthesis_seal.json").read_text())
synthesis_packet = {
    "schema_version":"collatz-p2-synthesis-packet/v2",
    "run_id":"20260805T084553Z__P02__F1-X__multidisciplinary-triage__r01",
    "successor_scope":"process-envelope successor only; sealed synthesis content bytes unchanged",
    "common_manifest_sha256":"87c0354d2cbe8d6ef4b313da300c0caba3caed1d7a959762d8634f3a1247aec1",
    "input_memo_binding":[{"memo_id":item["memo_id"],"scout_id":item["scout_id"],"absolute_path":item["memo_path"],"size_bytes":item["memo_size_bytes"],"sha256":item["memo_sha256"],"sealed_at_utc":item["sealed_at_utc"]} for item in seals.values()],
    "input_memo_seal":artifact(root / "03_output/memo_seals.json"),
    "input_memo_hash_ledger":artifact(root / "03_output/memo_hashes.sha256"),
    "input_scout_packet_index":artifact(index_path),
    "prompt":{"role_prompt":artifact(root / "01_contract/synthesis_role_prompt.md"),"schema":artifact(root / "01_contract/synthesis_output_schema.json"),"builder":artifact(root / "02_source/build_synthesis_prompt.sh"),"injected_prompt_sha256":synthesis_execution["prompt_sha256"],"injected_prompt_size_bytes":synthesis_execution["prompt_size_bytes"],"replay":prompt_replay["synthesis"]},
    "execution":{"model":synthesis_execution["model"],"reasoning_effort":synthesis_execution["reasoning_effort"],"thread_id":synthesis_thread,"latency_seconds":seconds(synthesis_execution["started_at_utc"],synthesis_execution["finished_at_utc"]),"usage":synthesis_usage,"monetary_cost":"not-observable-from-agent-harness","completed_external_action_items":synthesis_execution["completed_external_action_items"],"context":"fresh ephemeral zero-read; common + six exact sealed memos"},
    "visibility":{"p1_seen":False,"audit_seen":False,"memos_presealed":True,"preflight":artifact(root / "06_logs/synthesis/prompt_preflight.json")},
    "outputs":synthesis_seal["artifacts"],
    "original_synthesis_seal":artifact(root / "03_output/synthesis/synthesis_seal.json"),
    "non_integrative":True,
    "integration_started":False,
    "root_theorem":"open",
    "root_release_gate":"FAIL",
}
successor_dir = root / "03_output/synthesis_successor"
successor_dir.mkdir(exist_ok=True)
synthesis_packet_path = successor_dir / "synthesis_packet_v2.json"
synthesis_packet_path.write_text(json.dumps(synthesis_packet, indent=2, sort_keys=True) + "\n", encoding="utf-8")
(successor_dir / "synthesis_packet_v2.sha256").write_text(f"{sha(synthesis_packet_path)}  synthesis_packet_v2.json\n", encoding="utf-8")

for path in list(packet_dir.glob("*")) + list(successor_dir.glob("*")) + [root / "05_tests/role_prompt_replay.json"]:
    if path.is_file(): path.chmod(0o444)
