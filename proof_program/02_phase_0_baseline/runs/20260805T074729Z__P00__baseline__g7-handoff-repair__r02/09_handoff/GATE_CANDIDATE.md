# Phase 0 repair gate candidate

- Run ID: `20260805T074729Z__P00__baseline__g7-handoff-repair__r02`
- Parent repair source: `20260804T153207Z__P00__baseline__target-dag-lock__r01`
- Candidate status: `PENDING_FINAL_IDENTITY`
- Mathematical authority: none; this candidate cannot close any node.
- Decision authority: only the detached gate attestation outside the frozen run.
- Author recommendation to validator: `none`; apply the criteria independently.

## Gate questions

The detached validator must answer all questions from the final immutable new run and the hash-pinned canonical parent evidence:

1. **G1 — target lock:** Are target, positive-integer domain, quantifiers, raw map, iteration, terminal convention, and exact negation present and mutually consistent?
2. **G2 — DAG:** Does the inherited DAG retain `R`, `F1/F1-X`, `E1`, and `E2` as open, `D` as no-candidate, and `L13/16` as local-only imported evidence?
3. **G3 — obstruction/adversarial scope:** Are blocked/refuted routes and the full adversarial suite present without overclaiming obstruction scope?
4. **G4 — role authority:** Are claim vocabulary and Discovery/Integration/Builder/Verifier/Auditor/Readiness roles separated, with candidate generation owned by Mind and genuine integration owned by Interdisciplinary?
5. **G5 — environment:** Does the full parent environment identity replay, are current targeted tool identities/missing tools explicit, and are installation, solver, proof-search, and Lean non-actions disclosed?
6. **G6 — cycle objective:** Is the bounded objective unchanged and evidence-ranked, with `ALT-E`, `ALT-P6`, and `ALT-D` preserved?
7. **G7 — repaired common handoff:** Does `COMMON_INPUT_MANIFEST-v1.json` conform to the authoritative r01 `collatz-common-input/v1` required-field contract, including top-level `run_id` and `shared_inputs`; does every brief/shared reference replay; do source-local/installed skill identities replay under the declared tree algorithm; does `handoff.json` bind the fresh common hash; and do policies/prompts/no-execution state remain sealed?
8. **G8 — final manifest:** Does the fresh manifest cover every substantive repair-run file except itself and its sidecar, with exact path, size, and SHA-256?
9. **G9 — detached identity:** Are exclusions explicit, all run write bits removed, no symlink/cache/build/temp/binary present, and the final identity replayed by the manifest-bound checker in a fresh read-only role whose identity, runtime, command, and input hashes are recorded?
10. **G10 — critical discrepancy:** Does any unresolved discrepancy affect target, map, DAG semantics, role authority, or the repaired common-handoff contract?

## G7 authoritative required fields

```text
schema_version
run_id
common_brief
shared_inputs
visibility_policy
leakage_policy
acceptance_policy
source_cutoff
```

The repaired file intentionally uses only these eight top-level fields. Parent provenance is carried outside the common envelope in the input ledger and phase handoff.

## Decision rule

- `GO_DISCOVERY` only if G1–G10 all pass and no gate-critical discrepancy remains.
- Otherwise `NO_GO`, with every failed check and exact evidence identity recorded.

Either result concerns baseline/handoff completeness only. It does not issue `proved`, `verified`, `certificate-verified`, `machine-checked`, an audit/readiness verdict, or a root implication.

This file remains `PENDING_FINAL_IDENTITY` permanently inside the frozen run. It is never rewritten after manifesting.
