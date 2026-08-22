# DECISION-0006 — READY-v5 activation and isolation-binding publication repair

Date: `2026-08-06`

Status: `ACCEPTED_FOR_VERSIONED_READY_V5_PUBLICATION_REPAIR`

Authority: prospective autonomous governance repair under `DECISION-0003`, `DECISION-0004`, `DECISION-0005`, and `AUTONOMY_CONTRACT.json`.

## Predecessor and classification

The frozen r04 artifact-capacity qualification passed its exact local contract and external post-freeze replay. The subsequent READY-v4 publication failed closed before activation or P1 launch. The predecessor observation is imported below verbatim from `00_governance/automation/history/P0_CAPACITY_R04_READY_V4_PUBLICATION_FAILURE_t_0a07e54b.json` (SHA-256 `5e9d75ff49b60615526db064dcee7a3f4cc1416d427be7c14a68f52a6ff858c8`):

```json
{
  "additional_findings": [
    {
      "detail": "prompt declares 00_governance/prompts/P1_F1X_VALUATION_CHECKPOINT_TOTALITY_TRIAGE_R02_LAUNCH_PROMPT_READY_V4_FA.md.activation.json, required publication path is 00_governance/prompts/P1_F1X_VALUATION_CHECKPOINT_TOTALITY_TRIAGE_R02_LAUNCH_PROMPT_READY_V4_FA.activation.json",
      "predicate": "READY_V4_PROMPT_ACTIVATION_PATH_MISMATCH"
    }
  ],
  "classification": "NO_GO_TECHNICAL",
  "first_failed_predicate": "READY_V4_ACTIVATION_BINDING_PATH_MISSING",
  "first_failure_detail": "missing regular binding: 02_phase_0_baseline/runs/20260805T155111Z__P00__baseline__p1-worker-isolation-runtime-qualification__r01/04_output/qualification_result.json",
  "hard_stop": false,
  "mathematical_state_changed": false,
  "no_launch_statement": "No new P1, P2, P3, P4, or downstream run was launched by this task.",
  "observed_at_utc": "2026-08-06T16:01:54.366125Z",
  "p1_launch_started": false,
  "publication": {
    "activation_published": false,
    "declared_activation_path": "00_governance/prompts/P1_F1X_VALUATION_CHECKPOINT_TOTALITY_TRIAGE_R02_LAUNCH_PROMPT_READY_V4_FA.md.activation.json",
    "declared_activation_path_absent": true,
    "publication_activated": false,
    "ready_prompt": {
      "mode_octal": "0444",
      "path": "00_governance/prompts/P1_F1X_VALUATION_CHECKPOINT_TOTALITY_TRIAGE_R02_LAUNCH_PROMPT_READY_V4_FA.md",
      "preserved_without_edit": true,
      "sha256": "6141b4063845fde205d8e42da0694558a74b42f7fede295d79f7ee7765a1c062",
      "size_bytes": 15317
    },
    "required_activation_path": "00_governance/prompts/P1_F1X_VALUATION_CHECKPOINT_TOTALITY_TRIAGE_R02_LAUNCH_PROMPT_READY_V4_FA.activation.json",
    "required_activation_path_absent": true
  },
  "qualification": {
    "external_postfreeze_replay_result": "PASS",
    "manifest_sha256": "a6ae6135afda3f6ba0ee5aef141e97214c72d669003845300bb1d19bf19e79bb",
    "run_id": "20260806T155103Z__P00__baseline__p1-worker-artifact-capacity-qualification__r04",
    "verdict_marker": "P0_P1_WORKER_ARTIFACT_CAPACITY_QUALIFIED"
  },
  "repair_boundary": "Do not edit the failed READY-v4 prompt in place. A controller must authorize a fresh versioned publication repair and correct both activation path declaration and isolation binding paths.",
  "schema_version": "collatz-p0-r04-ready-v4-publication-failure/v1",
  "task_id": "t_0a07e54b"
}
```

