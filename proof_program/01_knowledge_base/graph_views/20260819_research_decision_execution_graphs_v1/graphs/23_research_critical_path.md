# G23 — گراف مسیر بحرانی پژوهش

## حکم

در runtime فعلی، به‌سبب `max_parallel_tasks=1` و advance شاخصی، مسیر بحرانی ساختاری همان زنجیرهٔ کامل stageهاست. **critical path زمان‌وزن‌دار `UNKNOWN` است** چون token، model latency، queue time و controller overhead جداگانه ثبت نشده‌اند. [D03, D04, D12, D14]

```mermaid
flowchart LR
    P0["preflight<br/>quiescence + capacity + provenance"] --> A["S01A<br/>observed bracket ≈18m29s"]
    A --> B["S01B<br/>≈14m01s"]
    B --> C["S01C<br/>≈12m01s"]
    C --> D["S01D<br/>≈12m01s"]
    D --> E["S02 audit<br/>≈16m01s"]
    E --> F["S03 A01<br/>duration UNKNOWN"]
    F --> G["S03 A02<br/>duration UNKNOWN"]
    G --> H["HOLD<br/>current bottleneck"]
    H -. after authorized repair .-> I["S04 → S05 → S06 → S07"]
```

bracketهای بالا اختلاف `created_at` تا `completed_at` ledger هستند، نه latency خالص مدل. پنج نتیجهٔ پذیرفته‌شده از شروع run تا ثبت S02 حدود ۸۰ دقیقه و ۴۵ ثانیه دیوار را پوشش می‌دهند؛ این عدد شامل فاصله‌های controller/queue است. [D17]

## frontierها و bottleneckها

| رتبه | bottleneck | نوع | دلیل |
|---|---|---|---|
| 1 | mismatch `exact_statement`/`statement` | operational hard stop | دو attempt مصرف و stage index روی S03 مانده است |
| 2 | `max_parallel_tasks=1` | policy serialization | fan-out منطقی S01 به batch هم‌زمان تبدیل نمی‌شود |
| 3 | `stage_inputs = all prior results` | hidden data coupling | مسیرهای بعدی به artifactهای غیرضروری وابسته می‌شوند |
| 4 | independent audit joins | لازم و واقعاً ترتیبی | S02 بدون چهار salvage و S07 بدون chain کامل معتبر نیست |
| 5 | capacity snapshot | external gate | snapshot نامعتبر یا usage≥75% اجرای تازه را متوقف می‌کند |

## موازی‌سازی فرضی، نه مجاز در وضعیت فعلی

اگر در نسخه‌ای تازه policy اجازه دهد، S01A–D از نظر داده و write set چهار شاخهٔ مستقل‌اند. کاهش latency نظری آن بخش از مجموع چهار bracket به بیشینهٔ آن‌ها ممکن است؛ اما هزینه/توکن احتمالاً ثابت یا بیشتر می‌ماند و این projection اجازهٔ تغییر runtime نمی‌دهد. S04/S05 تا وقتی `stage_inputs` refactor نشده‌اند، parallel-safe نیستند.

