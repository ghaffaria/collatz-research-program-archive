# G28 — گراف هزینه–اطلاعات

## اصل

هر stage باید با «کاهش عدم‌قطعیت» سنجیده شود، نه صرفاً تعداد artifact. در snapshot فعلی capهای ظرفیت ثبت شده‌اند، اما token، هزینهٔ پولی و latency تفکیک‌شده ثبت نشده‌اند؛ پس بهینه‌بودن workflow از نظر هزینه `UNKNOWN` است. [D03, D06]

```mermaid
flowchart LR
    R["76 raw reports<br/>high volume / unaudited"] -->|4 sessions| S1["S01A-D<br/>deduplicated claim families"]
    S1 -->|1 audit session| S2["S02<br/>scope-correct audited salvage"]
    S2 -->|2 attempts consumed| S3["S03 author-side<br/>two route packets"]
    S3 -->|schema mismatch| H["HOLD<br/>0 canonical S03 information"]
    H -. future cost UNKNOWN .-> S4["S04/S05 route deepening"]
    S4 --> S6["S06 integration/bypass"]
    S6 --> S7["S07 independent audit"]

    CAP["hard caps:<br/>20 sessions, 2 attempts/stage,<br/>1800s/task, 32 turns,<br/>75% provider threshold"] -. constrains .-> R
```

## ledger هزینه و ارزش اطلاعاتی

| واحد | cost proxy مشاهده‌شده | اطلاعات افزوده | canonical gain | UNKNOWN |
|---|---|---|---|---|
| S01A–D | ۴ session؛ bracketهای ۱۲–۱۸.۵ دقیقه | claim-family ledgers چهار lens | ۴ نتیجه | token و دلار |
| S02 | ۱ session؛ bracket ≈۱۶ دقیقه | replay و scope correction | ۱ نتیجه | disagreement resolution cost |
| S03 | ۲ session/attempt materialized | دو packet author-side در هر attempt | ۰ نتیجهٔ canonical | token، علت عدم pre-validation |
| S04/S05 | ۰ تا امروز | route-specific theorem delta | ۰ | همهٔ هزینه و gain آینده |
| S06/S07 | ۰ تا امروز | integration/bypass و audit نهایی | ۰ | همهٔ هزینه و gain آینده |

[D17, D18, D20, D21]

## سنجه‌هایی که نسخهٔ بعدی باید ثبت کند

| محور | سنجه | واحد/تعریف |
|---|---|---|
| token | `input_tokens`, `output_tokens`, `cached_tokens` | per task/attempt/model |
| latency | queue، model، validation، controller، end-to-end | ثانیه با timestamp جدا |
| cost | model/provider charge و retry waste | ارز یا cost unit ثابت |
| accuracy | schema-pass first attempt، audit agreement، claim correction rate | نسبت |
| information | unique audited claims، obligations closed/opened، candidates killed، entropy proxy | count + تعریف ثابت |
| graph benefit | serial baseline در برابر graph: wall time، token، cost، audited yield | paired experiment |
| reliability | retry rate، hold rate، stale-input rate، hash conflict rate | per stage/run |

## تصمیم اقتصادی فعلی

- execution graph برای **قابلیت مشاهده، provenance و gateها** ارزش واقعی دارد.
- parallel execution برای run جاری مجاز نیست و benefit آن اندازه‌گیری نشده است.
- پرهزینه‌ترین waste قابل مشاهده دو تلاش S03 است که پیش از dispatch با schema preflight می‌توانست آشکار شود؛ مقدار token/هزینهٔ هدررفته `UNKNOWN` است.
- مقایسهٔ graph با loop ساده فقط پس از ثبت سنجه‌های بالا و اجرای workload نماینده قابل حکم است.

