#!/usr/bin/env python3
"""Final P2 content/provenance gate before manifest creation."""

import hashlib,json,stat,sys
from pathlib import Path
if len(sys.argv)!=3: raise SystemExit("usage: validate_p2_premanifest.py RUN_ROOT OUTPUT")
root=Path(sys.argv[1]).resolve(); output=Path(sys.argv[2]); errors=[]
required=[
 "00_input/input_validation.json","00_input/auditor_skill_validation.json","01_contract/multidisciplinary_contract.md","01_contract/scout_identities.json","03_output/memo_seals.json","03_output/context_visibility_ledger.json","03_output/synthesis/non_collapsing_synthesis.md","03_output/synthesis/dissent_matrix.md","03_output/synthesis/synthesis_seal.json","03_output/synthesis_successor/synthesis_packet_v2.json","03_output/audit/independent_audit_report.md","03_output/audit/audit_seal.json","05_tests/scout_validation.json","05_tests/synthesis_validation.json","05_tests/audit_validation.json","05_tests/falsifier_replay_results.json","06_logs/commands.md","06_logs/failures.md","07_environment/environment_probe.json","09_handoff/open_obligations.md","09_handoff/p3_input_proposal.json","09_handoff/handoff.json"]
for rel in required:
 p=root/rel
 if not p.is_file() or p.is_symlink() or p.stat().st_size==0: errors.append(f"missing/empty/nonregular: {rel}")
for path in root.rglob("*"):
 if path.is_symlink(): errors.append(f"symlink forbidden: {path.relative_to(root)}")
for rel in ("00_input/input_validation.json","00_input/auditor_skill_validation.json"):
 if json.loads((root/rel).read_text()).get("overall")!="PASS": errors.append(f"input validation failed: {rel}")
for rel in ("05_tests/scout_validation.json","05_tests/synthesis_validation.json","05_tests/audit_validation.json","05_tests/falsifier_replay_results.json","05_tests/role_prompt_replay.json","05_tests/role_prompt_replay_attempt02.json"):
 if json.loads((root/rel).read_text()).get("status")!="PASS": errors.append(f"validation failed: {rel}")
visibility=json.loads((root/"03_output/context_visibility_ledger.json").read_text())
threads=[item["thread_id"] for item in visibility["scouts"]]
if len(threads)!=6 or len(set(threads))!=6: errors.append("scout thread identities not six unique")
if any(item["p1_research_artifacts_visible"] or item["peer_cards_or_memos_visible"] or item["synthesis_or_audit_visible"] or item["completed_external_action_items"] for item in visibility["scouts"]): errors.append("scout visibility ledger violation")
for path in list((root/"03_output/memos").glob("*.md"))+list((root/"03_output/synthesis").glob("*"))+list((root/"03_output/audit").glob("*")):
 if path.is_file() and path.stat().st_mode & stat.S_IWUSR: errors.append(f"sealed artifact writable: {path.relative_to(root)}")
audit=json.loads((root/"02_source/audit_response.json").read_text()); handoff=json.loads((root/"09_handoff/handoff.json").read_text()); p3=json.loads((root/"09_handoff/p3_input_proposal.json").read_text())
if audit["independent_verdict"] not in {"PASS","PASS_WITH_LIMITATIONS"} or audit["gate_recommendation"]!="P2_GATE_PASS_SEALED_AUDITED" or audit["blocking_findings"]: errors.append("final independent audit gate failed")
if handoff["gate_verdict"]!="P2_GATE_PASS_SEALED_AUDITED" or handoff["mathematical_state"]["closed_nodes"]!=[] or handoff["mathematical_state"]["root_release_gate"]!="FAIL": errors.append("handoff state/gate mismatch")
if p3["admissible_for_P3_integration"] or p3["P3_started"] or handoff["P3_started"]: errors.append("P3 boundary violated")
report={"schema_version":"collatz-p2-premanifest-validation/v1","status":"PASS" if not errors else "FAIL","errors":errors,"required_artifact_count":len(required),"scout_count":len(threads),"unique_scout_contexts":len(set(threads)),"memo_count":len(list((root/"03_output/memos").glob("*.md"))),"final_audit_verdict":audit["independent_verdict"],"gate_verdict":handoff["gate_verdict"],"p3_admissible":p3["admissible_for_P3_integration"],"P3_started":False,"root_theorem":handoff["mathematical_state"]["root_theorem"],"root_release_gate":handoff["mathematical_state"]["root_release_gate"]}
output.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
if errors: raise SystemExit(1)
