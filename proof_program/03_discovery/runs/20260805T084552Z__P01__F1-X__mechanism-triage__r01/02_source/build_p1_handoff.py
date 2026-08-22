#!/usr/bin/env python3
"""Build the frozen P1 branch handoff from canonical run artifacts."""

import hashlib
import json
import sys
from datetime import datetime
from pathlib import Path


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


if len(sys.argv) != 2:
    raise SystemExit("usage: build_p1_handoff.py RUN_ROOT")

root = Path(sys.argv[1]).resolve()
response_path = root / "02_source/p1_agent_response.json"
response = json.loads(response_path.read_text(encoding="utf-8"))
execution = json.loads((root / "06_logs/p1_execution.json").read_text(encoding="utf-8"))
validation = json.loads((root / "05_tests/p1_output_validation.json").read_text(encoding="utf-8"))
events = [json.loads(line) for line in (root / "06_logs/p1_agent_events.jsonl").read_text(encoding="utf-8").splitlines() if line]
usage = next(event["usage"] for event in reversed(events) if event.get("type") == "turn.completed")
started = datetime.fromisoformat(execution["started_at_utc"].replace("Z", "+00:00"))
finished = datetime.fromisoformat(execution["finished_at_utc"].replace("Z", "+00:00"))


def artifact(relative: str):
    path = root / relative
    return {
        "absolute_path": str(path),
        "size_bytes": path.stat().st_size,
        "sha256": sha256(path),
    }


representations = []
for packet in response["representation_packets"]:
    relative = f"03_output/representation_packets/{packet['representation_id']}.md"
    representations.append(
        {
            "representation_id": packet["representation_id"],
            "title": packet["title"],
            "status": packet["status"],
            "decision": packet["decision"],
            "exact_advantage": packet["exact_advantage"],
            "bridge_deficit": packet["bridge_deficit"],
            "falsifier_result": packet["falsifier_result"],
            "packet": artifact(relative),
        }
    )

handoff = {
    "schema_version": "collatz-p1-branch-packet/v1",
    "run_id": response["metadata"]["run_id"],
    "from_phase": "P1 Discovery",
    "branch_id": "F_first_descent/F1-X",
    "objective_id": "OBJ-001-F1X-MECHANISM-TRIAGE",
    "common_manifest_sha256": response["metadata"]["common_manifest_sha256"],
    "target_statement": "For every integer n>1 with n mod 16 in {7,11,15}, there exists k>=1 such that raw C^k(n)<n; every positive lift is in scope and descent is below the original start.",
    "morphology": "universal-existential, infinite arithmetic domain, local-to-global and nonuniform-time bridge",
    "candidate_representations": representations,
    "exact_advantage": [packet["exact_advantage"] for packet in response["representation_packets"]],
    "bridge_deficit": artifact("03_output/bridge_deficit.md"),
    "obstruction_or_falsifier": artifact("03_output/obstruction_first_report.md"),
    "adversarial_results": {
        "report": artifact("03_output/falsifier_report.md"),
        "exact_replay": artifact("05_tests/falsifier_replay_results.json"),
        "mandatory_family": "2^N-1 handled symbolically for arbitrary N; finite replay is diagnostic only",
    },
    "sub_dag": artifact("03_output/morphology_and_initial_dag.md"),
    "decision": "kill",
    "cycle_outcome": "no-survivor",
    "survivor_packets": [],
    "rejected_candidates": artifact("03_output/rejected_candidate_ledger.md"),
    "prompt": artifact("01_contract/p1_role_prompt.md"),
    "prompt_injection": {
        "sha256": execution["prompt_sha256"],
        "size_bytes": execution["prompt_size_bytes"],
        "reconstruction_script": artifact("02_source/build_injected_prompt.sh"),
    },
    "model": execution["model"],
    "runtime": {
        "codex": "codex-cli 0.146.0-alpha.9.2",
        "binary_sha256": "d96ae1ca1ff6fc8587842fa04c92d3ee4d31651a811c2f89b65fcfd9c28473e2",
        "reasoning_effort": execution["reasoning_effort"],
    },
    "context_policy": "fresh codex exec --ephemeral; zero-read filesystem; injected verified bytes; external research surfaces disabled",
    "budget": {
        "contexts": 1,
        "representations": "3-6",
        "survivors": "0-2",
        "continuation": "none",
    },
    "latency_seconds": int((finished - started).total_seconds()),
    "token_cost_or_not_observable": {
        "usage": usage,
        "monetary_cost": "not-observable-from-agent-harness",
    },
    "leakage_check": {
        "p2_seen": False,
        "forbidden_sibling_hits": 0,
        "completed_external_action_items": validation["completed_external_action_items"],
        "failed_collaboration_attempts": validation["failed_collaboration_attempts"],
        "failed_attempt_effect": validation["failed_collaboration_effect"],
        "platform_instruction_tcb": "hash-reviewed fixed Codex system/developer instructions; no sibling research artifact",
    },
    "output": artifact("02_source/p1_agent_response.json"),
    "output_validation": artifact("05_tests/p1_output_validation.json"),
    "open_obligations": artifact("09_handoff/open_obligations.md"),
    "gate_verdict": "P1_GATE_PASS_NO_SURVIVOR",
    "mathematical_state": {
        "F1-X": "open",
        "F1": "open",
        "root_theorem": "open",
        "root_release_gate": "FAIL",
        "closed_nodes": [],
    },
    "p3_input_proposal": {
        "P1_survivor_packets": [],
        "status": "no P1 survivor is eligible for P3",
        "P3_started": False,
    },
}
(root / "09_handoff/handoff.json").write_text(
    json.dumps(handoff, indent=2, sort_keys=True) + "\n", encoding="utf-8"
)
