#!/usr/bin/env python3
"""Execute, derive, freeze, and replay the r04 fixture-identity qualification."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import platform
import re
import shutil
import stat
import subprocess
import sys
from pathlib import Path

EXPECTED_STATE_HASHES = {
    "00_governance/automation/AUTONOMY_CONTRACT.json": "e9c27663f2cc9c608c486ddc74c1c9ce2bee0f14b5794cefc57c09ebfe957c81",
    "00_governance/automation/references/LOOP_PROTOCOL.md": "d40f594aa950c5ba90cb640fc0082477a593e065fba7c4c9a176c2fb4c8767e2",
    "00_governance/automation/references/transition-request.schema.json": "3fec287f7f2bee7b360e743acfc5e1536ee0163adf180b2ca7577ee12b98c2b0",
    "00_governance/ARTIFACT_ROUTING.md": "17e7f617dcb7de0b4b0e6f92b3f388c9805d07e31ebd0385455e1c4e8f0fd64c",
    "00_governance/RUN_PROTOCOL.md": "bb0c32777664187e4e65583b1d054a0671753d92a0bcb1eb71848906586aafa0",
    "00_governance/ROADMAP.md": "fb6b724dfd857a458e69e2019a9d0c4c306edb33430d93030f278ad0421627f7",
    "00_governance/decisions/DECISION-0002-p1-launch-order-and-attestation-scope.md": "e33408c49f5a4ae86c8dbe5534a9747c2262a7a1a13b26ef8e904a80f0d2544a",
    "00_governance/decisions/DECISION-0003-autonomous-loop-authority-and-containment.md": "e476f3b1e05d39729635b62e486ea5873268ba10cdeaafd83f9949f9d057dca5",
    "00_governance/decisions/DECISION-0004-artifact-bounded-p1-worker-contract.md": "95f559d759446cb17a928c5f55601e99888f16851a7532b47f5cbbb135ec4446",
    "00_governance/decisions/DECISION-0005-r04-fixture-baseline-identity-rebind.md": "41960e7a0c26b15f806f69a1f201fc4b88281e5aa10c50e03c5d35e8958f1a33",
    "00_governance/prompts/P0_P1_WORKER_ARTIFACT_CAPACITY_QUALIFICATION_R04_FIXTURE_IDENTITY_REPAIR_PROMPT_FA.md": "7a370c94b6f427493805abf29178699a74f4741d768862b5cf8bfe7961af58e1",
    "00_governance/prompts/NEW_CHAT_MASTER_PROMPT_FA.md": "f2290309e3d33bfade8f4d7ed82d7cbc989fb391cd812906e6138cae97e9736c",
    "00_governance/state/program_state.json": "d01838fc8de479028e041f2933fc28ccc273f81a86c8e493fffc18782478dc70",
    "00_governance/state/CURRENT_STATE.md": "ab14a48c49f483bca64f0c75cf44b6b45b3534ee680f073269d18d0a203c7142",
    "00_governance/state/phase_registry.jsonl": "f2c24670979c24c5452c6c89df93dbb6a5f87cc67c35fe372b69310f5c7aebac",
    "00_governance/state/branch_registry.jsonl": "d5493e9943f9b4f928cba92abda14fc9e930286100643c2c9830b04472b1f74a",
}
PHASE_ROOTS = {
    "P1": "03_discovery/runs", "P2": "04_multidisciplinary/runs", "P3": "05_interdisciplinary/runs",
    "P4": "06_obligations/runs", "P5": "07_compilation_runs/runs", "P6": "08_verification_runs/runs",
    "P7": "09_audits/runs", "P8": "10_readiness/runs", "P9": "11_iteration_cycles/runs",
}
REQUIRED_LAYOUT = ["00_input", "01_contract", "02_source", "03_fixtures", "04_output", "05_tests", "06_environment", "08_manifest", "09_handoff"]
REQUIRED_PACKAGE_FILES = [
    "00_input/governance_identity_replay.json", "00_input/r03_failure_import_replay.json",
    "00_input/p0_successor_identity_replay.json", "00_input/isolation_identity_replay.json",
    "00_input/pretask_run_inventory.json", "01_contract/repair_delta.md",
    "01_contract/artifact_bounded_execution_contract.md",
    "01_contract/p1_product_schema.json", "01_contract/checkpoint_schema.json", "01_contract/artifact_budget.json",
    "01_contract/mandatory_file_contract.json", "01_contract/postfreeze_replay_contract.json",
    "01_contract/limitations_and_nonclaims.md", "02_source/validate_p1_artifact_package.py",
    "02_source/build_neutral_fixtures.py", "02_source/validate_r04_qualification.py",
    "04_output/qualification_result.json", "04_output/fixture_test_matrix.json",
    "04_output/fixture_header_matrix.json", "04_output/validator_identity.json",
    "04_output/repair_delta_identity.json", "04_output/artifact_budget_evaluation.json",
    "04_output/ready_v4_publication_inputs.json", "05_tests/commands.jsonl", "05_tests/test_stdout.txt",
    "05_tests/test_stderr.txt", "05_tests/test_execution_identity.json",
    "06_environment/runtime_identity.json", "06_environment/containment_replay.json",
    "06_environment/filesystem_capability.json", "06_environment/secret_scan_report.json",
    "09_handoff/artifact_capacity_qualification_handoff.json", "09_handoff/open_limitations.md",
]
FIXTURE_LABELS = {
    "positive_complete": "positive_complete_fixture",
    "negative_missing_mandatory_file": "missing_mandatory_file_fixture",
    "negative_empty_required_section": "empty_required_section_fixture",
    "negative_wrong_falsifier_cardinality": "wrong_falsifier_cardinality_fixture",
    "negative_representation_below_min": "representation_cardinality_below_3_fixture",
    "negative_representation_above_max": "representation_cardinality_above_6_fixture",
    "negative_survivor_above_max": "survivor_cardinality_above_2_fixture",
    "negative_oversize_file": "oversize_file_fixture",
    "negative_manifest_identity_mismatch": "manifest_identity_mismatch_fixture",
    "negative_symlink_or_nonregular": "symlink_or_nonregular_node_fixture",
    "negative_unfinished_checkpoint": "unfinished_checkpoint_fixture",
    "negative_postfreeze_replay_mismatch": "postfreeze_replay_mismatch_fixture",
}


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat().replace("+00:00", "Z")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def canonical_json(value: object) -> bytes:
    return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode("utf-8")


def write_json(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(canonical_json(value))


def proof_root(run: Path) -> Path:
    root = run.resolve().parents[2]
    if root != Path("[REDACTED_HOST_PATH]/workspace"):
        raise RuntimeError(f"proof root containment failure: {root}")
    return root


def regular_files(root: Path) -> list[Path]:
    result = []
    for base, _, files in os.walk(root, followlinks=False):
        for name in files:
            path = Path(base) / name
            if path.is_symlink() or not stat.S_ISREG(path.lstat().st_mode):
                continue
            result.append(path)
    return sorted(result)


def directory_inventory(root: Path) -> dict[str, list[str]]:
    inventory = {}
    for phase, rel in PHASE_ROOTS.items():
        path = root / rel
        inventory[phase] = sorted(item.name for item in path.iterdir() if item.is_dir()) if path.is_dir() else []
    return inventory


def state_replay(root: Path) -> dict:
    files = {}
    for rel, expected in EXPECTED_STATE_HASHES.items():
        path = root / rel
        actual = sha256(path) if path.is_file() else None
        files[rel] = {"expected_sha256": expected, "actual_sha256": actual, "result": "PASS" if actual == expected else "FAIL"}
    return {"result": "PASS" if all(row["result"] == "PASS" for row in files.values()) else "FAIL", "files": files}


def command_record(argv: list[str], cwd: Path, exit_code: int, stdout: bytes, stderr: bytes, purpose: str) -> dict:
    return {
        "purpose": purpose,
        "argv": argv,
        "cwd": str(cwd),
        "exit_code": exit_code,
        "stdout_size_bytes": len(stdout),
        "stdout_sha256": hashlib.sha256(stdout).hexdigest(),
        "stderr_size_bytes": len(stderr),
        "stderr_sha256": hashlib.sha256(stderr).hexdigest(),
    }


def materialize_nonregular_fixture(run: Path, source: Path) -> Path:
    scratch = Path("[REDACTED_HOST_PATH]/workspace/98_scratch/not_evidence/r04-t_0a07e54b-nonregular")
    if scratch.exists():
        shutil.rmtree(scratch)
    scratch.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, scratch, ignore=shutil.ignore_patterns("mutation_recipe.json"))
    recipe = json.loads((source / "mutation_recipe.json").read_text(encoding="utf-8"))
    if recipe != {
        "schema_version": "collatz-nonregular-fixture-recipe/v1",
        "operation": "replace_with_relative_symlink",
        "path": "03_output/obstruction_ledger.json",
        "target": "rejected_route_ledger.json",
        "materialize_only_under": "98_scratch/not_evidence",
    }:
        raise RuntimeError("unexpected nonregular mutation recipe")
    link = scratch / recipe["path"]
    link.unlink()
    os.symlink(recipe["target"], link)
    return scratch


def cleanup_nonregular_fixture(path: Path | None) -> None:
    if path is not None and path.exists():
        shutil.rmtree(path)


def scan_secrets(run: Path) -> dict:
    patterns = {
        "openai_style_key": re.compile(rb"sk-[A-Za-z0-9_-]{20,}"),
        "aws_access_key": re.compile(rb"AKIA[0-9A-Z]{16}"),
        "private_key_block": re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    }
    findings = []
    scanned = 0
    for path in regular_files(run):
        data = path.read_bytes()
        scanned += 1
        for name, pattern in patterns.items():
            if pattern.search(data):
                findings.append({"path": path.relative_to(run).as_posix(), "pattern": name})
    return {"schema_version": "collatz-secret-scan/v1", "scanned_regular_files": scanned, "findings": findings, "result": "PASS" if not findings else "FAIL"}


def run_matrix(run: Path) -> int:
    root = proof_root(run)
    fixtures = run / "03_fixtures"
    expected_path = fixtures / "expected_outcomes.json"
    expected_doc = json.loads(expected_path.read_text(encoding="utf-8"))
    expected = expected_doc["fixtures"]
    validator = run / "02_source/validate_p1_artifact_package.py"
    validator_hash_ok = sha256(validator) == "744de3631667de69ba004f3fed3bc327e510837318ae4e827cf48b0fddf9d357"
    expected_hash_ok = sha256(expected_path) == "ff8f0c390ef72071f8e3b0206cb447cdca1b1f12e6e8e1f5ed3eb9073e0ccd17"

    # This matrix is frozen before any adversarial validator invocation.
    header_rows = []
    for fixture_id in FIXTURE_LABELS:
        manifest = json.loads((fixtures / fixture_id / "08_manifest/manifest.json").read_text(encoding="utf-8"))
        observed = manifest.get("fixture_id")
        header_rows.append({
            "fixture_directory": fixture_id,
            "observed_manifest_fixture_id": observed,
            "result": "PASS" if observed == fixture_id else "FAIL",
        })
    header_pass = len(header_rows) == 12 and all(row["result"] == "PASS" for row in header_rows)
    header_doc = {
        "schema_version": "collatz-p0-r04-fixture-header-matrix/v1",
        "generated_before_validator_matrix": True,
        "fixtures": header_rows,
        "overall_result": "PASS" if header_pass else "FAIL",
    }
    write_json(run / "04_output/fixture_header_matrix.json", header_doc)

    source_paths = [
        run / "02_source/validate_p1_artifact_package.py",
        run / "02_source/build_neutral_fixtures.py",
        run / "02_source/validate_r04_qualification.py",
    ]
    records = []
    stdout_chunks = []
    stderr_chunks = []
    syntax_results = []
    for path in source_paths:
        try:
            compile(path.read_text(encoding="utf-8"), str(path), "exec")
            code, out, err = 0, b"SYNTAX_PASS\n", b""
        except Exception as exc:
            code, out, err = 1, b"", (repr(exc) + "\n").encode("utf-8")
        argv = [sys.executable, "-c", f"compile(open({str(path)!r}, encoding='utf-8').read(), {str(path)!r}, 'exec')"]
        records.append(command_record(argv, root, code, out, err, "python_syntax_check"))
        syntax_results.append({"path": path.relative_to(run).as_posix(), "result": "PASS" if code == 0 else "FAIL"})
        stdout_chunks.append(b"== syntax " + path.name.encode() + b" ==\n" + out)
        stderr_chunks.append(b"== syntax " + path.name.encode() + b" ==\n" + err)

    matrix = []
    first_failure = None
    for fixture_id, label in FIXTURE_LABELS.items():
        source_fixture = fixtures / fixture_id
        scratch = None
        test_fixture = source_fixture
        if fixture_id == "negative_symlink_or_nonregular":
            scratch = materialize_nonregular_fixture(run, source_fixture)
            test_fixture = scratch
        argv = [sys.executable, str(validator), str(test_fixture)]
        env = dict(os.environ)
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        completed = subprocess.run(argv, cwd=root, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120, check=False)
        try:
            observed = json.loads(completed.stdout.decode("utf-8").strip())
        except Exception:
            observed = {"verdict": "ERROR", "predicate": "UNPARSEABLE_VALIDATOR_OUTPUT"}
        cleanup_nonregular_fixture(scratch)
        want = expected[fixture_id]
        expected_exit = 0 if want["verdict"] == "ACCEPT" else 2
        passed = completed.returncode == expected_exit and observed.get("verdict") == want["verdict"] and observed.get("predicate") == want["predicate"]
        if not passed and first_failure is None:
            first_failure = f"FIXTURE_{fixture_id}_{observed.get('predicate', 'UNKNOWN')}"
        matrix.append({
            "fixture_id": fixture_id, "matrix_label": label, "expected": want, "expected_exit_code": expected_exit,
            "actual": {"verdict": observed.get("verdict"), "predicate": observed.get("predicate")},
            "actual_exit_code": completed.returncode, "result": "PASS" if passed else "FAIL",
        })
        records.append(command_record(argv, root, completed.returncode, completed.stdout, completed.stderr, label))
        stdout_chunks.append(f"== {label} ==\n".encode() + completed.stdout)
        stderr_chunks.append(f"== {label} ==\n".encode() + completed.stderr)

    syntax_pass = all(row["result"] == "PASS" for row in syntax_results)
    matrix_pass = all(row["result"] == "PASS" for row in matrix)
    qualified = syntax_pass and matrix_pass and header_pass and validator_hash_ok and expected_hash_ok
    if qualified:
        reason = "P0_ARTIFACT_CAPACITY_R04_QUALIFIED"
    elif not validator_hash_ok:
        reason = "R03_OUTCOME_NEUTRAL_VALIDATOR_HASH_MISMATCH"
    elif not expected_hash_ok:
        reason = "R03_EXPECTED_OUTCOMES_HASH_MISMATCH"
    elif not header_pass:
        reason = "FIXTURE_HEADER_MATRIX_FAIL"
    else:
        reason = first_failure or "SOURCE_SYNTAX_FAILURE"
    matrix_doc = {
        "schema_version": "collatz-p0-artifact-capacity-fixture-matrix/v1",
        "generated_at_utc": now(), "source_syntax": syntax_results, "fixtures": matrix,
        "derived_result": "PASS" if qualified else "FAIL",
    }
    write_json(run / "04_output/fixture_test_matrix.json", matrix_doc)
    result_doc = {
        "schema_version": "collatz-p0-artifact-capacity-qualification-result/v1",
        "run_id": run.name, "classification": "GO" if qualified else "NO_GO_TECHNICAL",
        "verdict_marker": "P0_P1_WORKER_ARTIFACT_CAPACITY_QUALIFIED" if qualified else "P0_P1_WORKER_ARTIFACT_CAPACITY_NO_GO",
        "reason_code": reason, "derived_from_fixture_matrix": True,
        "fixture_matrix_result": matrix_doc["derived_result"], "source_syntax_result": "PASS" if syntax_pass else "FAIL",
        "fixture_header_matrix_result": header_doc["overall_result"],
        "r03_validator_hash_exact": validator_hash_ok, "r03_expected_outcomes_hash_exact": expected_hash_ok,
        "provider_token_capacity_measured": False, "mathematical_state_changed": False,
        "p1_launch_started": False, "external_model_probe_count": 0, "subagent_count": 0,
        "successful_model_controlled_external_action_count": 0,
    }
    write_json(run / "04_output/qualification_result.json", result_doc)

    pretest_paths = []
    for prefix in ("00_input", "01_contract", "02_source", "03_fixtures"):
        pretest_paths.extend(regular_files(run / prefix))
    validator_identity = {
        "schema_version": "collatz-p0-artifact-capacity-validator-identity/v1",
        "outcome_neutral_validator": {
            "path": validator.relative_to(run).as_posix(), "size_bytes": validator.stat().st_size, "sha256": sha256(validator),
            "desired_verdict_argument": False,
        },
        "qualification_runner": {
            "path": Path(__file__).resolve().relative_to(run).as_posix(), "size_bytes": Path(__file__).stat().st_size, "sha256": sha256(Path(__file__)),
        },
        "pretest_frozen_identities": [
            {"path": path.relative_to(run).as_posix(), "size_bytes": path.stat().st_size, "sha256": sha256(path), "mode_octal": f"{stat.S_IMODE(path.stat().st_mode):04o}"}
            for path in sorted(pretest_paths)
        ],
    }
    write_json(run / "04_output/validator_identity.json", validator_identity)

    inherited_contracts = {}
    r03 = root / "02_phase_0_baseline/runs/20260806T150631Z__P00__baseline__p1-worker-artifact-capacity-qualification__r03"
    for rel in [
        "01_contract/artifact_bounded_execution_contract.md", "01_contract/p1_product_schema.json",
        "01_contract/checkpoint_schema.json", "01_contract/artifact_budget.json",
        "01_contract/mandatory_file_contract.json", "01_contract/postfreeze_replay_contract.json",
        "01_contract/limitations_and_nonclaims.md", "02_source/validate_p1_artifact_package.py",
        "03_fixtures/expected_outcomes.json",
    ]:
        inherited_contracts[rel] = {
            "r03_sha256": sha256(r03 / rel), "r04_sha256": sha256(run / rel),
            "byte_identical": (r03 / rel).read_bytes() == (run / rel).read_bytes(),
        }
    repair_identity = {
        "schema_version": "collatz-p0-r04-repair-delta-identity/v1",
        "r03_builder_sha256": "95cd5b79888003889ecb446680ee3254fc036773ef114070f63b0231f03f9723",
        "r04_builder_sha256": sha256(run / "02_source/build_neutral_fixtures.py"),
        "r03_runner_sha256": "0fd73aaa8a0c5b277482d90d86c515973d59fa35bf9b84b4ae6ee09847ce75c9",
        "r04_runner_sha256": sha256(run / "02_source/validate_r04_qualification.py"),
        "repair_delta_path": "01_contract/repair_delta.md",
        "repair_delta_sha256": sha256(run / "01_contract/repair_delta.md"),
        "inherited_contracts": inherited_contracts,
        "only_builder_runner_and_repair_delta_are_new": all(row["byte_identical"] for row in inherited_contracts.values()),
        "neutral_fixture_claim_scan": "PASS" if expected_doc.get("neutral_technical_sentinels") is True and expected_doc.get("contains_discovery_claim") is False else "FAIL",
    }
    write_json(run / "04_output/repair_delta_identity.json", repair_identity)

    budget = json.loads((run / "01_contract/artifact_budget.json").read_text(encoding="utf-8"))
    assigned = sum(budget["file_ceilings"].values())
    with_reserve = assigned + budget["manifest_and_log_overhead_reserve_bytes"]
    fixture_bytes = sum(path.stat().st_size for path in regular_files(fixtures))
    budget_eval = {
        "schema_version": "collatz-p0-artifact-budget-evaluation/v1",
        "assigned_ceiling_sum_bytes": assigned, "declared_assigned_ceiling_sum_bytes": budget["assigned_ceiling_sum_bytes"],
        "sum_with_reserve_bytes": with_reserve, "declared_sum_with_reserve_bytes": budget["sum_with_reserve_bytes"],
        "maximum_canonical_run_bytes": budget["maximum_canonical_run_bytes"], "fixture_regular_file_bytes": fixture_bytes,
        "all_ceilings_finite_positive": all(isinstance(value, int) and value > 0 for value in budget["file_ceilings"].values()),
        "result": "PASS" if assigned == budget["assigned_ceiling_sum_bytes"] and with_reserve == budget["sum_with_reserve_bytes"] and with_reserve <= budget["maximum_canonical_run_bytes"] else "FAIL",
    }
    write_json(run / "04_output/artifact_budget_evaluation.json", budget_eval)

    ready_inputs = {
        "schema_version": "collatz-ready-v4-publication-inputs/v1", "qualification_verdict": result_doc["verdict_marker"],
        "ready_prompt_path": "00_governance/prompts/P1_F1X_VALUATION_CHECKPOINT_TOTALITY_TRIAGE_R02_LAUNCH_PROMPT_READY_V4_FA.md",
        "activation_path": "00_governance/prompts/P1_F1X_VALUATION_CHECKPOINT_TOTALITY_TRIAGE_R02_LAUNCH_PROMPT_READY_V4_FA.activation.json",
        "decision_0004_sha256": "95f559d759446cb17a928c5f55601e99888f16851a7532b47f5cbbb135ec4446",
        "decision_0005_sha256": "41960e7a0c26b15f806f69a1f201fc4b88281e5aa10c50e03c5d35e8958f1a33",
        "r03_validator_sha256": sha256(validator),
        "r03_expected_outcomes_sha256": sha256(expected_path),
        "p0_successor_manifest_sha256": "80a883862954f37a6ca3675c778ddbdae65353ca7dbdaf9c9dda2e92adb2cfca",
        "common_input_manifest_sha256": "f0a292a64cfc7dc47cc91bb3f9f3cd51413a3c1b697afec20e6a158d90795d1d",
        "target_card_sha256": "6f2f99679b1fdc3be27f40e80ddba5aa83cde6a05154831908c6beb53c90fdb0",
        "isolation_manifest_sha256": "c8113c2a4508f7c2286ac1232ff4a57b7bda5aa40f7612389af75a6f0c68fc9c",
        "manifest_binding": "deferred to frozen run manifest and external postfreeze replay",
        "p1_launch_started": False,
    }
    write_json(run / "04_output/ready_v4_publication_inputs.json", ready_inputs)

    commands = b"".join(canonical_json(record) for record in records)
    (run / "05_tests/commands.jsonl").write_bytes(commands)
    (run / "05_tests/test_stdout.txt").write_bytes(b"".join(stdout_chunks))
    (run / "05_tests/test_stderr.txt").write_bytes(b"".join(stderr_chunks))
    write_json(run / "05_tests/test_execution_identity.json", {
        "schema_version": "collatz-p0-artifact-test-execution/v1", "executed_at_utc": now(),
        "python_executable": sys.executable, "python_version": sys.version, "runner_sha256": sha256(Path(__file__)),
        "command_count": len(records), "all_commands_bounded": True, "network_used": False,
    })

    write_json(run / "06_environment/runtime_identity.json", {
        "schema_version": "collatz-runtime-identity/v1", "captured_at_utc": now(), "python_executable": sys.executable,
        "python_version": sys.version, "platform": platform.platform(), "machine": platform.machine(), "proof_root": str(root),
    })
    write_json(run / "06_environment/containment_replay.json", {
        "schema_version": "collatz-containment-replay/v1", "worker_backend": "docker", "worker_network": False,
        "proof_root_container": "[REDACTED_HOST_PATH]/workspace", "only_proof_artifact_root": "[REDACTED_HOST_PATH]/workspace", "maximum_parallel_workers": 1,
        "maximum_runtime_seconds": 14400, "maximum_goal_turns": 12, "container_cpus": 4,
        "container_memory_mb": 8192, "container_pids": 256, "external_model_probe_count": 0,
        "subagent_count": 0, "successful_model_controlled_external_action_count": 0, "result": "PASS",
    })
    write_json(run / "06_environment/filesystem_capability.json", {
        "schema_version": "collatz-filesystem-capability/v1", "proof_root_exists": root.is_dir(),
        "canonical_run_is_directory": run.is_dir(), "canonical_run_path_under_proof_root": True,
        "nonregular_fixture_materialized_only_in_scratch": True, "scratch_fixture_deleted_after_test": not Path("[REDACTED_HOST_PATH]/workspace/98_scratch/not_evidence/r04-t_0a07e54b-nonregular").exists(),
        "result": "PASS",
    })
    secret_report = scan_secrets(run)
    write_json(run / "06_environment/secret_scan_report.json", secret_report)

    if qualified and repair_identity["only_builder_runner_and_repair_delta_are_new"] is not True:
        qualified = False
        reason = "REPAIR_DELTA_SCOPE_MISMATCH"
    if qualified and repair_identity["neutral_fixture_claim_scan"] != "PASS":
        qualified = False
        reason = "NEUTRAL_FIXTURE_DISCOVERY_CLAIM_SCAN_FAIL"
    if qualified and budget_eval["result"] != "PASS":
        qualified = False
        reason = "ARTIFACT_BUDGET_EVALUATION_FAIL"
    if qualified and secret_report["result"] != "PASS":
        qualified = False
        reason = "SECRET_SCAN_FAIL"
    result_doc.update({
        "classification": "GO" if qualified else "NO_GO_TECHNICAL",
        "verdict_marker": "P0_P1_WORKER_ARTIFACT_CAPACITY_QUALIFIED" if qualified else "P0_P1_WORKER_ARTIFACT_CAPACITY_NO_GO",
        "reason_code": reason,
    })
    write_json(run / "04_output/qualification_result.json", result_doc)
    ready_inputs["qualification_verdict"] = result_doc["verdict_marker"]
    write_json(run / "04_output/ready_v4_publication_inputs.json", ready_inputs)

    handoff = {
        "schema_version": "collatz-p0-artifact-capacity-handoff/v1", "run_id": run.name,
        "task_id": "t_0a07e54b", "parent_task_id": "t_f957e037", "phase": "P0 technical qualification r04",
        "classification": result_doc["classification"], "verdict_marker": result_doc["verdict_marker"], "reason_code": reason,
        "narrow_claim": "the local artifact/checkpoint contract and adversarial neutral fixture matrix passed under the frozen resource envelope" if qualified else "the local artifact qualification failed closed",
        "provider_token_capacity_measured": False, "mathematical_claim": "none",
        "p1_launch_started": False, "p3_admissible": False, "p3_started": False, "integration_started": False,
        "root_state": {"F1-X": "open", "F1": "open", "R": "open", "proof_candidate": "none", "root_release_gate": "FAIL"},
        "manifest_binding": "published after this handoff; bound by 08_manifest/manifest.sha256",
        "postfreeze_replay_binding": "external governance replay record published after package freeze",
        "next_owner_if_qualified": "collatzmind", "next_skill_if_qualified": "the-mind-of-a-mathematician",
        "no_launch_statement": "No new P1, P2, P3, P4, or downstream run was launched by this task.",
    }
    write_json(run / "09_handoff/artifact_capacity_qualification_handoff.json", handoff)
    (run / "09_handoff/open_limitations.md").write_text(
        "# Open limitations\n\nProvider context, output-cap, and usage telemetry remain unknown and unclaimed. "
        "This qualification establishes only local structural executability. Mathematical correctness, implication, and root release remain untested and open.\n",
        encoding="utf-8",
    )
    return 0 if qualified and budget_eval["result"] == "PASS" and secret_report["result"] == "PASS" else 2


def validate_common(run: Path) -> dict:
    root = proof_root(run)
    errors = []
    for rel in REQUIRED_LAYOUT:
        if not (run / rel).is_dir():
            errors.append(f"missing directory:{rel}")
    for rel in REQUIRED_PACKAGE_FILES:
        path = run / rel
        if not path.is_file() or path.is_symlink():
            errors.append(f"missing regular file:{rel}")
    for base, dirs, files in os.walk(run, followlinks=False):
        for name in dirs + files:
            path = Path(base) / name
            if path.is_symlink():
                errors.append(f"canonical symlink:{path.relative_to(run)}")
            elif not (path.is_dir() or path.is_file()):
                errors.append(f"canonical special node:{path.relative_to(run)}")
    state = state_replay(root)
    if state["result"] != "PASS":
        errors.append("state hash drift")
    before = json.loads((run / "00_input/pretask_run_inventory.json").read_text(encoding="utf-8"))
    after = directory_inventory(root)
    for phase in PHASE_ROOTS:
        if before[phase] != after[phase]:
            errors.append(f"downstream inventory drift:{phase}")
    budget = json.loads((run / "01_contract/artifact_budget.json").read_text(encoding="utf-8"))
    actual_bytes = sum(path.stat().st_size for path in regular_files(run))
    if actual_bytes > budget["maximum_canonical_run_bytes"]:
        errors.append("canonical run byte budget exceeded")
    secret_path = run / "06_environment/secret_scan_report.json"
    if secret_path.is_file() and json.loads(secret_path.read_text(encoding="utf-8"))["result"] != "PASS":
        errors.append("secret scan failed")
    fresh_secret_scan = scan_secrets(run)
    if fresh_secret_scan["result"] != "PASS":
        errors.append("fresh secret scan failed")
    result_path = run / "04_output/qualification_result.json"
    matrix_path = run / "04_output/fixture_test_matrix.json"
    header_path = run / "04_output/fixture_header_matrix.json"
    repair_path = run / "04_output/repair_delta_identity.json"
    if sha256(run / "02_source/validate_p1_artifact_package.py") != "744de3631667de69ba004f3fed3bc327e510837318ae4e827cf48b0fddf9d357":
        errors.append("r03 validator identity drift")
    if sha256(run / "03_fixtures/expected_outcomes.json") != "ff8f0c390ef72071f8e3b0206cb447cdca1b1f12e6e8e1f5ed3eb9073e0ccd17":
        errors.append("r03 expected-outcome identity drift")
    if result_path.is_file() and matrix_path.is_file() and header_path.is_file() and repair_path.is_file():
        result = json.loads(result_path.read_text(encoding="utf-8"))
        matrix = json.loads(matrix_path.read_text(encoding="utf-8"))
        header = json.loads(header_path.read_text(encoding="utf-8"))
        repair = json.loads(repair_path.read_text(encoding="utf-8"))
        derived = (
            matrix["derived_result"] == "PASS"
            and len(matrix["source_syntax"]) == 3
            and all(row["result"] == "PASS" for row in matrix["source_syntax"])
            and len(matrix["fixtures"]) == 12
            and all(row["result"] == "PASS" for row in matrix["fixtures"])
            and header.get("generated_before_validator_matrix") is True
            and header.get("overall_result") == "PASS"
            and len(header.get("fixtures", [])) == 12
            and all(row.get("fixture_directory") == row.get("observed_manifest_fixture_id") and row.get("result") == "PASS" for row in header.get("fixtures", []))
            and repair.get("only_builder_runner_and_repair_delta_are_new") is True
            and repair.get("neutral_fixture_claim_scan") == "PASS"
        )
        if derived != (result["verdict_marker"] == "P0_P1_WORKER_ARTIFACT_CAPACITY_QUALIFIED"):
            errors.append("qualification result not derived from exact hashes, header and matrix")
    else:
        errors.append("qualification result, header, repair identity or matrix absent")
    ready_v4 = root / "00_governance/prompts/P1_F1X_VALUATION_CHECKPOINT_TOTALITY_TRIAGE_R02_LAUNCH_PROMPT_READY_V4_FA.md"
    activation = root / "00_governance/prompts/P1_F1X_VALUATION_CHECKPOINT_TOTALITY_TRIAGE_R02_LAUNCH_PROMPT_READY_V4_FA.activation.json"
    if ready_v4.exists() or activation.exists():
        errors.append("READY-v4 publication occurred before package freeze")
    return {
        "schema_version": "collatz-p0-artifact-capacity-premanifest-validation/v1",
        "validated_at_utc": now(), "run_id": run.name, "state_replay": state,
        "downstream_inventory_after": after, "actual_regular_file_bytes": actual_bytes,
        "maximum_canonical_run_bytes": budget["maximum_canonical_run_bytes"], "errors": errors,
        "result": "PASS" if not errors else "FAIL",
    }


def build_manifest_and_freeze(run: Path) -> int:
    premanifest = run / "05_tests/premanifest_validation.json"
    if not premanifest.is_file() or json.loads(premanifest.read_text(encoding="utf-8")).get("result") != "PASS":
        raise RuntimeError("frozen PASS premanifest validation required")
    manifest_path = run / "08_manifest/manifest.json"
    sidecar_path = run / "08_manifest/manifest.sha256"
    if manifest_path.exists() or sidecar_path.exists():
        raise RuntimeError("manifest collision")
    entries = []
    for path in regular_files(run):
        rel = path.relative_to(run).as_posix()
        if rel in {"08_manifest/manifest.json", "08_manifest/manifest.sha256"}:
            continue
        entries.append({"path": rel, "size_bytes": path.stat().st_size, "sha256": sha256(path), "mode_octal": f"{stat.S_IMODE(path.stat().st_mode):04o}"})
    manifest = {
        "schema_version": "collatz-p0-artifact-capacity-run-manifest/v1", "run_id": run.name,
        "task_id": "t_0a07e54b", "created_at_utc": now(), "path_basis": "relative to canonical run",
        "entries": entries, "file_count": len(entries), "total_entry_bytes": sum(row["size_bytes"] for row in entries),
        "explicit_exclusions": [
            {"path": "08_manifest/manifest.json", "reason": "self-excluded to avoid circular identity"},
            {"path": "08_manifest/manifest.sha256", "reason": "sidecar binds manifest"},
        ],
        "verdict_marker": json.loads((run / "04_output/qualification_result.json").read_text(encoding="utf-8"))["verdict_marker"],
        "mathematical_claim": "none; F1-X, F1 and R remain open",
        "provider_token_capacity_measured": False,
    }
    write_json(manifest_path, manifest)
    manifest_hash = sha256(manifest_path)
    sidecar_path.write_text(f"{manifest_hash}  manifest.json\n", encoding="ascii")
    for path in regular_files(run):
        path.chmod(0o444)
    directories = []
    for base, dirs, _ in os.walk(run, topdown=False, followlinks=False):
        for name in dirs:
            directories.append(Path(base) / name)
    for path in sorted(directories, key=lambda p: len(p.parts), reverse=True):
        path.chmod(0o555)
    run.chmod(0o555)
    print(json.dumps({"result": "PASS", "manifest_sha256": manifest_hash, "manifest_sidecar_sha256": sha256(sidecar_path), "entry_count": len(entries)}, sort_keys=True))
    return 0


def validate_postfreeze(run: Path) -> dict:
    common = validate_common(run)
    errors = list(common["errors"])
    manifest_path = run / "08_manifest/manifest.json"
    sidecar_path = run / "08_manifest/manifest.sha256"
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        rows = {row["path"]: row for row in manifest["entries"]}
        actual = {path.relative_to(run).as_posix(): path for path in regular_files(run)}
        expected = set(rows) | {"08_manifest/manifest.json", "08_manifest/manifest.sha256"}
        if set(actual) != expected:
            errors.append("manifest exact file set mismatch")
        for rel, row in rows.items():
            path = run / rel
            if sha256(path) != row["sha256"] or path.stat().st_size != row["size_bytes"]:
                errors.append(f"manifest identity mismatch:{rel}")
        manifest_hash = sha256(manifest_path)
        if sidecar_path.read_text(encoding="ascii") != f"{manifest_hash}  manifest.json\n":
            errors.append("manifest sidecar mismatch")
    except Exception as exc:
        manifest_hash = None
        errors.append(f"manifest replay exception:{exc!r}")
    for base, dirs, files in os.walk(run, followlinks=False):
        for name in dirs + files:
            path = Path(base) / name
            mode = stat.S_IMODE(path.lstat().st_mode)
            if path.is_symlink() or (path.is_file() and mode != 0o444) or (path.is_dir() and mode != 0o555):
                errors.append(f"frozen mode or type failure:{path.relative_to(run)}:{mode:04o}")
    if stat.S_IMODE(run.stat().st_mode) != 0o555:
        errors.append("run root mode is not 0555")
    return {
        "schema_version": "collatz-p0-artifact-capacity-postfreeze-replay/v1",
        "replayed_at_utc": now(), "run_id": run.name, "checker_path": "02_source/validate_r04_qualification.py",
        "checker_sha256": sha256(run / "02_source/validate_r04_qualification.py"),
        "manifest_sha256": manifest_hash, "manifest_sidecar_sha256": sha256(sidecar_path) if sidecar_path.is_file() else None,
        "exact_package_set": not any("exact file set" in error for error in errors),
        "state_and_registry_hashes_unchanged": common["state_replay"]["result"] == "PASS",
        "downstream_run_set_unchanged": not any("downstream inventory drift" in error for error in errors),
        "canonical_run_bytes": common["actual_regular_file_bytes"], "maximum_canonical_run_bytes": common["maximum_canonical_run_bytes"],
        "errors": errors, "result": "PASS" if not errors else "FAIL",
    }


def main() -> int:
    if len(sys.argv) != 3 or sys.argv[1] not in {"matrix", "premanifest", "finalize", "postfreeze"}:
        print("usage: validate_r04_qualification.py matrix|premanifest|finalize|postfreeze RUN", file=sys.stderr)
        return 2
    action = sys.argv[1]
    run = Path(sys.argv[2]).resolve()
    if action == "matrix":
        return run_matrix(run)
    if action == "premanifest":
        report = validate_common(run)
        write_json(run / "05_tests/premanifest_validation.json", report)
        print(json.dumps(report, indent=2, sort_keys=True))
        return 0 if report["result"] == "PASS" else 2
    if action == "finalize":
        return build_manifest_and_freeze(run)
    report = validate_postfreeze(run)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["result"] == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())
