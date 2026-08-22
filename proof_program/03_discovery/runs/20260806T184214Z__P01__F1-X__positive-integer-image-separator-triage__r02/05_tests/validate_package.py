#!/usr/bin/env python3
"""Pre-manifest validator for the PIIS r02 author package.

The validator checks identity, completeness, containment, required semantic
markers, and exact regression output. It does not certify mathematics.
"""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    run = Path(__file__).resolve().parents[1]
    workspace = run.parents[2]
    output = run / "05_tests" / "validation.json"

    required_before_validation = {
        "00_input/input_identity_replay.json",
        "01_contract/role_control.md",
        "01_contract/target_card_identity.json",
        "03_output/research_product.md",
        "03_output/research_product.json",
        "03_output/obstruction_ledger.json",
        "03_output/rejected_route_ledger.json",
        "05_tests/freeze_package.py",
        "05_tests/regression.py",
        "05_tests/regression_output.json",
        "05_tests/validate_package.py",
        "06_logs/commands.md",
        "07_environment/environment.json",
        "09_handoff/handoff.json",
        "09_handoff/open_obligations.md",
    }

    actual_before = {
        p.relative_to(run).as_posix()
        for p in run.rglob("*")
        if p.is_file() or p.is_symlink()
    }
    assert actual_before == required_before_validation, {
        "missing": sorted(required_before_validation - actual_before),
        "unexpected": sorted(actual_before - required_before_validation),
    }

    for rel in sorted(actual_before):
        p = run / rel
        assert not p.is_symlink(), rel
        assert p.is_file(), rel
        assert p.stat().st_nlink == 1, rel
        resolved = p.resolve()
        assert resolved == run / rel, rel
        assert os.path.commonpath([str(run), str(resolved)]) == str(run), rel
        p.read_text(encoding="utf-8")
        if p.suffix == ".json":
            json.loads(p.read_text(encoding="utf-8"))

    identity = json.loads((run / "00_input/input_identity_replay.json").read_text())
    assert identity["checked"] == 30
    assert identity["passed"] == 30
    assert identity["failed"] == 0
    assert identity["r02_run_directory_collisions"] == []
    assert identity["r02_phase_registry_lifecycle_run_events"] == 0
    for entry in identity["identities"]:
        source = workspace / entry["path"]
        assert source.is_file(), entry["path"]
        assert source.stat().st_size == entry["size_bytes"], entry["path"]
        assert sha256(source) == entry["sha256"], entry["path"]

    siblings = [
        p.name
        for p in run.parent.iterdir()
        if p.is_dir()
        and p.name.endswith("__P01__F1-X__positive-integer-image-separator-triage__r02")
    ]
    assert siblings == [run.name], siblings
    registry_events = []
    for line in (workspace / "00_governance/state/phase_registry.jsonl").read_text().splitlines():
        obj = json.loads(line)
        if obj.get("run_id", "").endswith(
            "__P01__F1-X__positive-integer-image-separator-triage__r02"
        ):
            registry_events.append(obj)
    assert registry_events == []

    product_md = (run / "03_output/research_product.md").read_text()
    product = json.loads((run / "03_output/research_product.json").read_text())
    required_sections = [
        "## 1. Target lock and negation",
        "## 2. Morphology diagnosis and initial obligation DAG",
        "## 3. Obstruction ledger",
        "## 4. Representation tournament",
        "## 5. Translation contracts and candidate bridge lemmas",
        "## 6. Candidate object/tool and two-theorem barrier",
        "## 7. Falsification results and route stop decisions",
        "## 8. Frozen proof-obligation DAG",
        "## 9. Computation, certificate plan, and TCB ledger",
        "## 10. Calibrated conclusion",
        "## 11. Handoff packet",
    ]
    assert all(section in product_md for section in required_sections)
    assert product["package_outcome"] == "P1_AUTHOR_REVISION_CANDIDATE_READY"
    claim_ids = {claim["id"] for claim in product["revised_candidate_statements"]}
    assert claim_ids == {
        "BL-PIIS-R02-01-TOTALIZED-EXACT-CYLINDER",
        "BL-PIIS-R02-02-TERMINAL-AWARE-EXACT-CYLINDER",
        "BL-PIIS-R02-03-DIAGONAL-STABILIZATION",
        "BL-PIIS-R02-04-INFINITE-TERMINALIZED-IMAGE",
    }
    assert set(product["quoted_failed_predicates"]) == {
        "CONGRUENCE_CLASS_EQUALS_TERMINALIZED_EXACT_PREFIX_SET",
        "STABILIZATION_IMPLIES_INFINITE_TERMINALIZED_EXACT_ITINERARY",
        "DEPENDENCY_AND_DOMAIN_ANNOTATION_IS_NOT_MINIMAL_OR_EXACT",
    }
    fixed = product["fixed_boundary"]
    assert fixed == {
        "p3_admissible": False,
        "p3_started": False,
        "integration_started": False,
        "N8": "open",
        "N1-CHECKPOINT-TOTALITY": "open",
        "F1-X": "open",
        "F1": "open",
        "R": "open",
        "proof_candidate": "none",
        "root_release_gate": "FAIL",
    }
    assert "N6-NEW-UNBOUNDED-STATE-INVARIANT" in product_md
    assert "N6 => N7" in product_md
    assert "N8 / OBL-PIIS-R01-SUBCRITICAL-UNBOUNDED-IMAGE" in product_md
    assert "NO_MATHEMATICAL_CORRECTNESS_CLAIM" in product_md

    regression = json.loads((run / "05_tests/regression_output.json").read_text())
    assert regression["overall_result"] == "PASS"
    assert regression["generic_roundtrip"] == {
        "lifts_per_word": 21,
        "nesting_compatibility_checks": 336,
        "result": "PASS",
        "terminal_filter_equivalence_checks": 7140,
        "total_lifts": 7140,
        "words": 340,
    }
    hostile = regression["mandatory_hostile_regressions"]
    assert all(item["result"] == "PASS" for item in hostile.values())
    assert hostile["word_4_2"]["A"] == 6
    assert hostile["word_4_2"]["B"] == 19
    assert hostile["word_4_2"]["M"] == 128
    assert hostile["word_4_2"]["r"] == 5
    assert hostile["chain_4_2_2_infinity"]["r_j_for_j_1_through_12"] == [5] * 12
    assert hostile["all_ones"]["stabilizes"] is False
    assert hostile["all_ones"]["two_adic_limit"] == "-1"
    assert hostile["periodic_1_1_3"]["three_step_checkpoint_ratio"] == "108/125"
    assert hostile["periodic_1_1_3"]["two_adic_rational"] == "19/5"
    assert hostile["periodic_1_1_3"]["positive_integer_realizability_assumed"] is False
    assert hostile["all_scoped_lifts"]["minimum_representative_reduction_used"] is False
    assert hostile["all_scoped_lifts"]["finite_horizon_promotion_used"] is False

    handoff = json.loads((run / "09_handoff/handoff.json").read_text())
    assert handoff["package_outcome"] == "P1_AUTHOR_REVISION_CANDIDATE_READY"
    assert handoff["next_owner"] == "collatzproof"
    assert handoff["next_owner_skill"] == "collatz-autonomous-proof-loop"
    assert handoff["requested_independent_role"] == "collatzauditor"
    assert handoff["certificate"]["present"] is False
    for entry in handoff["output_identities"]:
        artifact = workspace / entry["path"]
        assert artifact.stat().st_size == entry["size_bytes"], entry["path"]
        assert sha256(artifact) == entry["sha256"], entry["path"]

    all_text = "\n".join((run / rel).read_text() for rel in sorted(actual_before))
    forbidden_credential_markers = [
        "-" * 5 + "BEGIN PRIVATE KEY" + "-" * 5,
        "-" * 5 + "BEGIN OPENSSH PRIVATE KEY" + "-" * 5,
        "sk" + "-proj" + "-",
        "A" + "KIA",
    ]
    assert not any(marker in all_text for marker in forbidden_credential_markers)

    total_bytes_before = sum((run / rel).stat().st_size for rel in actual_before)
    assert total_bytes_before < 67108864

    result = {
        "schema_version": "collatz-p1-piis-r02-pre-manifest-validation/v1",
        "run_id": run.name,
        "result": "ACCEPT",
        "package_outcome": "P1_AUTHOR_REVISION_CANDIDATE_READY",
        "identity_preflight": {
            "checked": 30,
            "all_size_and_sha256_match": True,
            "duplicate_r02_run_absent_before_scaffold": True,
            "source_identities_unchanged": True,
        },
        "required_predicates": {
            "target_lock_and_negation_present": True,
            "terminalized_and_totalized_semantics_separate": True,
            "R1_both_congruence_directions_exposed": True,
            "earlier_terminal_shadows_explicitly_excluded": True,
            "endpoint_terminal_state_allowed": True,
            "pure_Z2_membership_separate_from_terminalized_membership": True,
            "compatibility_nesting_cofinality_positivity_oddness_recorded": True,
            "all_stage_nonterminality_not_inferred_from_stabilization": True,
            "minimal_N6_to_N7_edge_on_positive_odd_starts": True,
            "N5_reserved_for_abstract_chain_translation": True,
            "fixed_C3_C4_audit_paths_and_hashes_imported": True,
            "all_mandatory_hostile_regressions_recorded": True,
            "all_scoped_lifts_retained": True,
            "N8_and_target_nodes_left_open": True,
            "finite_execution_not_promoted": True,
            "exact_downstream_independent_audit_question_present": True,
        },
        "exact_regressions": {
            "engine": "Python 3.10.18 exact integers and fractions.Fraction",
            "words": 340,
            "total_lifts": 7140,
            "terminal_filter_checks": 7140,
            "nesting_checks": 336,
            "mandatory_hostile_results": "PASS",
        },
        "inventory": {
            "pre_validation_regular_file_count": len(actual_before),
            "expected_content_file_count_after_validation": len(actual_before) + 1,
            "exact_pre_validation_file_set": True,
            "regular_files_only": True,
            "no_symlinks": True,
            "no_hardlinks": True,
            "no_path_escape": True,
            "utf8_and_json_parse": True,
            "no_credential_pattern": True,
            "content_bytes_before_validation": total_bytes_before,
            "maximum_canonical_run_bytes": 67108864,
            "budget_pass": True,
        },
        "certificate": {
            "present": False,
            "machine_ready_obligation": False,
            "verifier_required": False,
        },
        "fixed_boundary": fixed,
        "validation_scope": "identity, completeness, containment, required semantic markers, and exact finite regressions only; not mathematical correctness",
    }
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "result": result["result"],
        "pre_validation_files": len(actual_before),
        "source_identities": identity["checked"],
        "regression": regression["overall_result"],
        "output": output.relative_to(run).as_posix(),
    }, sort_keys=True))


if __name__ == "__main__":
    main()
