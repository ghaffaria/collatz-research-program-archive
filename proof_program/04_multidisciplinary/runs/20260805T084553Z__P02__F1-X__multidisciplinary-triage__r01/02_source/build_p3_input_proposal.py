#!/usr/bin/env python3
"""Build the exact, non-executing P3 admission proposal from frozen P1/P2 bytes."""

import hashlib,json,sys
from pathlib import Path
if len(sys.argv)!=2: raise SystemExit("usage: build_p3_input_proposal.py P2_RUN_ROOT")
root=Path(sys.argv[1]).resolve()
p1=Path("[LOCAL_PROJECT_ROOT]/proof_program/03_discovery/runs/20260805T084552Z__P01__F1-X__mechanism-triage__r01")
def sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def art(path): path=Path(path); return {"absolute_path":str(path),"size_bytes":path.stat().st_size,"sha256":sha(path)}
p1_handoff=json.loads((p1/"09_handoff/handoff.json").read_text())
if p1_handoff["cycle_outcome"]!="no-survivor" or p1_handoff["survivor_packets"]!=[]: raise SystemExit("P1 survivor state mismatch")
memo_seals=json.loads((root/"03_output/memo_seals.json").read_text())["memos"]
proposal={
 "schema_version":"collatz-p3-input-proposal/v1",
 "status":"NO_ADMISSIBLE_P3_INTEGRATION_INPUT",
 "admissible_for_P3_integration":False,
 "reason":"P1 survivor set is empty; the mandatory P1-survivor component of the authoritative P3 input schema cannot be populated.",
 "P3_started":False,
 "integration_started":False,
 "integration_possibility":"likely unavailable on current bytes: P1 has no survivor and P2 primarily contains parallel obstructions; genuine interaction/deletion testing was not run and remains P3-only.",
 "common_manifest_sha256":"87c0354d2cbe8d6ef4b313da300c0caba3caed1d7a959762d8634f3a1247aec1",
 "missing_required_component":{"P1_survivor_packets":[],"P1_outcome_artifacts":[art(p1/"03_output/no_survivor.md"),art(p1/"09_handoff/handoff.json"),art(p1/"08_manifest/manifest.json")]},
 "review_only_hash_pinned_candidate_packet":{
   "purpose":"only if a future user explicitly authorizes P3 admission/bypass review; not authorization to integrate",
   "P2_raw_memos":[{"memo_id":item["memo_id"],"artifact":art(item["memo_path"])} for item in memo_seals],
   "P2_synthesis":[art(root/"03_output/synthesis/non_collapsing_synthesis.md"),art(root/"03_output/synthesis/dissent_matrix.md"),art(root/"03_output/synthesis_successor/synthesis_packet_v2.json")],
   "P2_audit":[art(root/"02_source/audit_response.json"),art(root/"03_output/audit/independent_audit_report.md"),art(root/"03_output/audit/corrected_scope_ledger.md"),art(root/"03_output/audit/audit_seal.json")],
   "open_obligations":art(root/"09_handoff/open_obligations.md")
 },
 "required_future_outcome_if_no_interaction":"versioned no-genuine-integration-bypass, only after explicit P3 authorization",
 "root_theorem":"open","root_release_gate":"FAIL"
}
(root/"09_handoff/p3_input_proposal.json").write_text(json.dumps(proposal,indent=2,sort_keys=True)+"\n")
