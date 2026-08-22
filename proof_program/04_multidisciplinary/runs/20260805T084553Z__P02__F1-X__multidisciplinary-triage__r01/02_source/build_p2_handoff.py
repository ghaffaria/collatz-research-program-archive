#!/usr/bin/env python3
"""Build the complete P2 synthesis/audit handoff at exact audited scope."""

import hashlib,json,sys
from pathlib import Path
if len(sys.argv)!=2: raise SystemExit("usage: build_p2_handoff.py RUN_ROOT")
root=Path(sys.argv[1]).resolve()
def sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def art(path): path=Path(path); return {"absolute_path":str(path),"size_bytes":path.stat().st_size,"sha256":sha(path)}
identities=json.loads((root/"01_contract/scout_identities.json").read_text())["scouts"]
seals={item["scout_id"]:item for item in json.loads((root/"03_output/memo_seals.json").read_text())["memos"]}
audit=json.loads((root/"02_source/audit_response.json").read_text())
synthesis=json.loads((root/"02_source/synthesis_response.json").read_text())
p3=json.loads((root/"09_handoff/p3_input_proposal.json").read_text())
panel=[]
for identity in identities:
 s=seals[identity["scout_id"]]
 panel.append({"scout_id":identity["scout_id"],"memo_id":identity["memo_id"],"lens_id":identity["lens_id"],"lens_title":identity["lens_title"],"card_sha256":identity["card_sha256"],"memo":art(s["memo_path"]),"process_packet":art(root/f"03_output/scout_packets/{identity['scout_id']}.json"),"sealed_at_utc":s["sealed_at_utc"],"canonical_word_count":s["canonical_word_count"]})
handoff={
 "schema_version":"collatz-p2-synthesis-audit-packet/v1",
 "run_id":"20260805T084553Z__P02__F1-X__multidisciplinary-triage__r01",
 "from_phase":"P2 Multidisciplinary",
 "objective_id":"OBJ-001-F1X-MECHANISM-TRIAGE",
 "parent_run_id":"20260805T074729Z__P00__baseline__g7-handoff-repair__r02",
 "common_brief_sha256":"831bd9a2efe1d545376d46a598297f1b0bc8009ca7b69c5327f443c0bb648762",
 "common_manifest_sha256":"87c0354d2cbe8d6ef4b313da300c0caba3caed1d7a959762d8634f3a1247aec1",
 "panel":panel,
 "context_visibility":art(root/"03_output/context_visibility_ledger.json"),
 "memo_seal":art(root/"03_output/memo_seals.json"),
 "synthesis":{"non_collapsing":art(root/"03_output/synthesis/non_collapsing_synthesis.md"),"dissent_matrix":art(root/"03_output/synthesis/dissent_matrix.md"),"negative_results":art(root/"03_output/synthesis/negative_results.md"),"bridge_deficits":art(root/"03_output/synthesis/bridge_deficits.md"),"blocked_rejected_ideas":art(root/"03_output/synthesis/blocked_rejected_ideas.md"),"original_seal":art(root/"03_output/synthesis/synthesis_seal.json"),"input_binding_successor":art(root/"03_output/synthesis_successor/synthesis_packet_v2.json"),"integration_started":False,"integration_possibility":synthesis["integration_possibility_markdown"]},
 "independent_audit":{"final_response":art(root/"02_source/audit_response.json"),"report":art(root/"03_output/audit/independent_audit_report.md"),"corrected_scope_ledger":art(root/"03_output/audit/corrected_scope_ledger.md"),"seal":art(root/"03_output/audit/audit_seal.json"),"independent_verdict":audit["independent_verdict"],"gate_recommendation":audit["gate_recommendation"],"blocking_findings":audit["blocking_findings"],"nonblocking_findings":audit["nonblocking_findings"],"preserved_failed_attempt":art(root/"02_source/audit_response_attempt01.json")},
 "validation":{"scouts":art(root/"05_tests/scout_validation.json"),"synthesis":art(root/"05_tests/synthesis_validation.json"),"audits":art(root/"05_tests/audit_validation.json"),"falsifier_replay":art(root/"05_tests/falsifier_replay_results.json"),"prompt_replay_final":art(root/"05_tests/role_prompt_replay_attempt02.json")},
 "gate_verdict":"P2_GATE_PASS_SEALED_AUDITED",
 "gate_limitations":audit["nonblocking_findings"],
 "open_obligations":art(root/"09_handoff/open_obligations.md"),
 "p3_input_proposal":art(root/"09_handoff/p3_input_proposal.json"),
 "p3_admissible":p3["admissible_for_P3_integration"],
 "P3_started":False,
 "mathematical_state":{"F1-X":"open","F1":"open","root_theorem":"open","root_release_gate":"FAIL","closed_nodes":[]},
 "strongest_justified_result":"A sealed, non-integrative, independently audited multidisciplinary triage packet with mechanism-scoped obstructions and open candidate obligations; no proof implication.",
 "handoff_status":"NO_P3_ADMISSION_P1_NO_SURVIVOR"
}
(root/"09_handoff/handoff.json").write_text(json.dumps(handoff,indent=2,sort_keys=True)+"\n")
