#!/usr/bin/env python3
"""Ten required forward tests for literature-gated autonomous behavior."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[5]
CONTROLLER_PATH = (
    ROOT / "00_governance/automation/skills/collatz-autonomous-proof-loop/"
    "scripts/controller_tick_v2.py"
)
REPORTER_PATH = ROOT / "00_governance/automation/scripts/collatz_telegram_reporter.py"


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


controller = load_module("collatz_controller_policy", CONTROLLER_PATH)
reporter = load_module("collatz_reporter_policy", REPORTER_PATH)


class LiteratureLoopBehaviorTests(unittest.TestCase):
    def test_01_old_cutoff_pauses(self):
        self.assertEqual(
            controller.literature_hold_reason(source_cutoff_current=False),
            "LITERATURE_CUTOFF_STALE",
        )

    def test_02_duplicate_route_not_dispatched(self):
        self.assertFalse(controller.candidate_policy_admissible(
            overlap_class="duplicate",
            theorem_advantage="Would merely rename an existing route.",
            target_open=True,
            falsifier="Mersenne family",
        ))

    def test_03_unaudited_preprint_not_promoted(self):
        self.assertFalse(controller.external_claim_promotion_allowed(
            audit_status="not-yet-audited",
            formalization_status="not-formalized",
            evidence_scope="universal-positive-integers",
            target_scope="universal-positive-integers",
        ))

    def test_04_formal_result_label_is_not_lean(self):
        self.assertFalse(controller.external_claim_promotion_allowed(
            audit_status="machine-checked-stated-theorem",
            formalization_status="formal-result-label-only",
            evidence_scope="local",
            target_scope="local",
        ))

    def test_05_density_one_does_not_close_universal(self):
        self.assertFalse(controller.external_claim_promotion_allowed(
            audit_status="valid-local-result",
            formalization_status="not-formalized",
            evidence_scope="density-one",
            target_scope="universal-positive-integers",
        ))

    def test_06_safe_drain_does_not_kill_worker(self):
        self.assertEqual(
            controller.safe_drain_action(active_worker=True, dispatch_hold=True),
            "wait-for-terminal-no-interrupt-no-kill",
        )

    def test_07_hold_tick_creates_no_task(self):
        contract = controller.load_json(controller.CONTRACT_PATH)
        state = controller.load_json(controller.STATE_PATH)
        calls = {"create": 0, "write": 0}
        message = controller.tick(
            contract,
            state,
            dry_run=True,
            task_creator=lambda *_a: calls.__setitem__("create", calls["create"] + 1),
            state_writer=lambda *_a: calls.__setitem__("write", calls["write"] + 1),
        )
        self.assertIn("PAUSED", message)
        self.assertEqual(calls, {"create": 0, "write": 0})

    def test_08_incomplete_resume_gate_rejected(self):
        gate = json.loads(controller.LITERATURE_GATE_PATH.read_text())
        self.assertNotEqual(gate.get("status"), "PASS")
        task = {
            "title": "Old unbound recovery candidate",
            "assignee": "collatzproof",
            "prompt_path": "00_governance/ROADMAP.md",
            "prompt_sha256": controller.sha256(ROOT / "00_governance/ROADMAP.md"),
            "skills": ["collatz-autonomous-proof-loop"],
            "idempotency_key": "old:unbound:recovery:candidate",
            "max_runtime_seconds": 600,
            "goal_max_turns": 2,
        }
        with self.assertRaises(controller.ContractError):
            controller.validate_next_task(task, controller.load_json(controller.CONTRACT_PATH))

    def test_09_telegram_is_short_and_simple(self):
        snapshot = {
            "loop": {
                "controller_status": "paused",
                "pause_reason": "LITERATURE_REFRESH_REQUIRED",
            },
            "program": {"root_release_gate": "FAIL"},
        }
        output = reporter.message(snapshot)
        self.assertLessEqual(len(output.splitlines()), 5)
        for field in ("مرحله:", "نتیجه:", "گام بعد:", "نیاز به اقدام شما:"):
            self.assertIn(field, output)
        self.assertNotIn("SHA-256", output)

    def test_10_fresh_nonduplicate_theorem_advantage_accepted(self):
        self.assertTrue(controller.candidate_policy_admissible(
            overlap_class="new-candidate",
            theorem_advantage=(
                "Closes one named lifting node while preserving fixed-start quantifiers."
            ),
            target_open=True,
            falsifier="2^N-1 and incompatible lifts",
        ))


if __name__ == "__main__":
    unittest.main(verbosity=2)
