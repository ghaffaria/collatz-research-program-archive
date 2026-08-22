# DECISION-0026 — Literature-refresh route and safe dispatch hold

Date: `2026-08-13`

Status: `ACCEPTED_LITERATURE_REFRESH_IN_PROGRESS_DISPATCH_HELD`

Authority: the user's explicit literature-refresh mission of `2026-08-13`; this decision narrows rather than expands the autonomous-loop authority.

## 1. Reason for the scientific pause

The loop did not stop because a proof or infrastructure gate had succeeded. New scientific sources overlap directly with the project routes through `r24` and with the current periodic/aperiodic split. Continuing to manufacture sibling routes before a source-by-source crosswalk and independent audit would create a material risk of duplication and of importing unaudited claims.

The plain-language reason is:

> حلقه به علت شکست زیرساخت یا اثبات متوقف نشد. منابع علمی تازه‌ای پیدا شد که با مسیرهای r01 تا r24 و شاخهٔ غیردوره‌ای فعلی هم‌پوشانی مستقیم دارند. ادامهٔ تولید مسیرهای تازه پیش از تطبیق و ممیزی این منابع، خطر دوباره‌کاری و ورود ادعاهای ممیزی‌نشده را ایجاد می‌کرد. بنابراین dispatch در یک مرز امن موقتاً متوقف شد تا دانش پروژه به‌روزرسانی شود.

## 2. Reversible hold

The existing Hermes cron job was paused with the official CLI after reading its help:

```text
job_id=f3675a15ee78
name=collatz-autonomy-tick
schedule=every 2m
paused_at=2026-08-13T12:00:28.775841+03:30
last_completed_execution=9b591bf0abb349c085adee114e7a5b70
last_run=2026-08-13T11:58:52.309703+03:30
```

The job was not deleted or duplicated. The Gateway and Telegram reporter remained enabled. At the hold boundary the live board had no `running` or `ready` task. A controller-local recovery candidate remained undispatched in `LOOP_STATE.json`; it is preserved and may not be dispatched while this decision is active.

## 3. New canonical route

`ARTIFACT_ROUTING.md` previously had no explicit route for literature intake. This decision establishes:

```text
01_knowledge_base/literature_refresh/runs/<run-id>/
```

for quarantined source snapshots, source and claim ledgers, crosswalks, independent audit imports, novelty decisions, validation, runtime-deployment evidence, and the final literature-refresh handoff. This is a knowledge/governance run, not P1 discovery and not mathematical evidence by itself.

The first run is:

```text
20260813T084539Z__KB__literature-refresh__chang-v6-crosswalk__r01
```

## 4. Admission boundary

External source status and claim status are separate. In particular:

- an arXiv preprint is not journal peer review;
- the phrase `formal result` is not proof-assistant formalization;
- finite computation, density-one, logarithmic-density-one, Haar-almost-everywhere, and average drift do not close a universal positive-integer node;
- `Z_2`, a fixed positive integer, and a varying family of finite cylinders are distinct domains;
- every bounded-state, modular, or uniform Lyapunov proposal retains the mandatory `2^N-1` falsifier;
- a valid package proves identity and reproducibility predicates only, not its mathematical claims.

No external claim may enter `program_state.json` as proved, verified, or machine-checked without the relevant independent audit or replay and an exact model-to-integers bridge.

## 5. Fixed proof boundary

Until a later detached resume decision passes every literature, skill, runtime, state, Telegram, and theorem-advantage gate:

```text
R=open
F0=open
F1=open
F1-X=open
proof_candidate=none
root_release_gate=FAIL
p3_admissible=false
integration_started=false
autonomy_cron=paused
new_research_dispatch=forbidden
```

This decision does not prove or refute the Collatz conjecture, does not alter historical runs, and does not authorize a successor task.
