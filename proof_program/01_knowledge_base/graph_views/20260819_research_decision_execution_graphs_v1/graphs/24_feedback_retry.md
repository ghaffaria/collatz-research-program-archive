# G24 — گراف feedback و retry

## state machine محدود

```mermaid
stateDiagram-v2
    [*] --> Preflight
    Preflight --> WaitCapacity: snapshot unavailable OR usage >= 75%
    WaitCapacity --> Preflight: later controller tick
    Preflight --> Materialize: invariant PASS AND usage < 75%
    Materialize --> Running: idempotent create + dispatch max 1
    Running --> Running: ready/running/todo/review/scheduled
    Running --> Validate: Kanban done
    Validate --> Canonicalize: result contract PASS
    Canonicalize --> NextStage: atomic copy + ledger + event
    NextStage --> Preflight: next index
    Validate --> RetryPending: validation FAIL AND attempt < 2
    Running --> RetryPending: blocked/archived/triage/missing AND attempt < 2
    RetryPending --> Materialize: versioned A02
    Validate --> OperationalHold: validation FAIL at attempt 2
    Running --> OperationalHold: terminal failure at attempt 2
    NextStage --> Complete: index beyond final stage
```

[D03, D12–D14]

## feedback edgeها

| Source | Target | شرط | cap | side effect |
|---|---|---|---|---|
| Validate | RetryPending | exception و `attempt < max_stage_attempts` | یک traversal اضافه؛ دو attempt کل | active state update |
| terminal task status | RetryPending | status ناموفق و attempt نخست | یک traversal اضافه | active state update |
| WaitCapacity | Preflight | tick بعدی و snapshot تازه | bound زمانی صریح `UNKNOWN` | snapshot read؛ ممکن است طولانی بماند |
| Canonicalize | NextStage | hash conflict ندارد | بدون loop | canonical result + ledger + event |

## مورد جاری S03

1. A01 دو packet تولید کرد اما `statement` مورد انتظار validator نبود.
2. controller به A02 route کرد.
3. A02 نیز `exact_statement` نوشت؛ validator دوباره همان predicate را fail کرد.
4. attempt cap رسید و active state به `FOCUSED_OPERATIONAL_HOLD` رفت. [D08, D13, D18, D20, D21]

این loop bounded است و از retry نامحدود جلوگیری می‌کند. بااین‌حال taxonomy خطا فقط متن exception است؛ classification صریح `SCHEMA_MISMATCH` در state وجود ندارد. بنابراین تحلیل خودکار علت و هزینهٔ retry هنوز ضعیف است.

## خط قرمز

`OperationalHold --does_not_imply--> mathematical_refutation`. تصمیم roadmap و contract هر دو schema failure را از حکم علمی جدا می‌کنند. [D03, D05]

