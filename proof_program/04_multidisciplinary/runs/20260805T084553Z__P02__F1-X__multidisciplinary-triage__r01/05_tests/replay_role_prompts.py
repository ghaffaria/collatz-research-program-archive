#!/usr/bin/env python3
"""Rebuild all ephemeral injected prompts and compare them to execution-record hashes."""

import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path


if len(sys.argv) != 3:
    raise SystemExit("usage: replay_role_prompts.py RUN_ROOT OUTPUT_JSON")
root = Path(sys.argv[1]).resolve()
output = Path(sys.argv[2])
common = Path("[LOCAL_PROJECT_ROOT]/proof_program/02_phase_0_baseline/runs/20260805T074729Z__P00__baseline__g7-handoff-repair__r02/09_handoff/COMMON_INPUT_MANIFEST-v1.json")


def digest(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()


records = []
with tempfile.TemporaryDirectory(prefix="collatz-p2-prompt-replay.") as temp:
    temp = Path(temp)
    for scout_id in ("S01", "S02", "S03", "S04", "S05", "S06"):
        prompt = temp / f"{scout_id}.bin"
        subprocess.run(
            [str(root / "02_source/build_scout_prompt.sh"), str(root / "01_contract/scout_role_prompt.md"), str(root / f"01_contract/scout_schemas/{scout_id}.json"), str(root / f"01_contract/scout_cards/{scout_id}.md"), str(common), str(root / "00_input/input_validation.json"), "[LOCAL_USER_HOME]/.codex/skills/collatz-multidisciplinary", str(prompt)],
            check=True,
        )
        execution = json.loads((root / f"06_logs/scouts/{scout_id}/execution.json").read_text())
        records.append({"role": f"scout-{scout_id}", "replayed_sha256": digest(prompt), "recorded_sha256": execution["prompt_sha256"], "replayed_size_bytes": prompt.stat().st_size, "recorded_size_bytes": execution["prompt_size_bytes"], "match": digest(prompt) == execution["prompt_sha256"] and prompt.stat().st_size == execution["prompt_size_bytes"]})
    prompt = temp / "synthesis.bin"
    subprocess.run([str(root / "02_source/build_synthesis_prompt.sh"), str(root), str(common), str(root / "00_input/input_validation.json"), "[LOCAL_USER_HOME]/.codex/skills/collatz-multidisciplinary", str(prompt), str(root / "03_output/memo_seals.json")], check=True)
    execution = json.loads((root / "06_logs/synthesis/execution.json").read_text())
    records.append({"role":"synthesis","replayed_sha256":digest(prompt),"recorded_sha256":execution["prompt_sha256"],"replayed_size_bytes":prompt.stat().st_size,"recorded_size_bytes":execution["prompt_size_bytes"],"match":digest(prompt)==execution["prompt_sha256"] and prompt.stat().st_size==execution["prompt_size_bytes"]})
    prompt = temp / "audit-attempt01.bin"
    subprocess.run([str(root / "02_source/build_audit_prompt.sh"), str(root), str(common), str(root / "00_input/auditor_skill_validation.json"), "[LOCAL_USER_HOME]/.codex/skills/collatz-proof-auditor", str(prompt), str(root / "03_output/memo_seals.json")], check=True)
    execution = json.loads((root / "06_logs/audit/execution.json").read_text())
    audit_attempt = execution.get("attempt", 1)
    records.append({"role":f"audit-attempt{audit_attempt:02d}","replayed_sha256":digest(prompt),"recorded_sha256":execution["prompt_sha256"],"replayed_size_bytes":prompt.stat().st_size,"recorded_size_bytes":execution["prompt_size_bytes"],"match":digest(prompt)==execution["prompt_sha256"] and prompt.stat().st_size==execution["prompt_size_bytes"]})

result = {"schema_version":"collatz-p2-role-prompt-replay/v1","status":"PASS" if all(item["match"] for item in records) else "FAIL","records":records}
output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
if result["status"] != "PASS": raise SystemExit(1)
