# DECISION-0033 — W1 validator, peer-drain, and one-time attempt-4 recovery

## Authority and scope

- Prior explicit user authority remains the unfinished operational objective:
  `مشکلی که شناسایی کردی رو برطرف کن. به شکلی که در آینده از این جنس خطا رخ نده. و مجدد حلقه رو استارت کن.`
- The user reported the new stop and its Telegram events on 2026-08-14.
- Scope is limited to repairing the separate W1 ideation lane and starting one
  fresh round-02 attempt.  It does not authorize the main proof loop, proof
  admission, a root-claim change, or promotion of any failed-run output.

## Incident

Run `20260814T124618Z__W01__hermes-ideation-workshop__round-02__r03`
stopped at attempt 3 after scout B4 exhausted `24/24` turns.  The scout prompt
required running a supplied validator, but no validator existed in the worker
workspace.  B4 spent turns searching for a validator, attempting unavailable
Python environments, and constructing a checker.  It wrote 60 records but
ended `blocked`; those outputs remain ineligible for seal, coverage, novelty,
admission, or saturation.

The controller also emitted fail-closed while B3 and B5 were still running.
That violated the intended peer-drain rule: all already-dispatched siblings
must become terminal before a failed attempt is classified or repaired.

## Corrective controls

1. A dependency-free deterministic validator is now a hash-pinned worker input.
   Every fresh coverage prompt names one exact command and prohibits searching
   for or inventing a validator.
2. The validator mirrors the controller's schema, assignment, candidate,
   deletion, mandatory-test, binding, and memo gates.  Its PASS remains
   author-side only; the controller independently replays validation.
3. Scout-batch state now has four explicit outcomes: running, complete,
   draining-after-failure, and terminal-failure.  A blocked scout plus any
   ready/running sibling enters drain, not immediate repair.
4. Regression coverage increased from 6 to 10 tests and includes the peer-drain
   cases.  The validator also has a fail-closed self-test before materialization.
5. Failed attempt-3 artifacts remain immutable and are not scientific inputs to
   the successor.

## Bounded recovery exception

- Permit exactly one fresh `round-02__r04` attempt.
- Maximum round attempt becomes 4 for this lineage; no attempt 5 is authorized.
- Current cumulative materialized scientific sessions: 41.
- Planned successor allowance: at most 10 sessions.
- Existing global caps remain 55 scientific sessions and 1320 theoretical
  provider turns; the successor preflight must independently replay both.
- OAuth capacity, Telegram backlog, main-loop isolation, profile containment,
  source hashes, taxonomy identity, all-terminal predecessor state, and the
  validator/regression tests must PASS immediately before materialization.

## Pinned repaired sources

- `w1_controller.py`: `41d6639b700081a6da22acbd157ec83138f4ac8657bb48742af0569fbf78ba12`
- `validate_w1_coverage_output.py`: `ce4c31121a85ede7fdf4e70c2889123d8bd8457f7ebb63e59c399ead767aa4d6`
- `test_w1_artifact_path_resolution.py`: `bb568711550c91cb05a6b385864f37cec74e15e6a5330ccf70abbcb5161870f9`

The preparer itself is bound by the successor runtime-source manifest after
materialization, avoiding a circular decision-to-preparer hash dependency.

## Fixed proof-state boundary

`proof_loop_admitted=false`, `root_claim_changed=false`, and
`proof_candidate=none` remain mandatory.  Attempt-4 failure or any cap/gate
failure ends as `BUDGET_STOP_NOT_SATURATED`; no further automatic retry occurs.
