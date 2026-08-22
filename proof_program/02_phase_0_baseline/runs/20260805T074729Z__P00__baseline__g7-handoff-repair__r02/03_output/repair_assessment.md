# Phase 0 G7 repair assessment

## Frozen source result

The parent detached gate attestation is canonical at:

`[LOCAL_PROJECT_ROOT]/proof_program/02_phase_0_baseline/baseline_handoff/20260804T153207Z__P00__baseline__target-dag-lock__r01.gate-attestation.json`

It is `18871` bytes with SHA-256 `5533f95b9d40de180bbeecfabbb51a146ac46e4f7e822113e2def53b6df68d4f`. Its decision is `NO_GO`; G1–G6 and G8–G10 pass, while G7 alone fails.

## Exact mismatch

The authoritative schema at r01 `01_contract/handoff_schemas.md` requires these common-envelope keys:

`schema_version`, `run_id`, `common_brief`, `shared_inputs`, `visibility_policy`, `leakage_policy`, `acceptance_policy`, `source_cutoff`.

The r01 `COMMON_INPUT_MANIFEST-v1.json` declared `schema_version=collatz-common-input/v1` but omitted exactly `run_id` and `shared_inputs`. It used `source_run_id` plus two arrays, `baseline_packet` and `authoritative_external_inputs`, as substitutes. Those 24 array records individually had the path/size/hash/scope fields needed for `shared_inputs`, but the required envelope keys were absent. Structural content was therefore present but schema conformance failed.

## Structural repair

The new common manifest uses only the eight required top-level fields. It sets `run_id` to the fresh repair run and places one normalized, unique list of hash-pinned common files in `shared_inputs`. Parent provenance moves to `handoff.json`, `input_inventory.jsonl`, and this assessment; it does not replace required fields.

The new common brief is a run-scoped v1 repair instance whose mathematical content and locked P1/P2 prompts are carried forward without semantic change. The new handoff binds the new brief and common-manifest bytes. P1 and P2 remain unexecuted.

## No mathematical change

All theorem/map/DAG evidence is read from the canonical parent files by absolute path and replayed identity. Root `R` remains open; `F1/F1-X`, `E1`, and `E2` remain open; `D` remains no-candidate; `L13/16` remains imported local-only evidence. The recommended cycle objective and alternatives are unchanged.

## Current skill provenance

Six skill trees retain the r01 identities. The Mind tree changed after r01 because the user separately authorized two versioned discovery-only references and routing updates. Current source-local and installed copies remain byte-identical: 8 files, 118445 bytes each, SKILL.md SHA-256 `b51b91ad06f2548ade06b3ab24b608d845ed54444ede331e353bc0a127a0e269`, canonical tree-ledger SHA-256 `228589002b4efe62d75dfafa1a13c5d3a0cbbe2bd740b7815b3f7a457c55fa13`. This is a provenance drift, not a theorem/DAG/status change. The fresh ledger pins all current files and keeps the catalogs discovery-only.

## Author-side disposition

`claimed/unaudited`: the repair appears structurally ready for detached validation. Only the external attestation has gate authority.
