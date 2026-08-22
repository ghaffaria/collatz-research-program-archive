# DECISION-0005 — r04 neutral-fixture baseline identity rebind

Date: `2026-08-06`

Status: `ACCEPTED_FOR_VERSIONED_R04_TECHNICAL_REPAIR`

Authority: prospective autonomous governance repair under `DECISION-0003`, `DECISION-0004`, and `AUTONOMY_CONTRACT.json`.

## Predecessor and classification

The frozen r03 local artifact-capacity qualification ended fail-closed with:

```text
classification=NO_GO_TECHNICAL
verdict=P0_P1_WORKER_ARTIFACT_CAPACITY_NO_GO
reason=FIXTURE_negative_manifest_identity_mismatch_MANIFEST_SCHEMA_INVALID
fixture_tests_passed=10
fixture_tests_failed=2
source_syntax_checks_passed=3
p1_launch_started=false
mathematical_state_changed=false
```

The two failed rows were:

```text
negative_manifest_identity_mismatch:
  expected=MANIFEST_IDENTITY_MISMATCH
  actual=MANIFEST_SCHEMA_INVALID
negative_postfreeze_replay_mismatch:
  expected=POSTFREEZE_REPLAY_MISMATCH
  actual=MANIFEST_SCHEMA_INVALID
```

The canonical r03 package, its failure, and its successful package-level post-freeze replay remain immutable. No mathematical predicate was tested.

## Exact technical root cause

The frozen r03 fixture builder first created `positive_complete`, then cloned those bytes into every negative fixture. The clone operation preserved the positive manifest header:

```json
"fixture_id": "positive_complete"
```

Several negative fixtures called the finalizer again after their mutation, which incidentally rebound the header to their destination directory. The two late-binding fixtures intentionally did not finalize after their negative mutation, because finalization would erase the intended manifest or replay inconsistency. They therefore retained the cloned positive header. The unchanged outcome-neutral validator correctly checked the header before entry identity and replay predicates and rejected both at `MANIFEST_SCHEMA_INVALID`.

This is a fixture-construction defect, not a validator defect and not evidence against the artifact-bounded execution contract.

## Narrow r04 repair

Create a fresh r04 qualification package. Do not edit the frozen r03 prompt, source, fixtures, run, manifest, request, or reports.

The fixture builder must establish a valid destination-specific baseline immediately after every clone and before applying any fixture-specific negative mutation. The baseline rebind must:

1. set `manifest.fixture_id` to the destination fixture directory name;
2. recompute manifest entry size/hash records for the unmutated cloned content;
3. recompute `manifest.sha256` so it binds the rebound manifest;
4. recompute the baseline post-freeze replay record so it binds the rebound manifest and sidecar; and
5. verify all twelve manifest headers equal their fixture directory names before executing the validator matrix.

After that baseline is valid, apply exactly one intended negative mutation:

- `negative_manifest_identity_mismatch`: mutate one manifest-covered content file after the baseline manifest, sidecar, and replay have been rebound; the first rejection must be `MANIFEST_IDENTITY_MISMATCH`.
- `negative_postfreeze_replay_mismatch`: leave manifest entries, content, and sidecar valid, then mutate only the replay binding; the first rejection must be `POSTFREEZE_REPLAY_MISMATCH`.

The validator evaluation order, validator acceptance predicates, expected-outcome table, cardinalities, byte ceilings, mandatory files, root-state markers, and all other requirements of `DECISION-0004` must not be weakened or reordered to manufacture a pass. The r04 qualification must reuse the exact r03 outcome-neutral validator bytes and exact expected-outcome bytes, or fail closed.

## r04 qualification and publication boundary

The fresh r04 task must run the real syntax and adversarial matrix. Qualification requires all three source syntax checks and all twelve fixture rows to pass exactly, including the two intended late predicates above. It must then freeze a new canonical r04 package and obtain a fresh read-only package replay.

Only after r04 qualification and package replay both pass may the same controller-only task publish the previously unused READY-v4 prompt and activation record under the paths authorized by `DECISION-0004`. READY-v4 must bind the qualified r04 package, this decision, and all existing frozen authorities. The r04 task itself must not launch P1.

On any r04 failure, preserve the new failed package and return the exact first local predicate to a fresh controller recovery. Ordinary qualification failure is not a hard stop.

## Proof boundary and preserved state

This repair changes no theorem, lemma, DAG node, implication, readiness result, state snapshot, or registry line. At publication time:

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
