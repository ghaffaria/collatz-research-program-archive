#!/usr/bin/env python3
"""Final content validation before the manifest is created."""

import hashlib
import json
import os
import sys
from pathlib import Path


if len(sys.argv) != 3:
    raise SystemExit("usage: validate_p1_premanifest.py RUN_ROOT OUTPUT_JSON")

root = Path(sys.argv[1]).resolve()
output = Path(sys.argv[2])
errors = []
required = [
    "00_input/input_validation.json",
    "00_input/frozen_input_inventory.json",
    "01_contract/discovery_contract.md",
    "01_contract/context_visibility_policy.md",
    "02_source/p1_agent_response.json",
    "03_output/obstruction_first_report.md",
    "03_output/representation_tournament.md",
    "03_output/rejected_candidate_ledger.md",
    "03_output/no_survivor.md",
    "03_output/bridge_deficit.md",
    "03_output/falsifier_report.md",
    "05_tests/falsifier_replay_results.json",
    "05_tests/p1_output_validation.json",
    "06_logs/commands.md",
    "06_logs/failures.md",
    "07_environment/environment_probe.json",
    "09_handoff/handoff.json",
    "09_handoff/open_obligations.md",
]
for relative in required:
    path = root / relative
    if not path.is_file() or path.is_symlink() or path.stat().st_size == 0:
        errors.append(f"missing, empty, or non-regular required artifact: {relative}")

for path in root.rglob("*"):
    if path.is_symlink():
        errors.append(f"symlink forbidden: {path.relative_to(root)}")

for relative in (
    "00_input/input_validation.json",
    "05_tests/falsifier_replay_results.json",
    "05_tests/p1_output_validation.json",
):
    data = json.loads((root / relative).read_text(encoding="utf-8"))
    if data.get("status", data.get("overall")) != "PASS":
        errors.append(f"non-PASS validation: {relative}")

response = json.loads((root / "02_source/p1_agent_response.json").read_text(encoding="utf-8"))
handoff = json.loads((root / "09_handoff/handoff.json").read_text(encoding="utf-8"))
if len(response["representation_packets"]) not in range(3, 7):
    errors.append("representation count outside 3-6")
if len(response["survivor_packets"]) > 2:
    errors.append("survivor cap exceeded")
if handoff.get("gate_verdict") != "P1_GATE_PASS_NO_SURVIVOR":
    errors.append("unexpected gate verdict")
if handoff.get("mathematical_state", {}).get("closed_nodes") != []:
    errors.append("mathematical node closure claimed")
if handoff.get("mathematical_state", {}).get("root_release_gate") != "FAIL":
    errors.append("root release gate changed")

p2_path = root.parents[2] / "04_multidisciplinary/runs/20260805T084553Z__P02__F1-X__multidisciplinary-triage__r01"
if p2_path.exists():
    errors.append("P2 run existed before P1 premanifest freeze")

result = {
    "schema_version": "collatz-p1-premanifest-validation/v1",
    "status": "PASS" if not errors else "FAIL",
    "errors": errors,
    "required_artifact_count": len(required),
    "representation_count": len(response["representation_packets"]),
    "survivor_count": len(response["survivor_packets"]),
    "p2_run_absent_at_validation": not p2_path.exists(),
    "gate_verdict": handoff.get("gate_verdict"),
    "root_theorem": handoff.get("mathematical_state", {}).get("root_theorem"),
    "root_release_gate": handoff.get("mathematical_state", {}).get("root_release_gate"),
}
output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
if errors:
    raise SystemExit(1)
