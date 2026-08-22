# G25 — گراف مالکیت و write collision

## مالکیت و جریان نوشتن

```mermaid
flowchart TB
    C["controller<br/>single locked coordinator"] -->|writes| ACTIVE["ACTIVE_W1_CYCLE.json"]
    C -->|writes| LEDGER["FOCUSED_TASK_LEDGER.json"]
    C -->|writes| EVENTS["03_output/events/*.json"]
    C -->|atomic canonical copy| RESULTS["03_output/results/<stage-output>.json"]

    M["collatzmindw1"] -->|writes isolated workspace| DISC["03_discovery/.../02_workers/<stage>-Axx"]
    A["collatzauditw1"] -->|writes isolated workspace| AUD["09_audits/.../02_workers/<stage>-Axx"]
    B["collatzbridgew1"] -->|writes isolated workspace| BR["05_interdisciplinary/.../02_workers/<stage>-Axx"]

    DISC -->|validated source| C
    AUD -->|validated source| C
    BR -->|validated source| C

    R01["r01 non-unique staged filename"] -->|collision before task materialization| FAIL["PRELAUNCH_FAILURE_RECORD"]
    FAIL -->|superseded by versioned namespace| R02["run_id + task_key + source hash"]
```

[D09, D11, D12, D14, D16, D19]

## write setها

| مالک | write set | concurrency safety | خطر |
|---|---|---|---|
| worker هر attempt | workspace اختصاصی `<stage>-Axx` | disjoint by stage/attempt | فایل خروجی worker ممکن است schema نادرست باشد، اما canonical را مستقیم نمی‌نویسد |
| controller | canonical `results/<declared-output>` | runtime تک‌task + hash conflict guard | اگر دو invocation خارج از lock wrapper اجرا شوند، safety کامل `UNKNOWN` |
| controller | `ACTIVE_W1_CYCLE.json` | wrapper با file lock | shared mutable bottleneck |
| controller | `FOCUSED_TASK_LEDGER.json` | single-task sequencing + idempotency key | append/update مشترک؛ parallel scheduler فعلی مجاز نیست |
| event writer | نام رویداد stageمحور | stage serial | replay/duplicate behavior فراتر از evidence pin‌شده `UNKNOWN` |
| raw staging | run+task+hash filename در r02 | identity-distinct | r01 نشان داد task_key تنها کافی نبود |

## برخوردهای محتمل

1. **تاریخی و اثبات‌شده:** در r01، retryهای دارای `task_key` مشترک روی filename غیر یکتا برخورد کردند؛ هیچ science materialize نشد. [D19]
2. **canonical result collision:** attemptهای S03 یک output name مشترک دارند؛ کنترلگر فقط پس از validation کپی می‌کند و اگر bytes canonical متفاوت باشد hard error می‌دهد. [D13, D14]
3. **shared state collision:** active/ledger منابع مشترک‌اند؛ قفل در entry wrapper دیده می‌شود، اما اجرای مستقیم controller بیرون wrapper از این projection تضمین‌شده نیست (`UNKNOWN`). [D16]
4. **collision معنایی:** یک filename سالم می‌تواند contract vocabulary ناسازگار داشته باشد؛ mismatch جاری نمونهٔ collision معنایی میان producer و validator است.

## قاعدهٔ ایمنی برای نسخهٔ بعدی

هر fan-out فقط وقتی مجاز است که workspace، canonical output و event namespace disjoint باشند؛ state مشترک باید تنها در join/controller نوشته شود. هیچ worker نباید `ACTIVE_W1_CYCLE.json`، ledger یا proof-loop state را مستقیم بنویسد.

