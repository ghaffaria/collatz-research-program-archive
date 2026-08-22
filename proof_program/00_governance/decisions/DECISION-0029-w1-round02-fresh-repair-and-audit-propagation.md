# DECISION-0029 — W1 round-02 fresh repair and audit propagation

## Authority and scope

- User authority, 2026-08-14: `مشکلات موجود رو در صورت نیاز حل کن و مجدد حلقه کارگاه ایده یابی رو در هرمس استارت بزن`.
- Authorized action: repair necessary W1 workshop defects and restart the Hermes ideation/reporting loop.
- This decision does not authorize the main proof loop, a proof candidate, a root-claim change, or promotion of workshop output.

## Frozen failure

- Failed run: `20260813T162106Z__W01__hermes-ideation-workshop__round-02__r01`.
- Failed ACTIVE sha256 before repair: `f28daa3246e637a74275aa10f75db91d6d11903d49de23ef47b71fb0b99ad0f8`.
- One scout task ended `blocked` after exhausting its turn budget; the other five scout tasks later ended `done`.
- The failed run and all of its raw outputs remain immutable and quarantined. They are not scientific inputs to the repair run and do not count as assessed coverage.

## Defects closed

1. A scout failure previously put the controller into a permanent terminal no-op. A bounded same-round repair route now waits for every peer to terminate, requires a fresh run[REDACTED_HOST_PATH]/workspace/session set, preserves the failed attempt, and stops after three attempts or the global budget/capacity gate.
2. The failed round did not receive the successful predecessor audit. Every fresh coverage workspace now receives the hash-pinned predecessor audit as a shared correction ledger.
3. The Mersenne fixture is corrected: for shortcut `T`, `T^j(2^N-1)=3^j 2^(N-j)-1` for `0<=j<=N`; growth holds for `j<N`; `v2(3T^j(n)+1)=1` only for `j<N-1`. The excluded endpoint and the limited fixed-horizon theorem scope are explicit.
4. The round-01 count of every negative audit row as a “new obstruction” is replaced for future records by a count restricted to independently valid `OBSX-*` obstruction rows.
5. Telegram restart reports identify the deterministic artifact reporter, distinguish it from the conversational bot, and state the repair, three-way finite-taxonomy scope, and proof-state disclaimer.

## Bound sources

- `w1_controller.py`: `4331c28b6b256b76a0a2a3939ed497e0cae4d42b678eb1c89f58d31131a79832`
- `prepare_next_w1_round.py`: `36c47ef0d849d7e302ffd913e1f093decb5cfa17178f2930c538b315e04b78e1`
- `[LOCAL_USER_HOME]/.hermes/scripts/collatz_w1_telegram_reporter.py`: `a9d2044484a9d0b394f82bbcd4c83ef5669cbb860c119eb94ee3d45a7258bd97`
- Successful predecessor audit JSON: `0d3d88ef569dd281e2006f45854f8cd4da0560de4021062c5ab0ad2fc337b97d`
- Successful predecessor audit Markdown: `eccbfc5f81861de6bd0057ed13ab5ac51fd0836cc40a9e8d56a9011a0b7ff1c3`

## Dispatch gate replay

- Main proof-state hashes and paused controller invariant: required unchanged.
- Workshop board before repair: all six failed-round scout tasks terminal; no ready/running tasks.
- OAuth usage snapshot: authoritative `usage_api`, Pro plan, 13% session window used at `2026-08-14T11:45:27Z`, below the 40% continuation ceiling.
- Scientific sessions already materialized: 23; fresh round plans at most 10; global cap remains 55 sessions / 1320 theoretical provider turns.
- Fresh round remains bounded to the frozen 14-family, 364-triad taxonomy. It is not an exhaustion claim.
- Fixed invariants: `proof_loop_admitted=false`, `proof_candidate=none`, `root_claim_changed=false`.

## Required outcome

Create a fresh `round-02__r02` run, materialize six new sealed scout tasks in fresh workspaces, switch ACTIVE only after the task set and provenance artifacts exist, emit a deterministic repair-start event, dispatch at most three workers concurrently, and resume the one-minute controller and Telegram reporter loop.