Classification is `NO_GO_TECHNICAL`. It is not a hard stop. No mathematical predicate was tested by the publication attempt, and no mathematical state changed.

## Exact technical root causes

Two publication predicates were ill-bound:

1. The frozen READY-v4 prompt declared a noncanonical activation path ending in `.md.activation.json`, while `DECISION-0004` requires the activation sibling ending in `.activation.json`.
2. The attempted activation binding used `04_output/qualification_result.json` for the isolation run, while the frozen isolation manifest binds the regular file at `03_output/qualification_result.json` with size `1512` and SHA-256 `2563cdf2119ef40eda113cdd9ec6734b733ee69885a62f3e58cc2482dcae5ec7`.

The frozen READY-v4 prompt remains failed and non-authoritative because no activation record was published. It must not be edited, activated retrospectively, or treated as launch authority.

## Narrow READY-v5 repair

Publish a fresh successor pair only at:

```text
00_governance/prompts/P1_F1X_VALUATION_CHECKPOINT_TOTALITY_TRIAGE_R02_LAUNCH_PROMPT_READY_V5_FA.md
00_governance/prompts/P1_F1X_VALUATION_CHECKPOINT_TOTALITY_TRIAGE_R02_LAUNCH_PROMPT_READY_V5_FA.activation.json
```

The READY-v5 prompt must preserve the READY-v4 mathematical statement, exact F1-X scope, eight falsifiers, representation tournament, visibility restrictions, artifact ceilings, lifecycle accounting, role separation, nonclaims, state markers, r02 semantic revision, and outcome routing without weakening or reinterpretation. Only these publication bindings may change:

- the prompt ID and publication version become READY-v5;
- the activation path is the exact `.activation.json` sibling;
- the isolation qualification binding path is exactly `03_output/qualification_result.json`;
- this decision and the frozen READY-v4 failure record are added as prospective provenance authorities;
- the prompt must hash-pin the exact activation bytes so the task-card prompt hash and the prompt-bound activation hash form a noncircular publication chain.

The activation record must be written last. Its `bindings` array must contain only contained regular files and exact relative path, size, and SHA-256 triples. The activation must bind the governing contract/protocols, Decisions 0002–0006, the frozen r04 qualification package and external replay, the failed READY-v4 prompt and failure observation, the frozen P0 successor inputs, the exact target card and common provenance inputs, the isolation manifest/sidecar/handoff and corrected `03_output` qualification result, and current state/registry snapshots.

## Publication validation and launch boundary

Before requesting P1 discovery, the controller must independently verify:

```text
r04_qualification_verdict=P0_P1_WORKER_ARTIFACT_CAPACITY_QUALIFIED
r04_external_postfreeze_replay=PASS
ready_v4_preserved_without_edit=true
ready_v4_activation_absent=true
r02_semantic_lineage_unused=true
ready_v5_prompt_regular_0444=true
ready_v5_activation_regular_0444=true
ready_v5_activation_hash_matches_prompt=true
all_activation_bindings_exist_regular_contained_and_exact=true
p1_launch_started=false
```

If those predicates pass, the controller may emit one immutable transition request assigning the exact READY-v5 prompt to `collatzmind` with skills `the-mind-of-a-mathematician` and `collatz-autonomous-proof-loop`. This controller transition publishes authority only; it must not create a P1 scaffold or perform discovery itself.

Any new publication defect is an ordinary `NO_GO_TECHNICAL` and must return to a fresh controller repair. Governing hash drift that cannot be resolved under the contract is the only relevant hard-stop class.

## Proof boundary and preserved state

This repair changes no theorem, lemma, obligation node, branch status, verifier result, audit result, readiness result, state snapshot, or registry line. At publication:

```text
p1_launch_started=false
p3_admissible=false
p3_started=false
integration_started=false
F1-X=open
F1=open
R=open
proof_candidate=none
root_release_gate=FAIL
```

READY-v5 authorizes one bounded discovery transition only. It does not prove F1-X, the first-descent branch, or the Collatz conjecture, and it does not authorize root release.
