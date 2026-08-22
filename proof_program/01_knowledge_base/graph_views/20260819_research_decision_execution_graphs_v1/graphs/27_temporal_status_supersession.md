# G27 — گراف زمانی status و supersession

## timeline

```mermaid
timeline
    title W2 status and supersession
    2026-08-17 07:28Z : r01 prepared
                       : staging filename collision
                       : 0 scientific tasks materialized
    2026-08-17 07:46Z : r02 supersedes r01 operationally
                       : frozen provenance and capacity preflight
    2026-08-17 08:05Z : S01A canonical
    2026-08-17 08:21Z : S01B canonical
    2026-08-17 08:35Z : S01C canonical
    2026-08-17 08:49Z : S01D canonical
    2026-08-17 09:07Z : S02 canonical
    2026-08-17 09:09Z : S03 attempt 1 materialized
    2026-08-17 09:31Z : S03 attempt 2 materialized
                       : validator still misses statement
    current snapshot   : FOCUSED_OPERATIONAL_HOLD
                       : no live task
                       : proof state unchanged
```

[D07, D08, D17–D21]

## supersession chain

```mermaid
flowchart LR
    W1["W1 terminal scope witness"] --> R01["W2 r01"]
    R01 -->|prelaunch failure; no science| FR["failure record retained"]
    R01 -->|superseded_by| R02["W2 r02"]
    FR -->|references| R02
    R02 -->|five canonical stages| S02["accepted frontier: S02"]
    S02 -->|two noncanonical S03 attempts| HOLD["operational hold"]
    HOLD -. does_not_imply .-> SCI["mathematical route rejection"]
```

## قواعد زمانی

- `supersedes` به‌معنای حذف r01 نیست؛ failure record آن provenance repair را حفظ می‌کند.
- status زنده در `WORKSHOP_LIVE_STATUS.json` snapshot است، نه حقیقت ابدی؛ `checked_at_utc` باید همراه آن خوانده شود.
- هفت task در Kanban `done` هستند، ولی فقط پنج stage در ledger result canonical دارند. بنابراین current scientific frontier برابر S02 است، نه S03.
- زمان رفع hold، token باقیمانده و انتخاب route بعدی همگی `UNKNOWN` هستند.

## feedback زمانی پرریسک

اگر updater صرفاً `done` را success تلقی کند ولی canonical ledger را نبیند، dashboard می‌تواند جلوتر از frontier معتبر نمایش دهد. joinها باید بر وجود result canonical + hash تکیه کنند، نه بر task status تنها.

