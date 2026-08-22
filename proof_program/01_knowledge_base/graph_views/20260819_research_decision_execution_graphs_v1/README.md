# مجموعهٔ گراف‌های تصمیم و اجرای پژوهش کولاتز — نسخهٔ ۱

تاریخ projection: `2026-08-19`

این پوشه یک **نمای مشتق‌شده و غیرحاکمیتی** از قرارداد و اجرای W2 است. نه قرارداد اجرایی را عوض می‌کند، نه hold را رفع می‌کند، نه artifact پژوهشی را promote می‌کند و نه verdict اثباتی می‌سازد. وضعیت مشاهده‌شده: `FOCUSED_OPERATIONAL_HOLD` در `S03`، با `proof_candidate=none`، `proof_loop_admitted=false` و `root_claim_changed=false`.

## نتیجهٔ محوری

W2 از نظر منطقی یک execution graph دارد، اما پیاده‌سازی زندهٔ آن عمداً یک **workflow مرحله‌ای و کاملاً ترتیبی** است (`max_parallel_tasks=1`). چهار salvage نخست از نظر ورودی علمی مستقل‌اند؛ بااین‌حال کنترلگر آن‌ها را یکی‌یکی materialize می‌کند. مسیرهای A و B نیز از نظر سؤال پژوهشی رقیب‌اند، ولی در پیاده‌سازی فعلی `S05` همهٔ خروجی‌های پیشین، از جمله `S04`، را می‌خواند و پس استقلال اجرایی واقعی ندارند.

hold جاری یک failure قراردادی/اعتبارسنجی است: packetهای S03 فیلد `exact_statement` دارند، ولی validator فیلد `statement` را الزام می‌کند. این mismatch هیچ route را از نظر ریاضی refute نمی‌کند.

## فهرست گراف‌ها

| # | گراف | پرسش محوری |
|---|---|---|
| 21 | [گراف تصمیم مقایسه‌ای Route A/B](graphs/21_route_decision.md) | کدام شروط به ادامه، rework یا توقف هر route می‌انجامد؟ |
| 22 | [گراف اجرای W2](graphs/22_w2_execution.md) | توپولوژی منطقی و ترتیب واقعی کنترلگر چه تفاوتی دارند؟ |
| 23 | [گراف مسیر بحرانی پژوهش](graphs/23_research_critical_path.md) | bottleneck ساختاری کجاست و چه چیزی دربارهٔ latency هنوز UNKNOWN است؟ |
| 24 | [گراف feedback و retry](graphs/24_feedback_retry.md) | failure چگونه به retry، wait یا hold route می‌شود؟ |
| 25 | [گراف مالکیت و write collision](graphs/25_ownership_write_collision.md) | چه کسی/چه مرحله‌ای کدام artifact را می‌نویسد و برخوردها کجاست؟ |
| 26 | [گراف استقلال عامل‌ها](graphs/26_agent_independence.md) | استقلال علمی، داده‌ای، نوشتاری و اجرایی کجا واقعاً برقرار است؟ |
| 27 | [گراف زمانی status و supersession](graphs/27_temporal_status_supersession.md) | r01 چگونه به r02 رسید و hold فعلی چگونه شکل گرفت؟ |
| 28 | [گراف هزینه–اطلاعات](graphs/28_cost_information.md) | هر مرحله چه اطلاعاتی می‌افزاید و کدام سنجه‌های هزینه هنوز ثبت نشده‌اند؟ |

## فایل‌های کنترل

- [EXECUTION_VOCABULARY.md](EXECUTION_VOCABULARY.md): معنای node، edge، status و UNKNOWN.
- [EVIDENCE_INDEX.md](EVIDENCE_INDEX.md): شواهد دقیق `file:line`.
- [SOURCE_PROVENANCE.json](SOURCE_PROVENANCE.json): path، اندازه و SHA-256 منابع.
- [OBSERVED_RUNTIME_STATE.json](OBSERVED_RUNTIME_STATE.json): capture پایدار از دو state mutable هنگام projection.
- [graph_catalog.json](graph_catalog.json): کاتالوگ machine-readable.
- [execution_graph_manifest.json](execution_graph_manifest.json): projection قابل‌اعتبارسنجی از workflow ترتیبی فعلی؛ executable authority نیست.
- `OUTPUT_MANIFEST.sha256`: checksum همهٔ خروجی‌ها؛ خود manifest از ledger خودش مستثناست.

## قاعدهٔ تفسیر

1. `done` در Kanban مساوی `accepted` در کنترلگر نیست.
2. schema failure مساوی falsification ریاضی نیست.
3. استقلال موضوعی مساوی قابلیت اجرای موازی نیست.
4. critical path بدون durationهای معتبر فقط ساختاری است؛ critical path زمان‌وزن‌دار در این snapshot `UNKNOWN` است.
5. هر به‌روزرسانی باید در پوشهٔ نسخه‌دار تازه، با snapshot و hash تازه ساخته شود.
