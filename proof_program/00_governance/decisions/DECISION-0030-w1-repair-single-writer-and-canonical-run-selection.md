# DECISION-0030 — W1 repair single-writer and canonical run selection

## Incident

At repair dispatch, the scheduled controller and the authorized operator command entered the pre-lock materializer concurrently. Two fresh `round-02__r02` task sets were created thirteen seconds apart.

This is an operational concurrency defect, not a scientific result. Neither run reused the failed round's outputs.

## Canonical selection

- Canonical active run: `20260814T114621Z__W01__hermes-ideation-workshop__round-02__r02`.
- Quarantined duplicate materialization: `20260814T114634Z__W01__hermes-ideation-workshop__round-02__r02`.
- Reason: three tasks in the first run were already running. Its remaining three tasks were ready. All six tasks in the second run were still ready and were archived before execution.
- Duplicate materialized task IDs remain charged to the global budget. They are ineligible for coverage, admission, novelty, or saturation.
- Telegram message `204` is the canonical repair-start report. Message `205` is superseded by this decision. Correction message `206` records the resolution.

## Single-writer repair

- `prepare_next_w1_round.py` now holds a nonblocking `fcntl` lock for the complete materialization transaction.
- `[LOCAL_USER_HOME]/.hermes/scripts/collatz_w1_controller.sh` now holds a `shlock` single-instance lock for a complete controller invocation.
- Current hashes:
  - controller: `4331c28b6b256b76a0a2a3939ed497e0cae4d42b678eb1c89f58d31131a79832`
  - preparer: `e2ebc57cb6119569b3ed5f46dd395abf419949950168bf2ee4e8acca12b9c2ea`
  - controller wrapper: `4ca2eff3fa22b06f9f97191217f14fdb21420d58bde2c7c5860ca077b6d1f103`
  - Telegram reporter: `eedebb5f7ca5daa32b5550cd8c0deb128b5ad6c3c290121f36bf17e6ae100126`

## Provenance correction

The canonical run's initial `PREFLIGHT_REPORT.json` contains an inert `predecessor.saturation_record` path copied from the normal-successor path, although the failed predecessor has no saturation record. The authoritative repair predecessor is instead `00_input/PREDECESSOR_BINDING.json`; no code consumes the inert path. The correction and current source supersession are recorded without editing the original preflight in:

`03_output/REPAIR_RACE_RESOLUTION.json` with sha256 `b9f1222a5d5078e04886d8a6a8c77a8587bb6f3375ec9e34424928579b4e626d`.

Future repair preflights emit the failed-round binding and explicitly mark saturation inapplicable.

## Live state at resolution

- canonical tasks: three running, three ready;
- assignment union: exactly 364 unique triads with partition sizes `61,61,61,61,60,60`;
- every worker input manifest replays and contains the successful predecessor audit in JSON and Markdown;
- no failed-round `coverage_records` or `coverage_memo` appears in any new worker manifest;
- controller and deterministic Telegram reporter schedules are active at one-minute intervals;
- `proof_loop_admitted=false`, `proof_candidate=none`, `root_claim_changed=false`.
