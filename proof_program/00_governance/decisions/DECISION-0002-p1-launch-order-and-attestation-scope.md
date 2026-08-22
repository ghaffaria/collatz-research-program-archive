# DECISION-0002 — ترتیب launch و دامنهٔ attestation برای P1 successor

تاریخ: `2026-08-06`

وضعیت: `ACCEPTED_FOR_FORWARD_CONTRACTS`

## ورودی نقد

- path: `[LOCAL_USER_HOME]/.codex/attachments/04ee8199-3657-4873-b25c-b86a378a507d/pasted-text.txt`
- size: `13989`
- SHA-256: `5a1fe711461e4ca45a5373cf41eec0821d8e01a6915be9f18a7df903628ef909`

این تصمیم فقط semantics اجرای آینده را دقیق می‌کند. هیچ run منجمد، state، registry یا
وضعیت ریاضی را تغییر نمی‌دهد.

## تصمیم‌ها

### ۱. scaffold پیش از inference

پس از PASS همهٔ gateهای read-only و pre-scaffold، ترتیب اجباری چنین است:

```text
resolve semantic revision and collision
→ atomic canonical scaffold creation
→ materialize frozen contracts into the scaffold
→ replay contract byte identities
→ transmit at most one effective worker request
→ preserve raw response/runtime evidence
→ finalize the same scaffold for every observed outcome
```

هیچ model inference پیش از وجود scaffold canonical و contractهای execution داخل آن
مجاز نیست. اگر failure مانع finalization کامل شد، scaffold ناقص حفظ می‌شود؛ delete،
reuse، repair-in-place و promotion ممنوع است.

### ۲. یکتایی revision معنایی

timestamp جدید مجوز تکرار revision معنایی نیست. برای lineage
`P01 / F1-X / valuation-checkpoint-totality-triage`، وجود هر `r02` به معنی مصرف‌شدن
آن revision است. fallback خودکار به `r03` ممنوع و نیازمند دستور صریح تازه است.

### ۳. نبود detached gate برای P1

governance جاری فقط برای P0 محل detached gate تعریف کرده است. P1 حق ساخت
`gate-attestation`، sidecar بیرونی یا authoritative gate location تازه ندارد.
پس از freeze فقط یک replay تازه و read-only اجرا می‌شود. command/checker/result و
stdout size/SHA-256 آن در پاسخ controller و، در صورت transition مجاز، event رجیستری
ثبت می‌شود. این replay evidence یکپارچگی package است، نه proof verdict یا phase gate.

### ۴. مرز visibility مهارت The Mind

controller می‌تواند tree منجمد The Mind را فقط برای ساخت role-control prompt بخواند.
worker هیچ skill directory، `SKILL.md`، path، metadata یا resource نامرتبط دریافت
نمی‌کند. worker فقط این دو طبقهٔ جدا را می‌بیند:

1. role-control prompt و output schema منجمد به‌عنوان execution methodology؛
2. exact target-card bytes به‌عنوان تنها research artifact.

COMMON_BRIEF و common manifest فقط controller/provenance input هستند. source tree،
derivation process، role-prompt identity و inclusion واقعی در effective request باید
machine-observable باشند.

### ۵. ظرفیت خروجی fail-closed

context window با output-token limit یکی نیست. budget معتبر باید پیش از scaffold و
بدون inference اضافی، این موارد را pin کند:

- upper bound non-null که request کرده و server پذیرفته/echo کرده است؛
- context-window limit non-null و source/record identity منجمد و متصل به exact
  model/runtime/endpoint؛
- reasoning level و model دقیق؛
- schema با `maxItems` و `maxLength` متناهی؛
- worst-case visible serialized-output estimate؛
- reasoning-token reserve منجمد و evidence مبنای آن؛
- token count تمام exact model-visible input bytes، estimator identity و input-token
  uncertainty reserve؛
- tokenizer/estimator identity؛
- دو نامساوی مستقل
  `required_visible_serialized_output_tokens + frozen_reasoning_token_reserve_tokens
  <= qualified_server_accepted_max_output_tokens` و
  `frozen_model_visible_input_tokens + frozen_input_tokenization_uncertainty_reserve_tokens
  + qualified_server_accepted_max_output_tokens <= qualified_context_window_tokens`.

عدد `24000` پیش‌فرض نیست. qualification فعلی isolation فیلد
`max_output_tokens` را در effective request ثبت نکرده است (`absent`) و
`response.created`/`response.completed` مقدار `null` را بازتاب داده‌اند؛ بنابراین
هیچ upper bound درخواستی و server-accepted غیر-null ثابت نشده است؛ context-window
catalog نیز بدون source/authority identity منجمد acceptance evidence نیست. اگر input
accounting یا reasoning reserve قابل‌دفاع نیز قابل مشاهده نباشد، capacity همچنان
unknown است. بنابراین
قرارداد r02 تا ورود یک P0 capacity qualification منجمد،
`BLOCKED_PENDING_P0_OUTPUT_CAPACITY_QUALIFICATION` است. تغییر reasoning از `low`
نیز خارج از qualification فعلی است.

این decision و prompt مسدودشده مجوز اجرای capacity qualification نیستند؛ آن P0 run
به task صریح جداگانه نیاز دارد. capacity qualification باید exact candidate schema
یا compatibility contract منجمد آن را نیز پوشش دهد. در launch آینده، schema و
estimator ledger ابتدا در temp freeze می‌شوند، سپس gate ظرفیت روی همان bytes اجرا
می‌شود و فقط بعد از PASS scaffold ساخته می‌شود.

### ۶. تفکیک lifecycle

هر controller باید این متغیرها را جداگانه ثبت کند:

```text
p1_run_scaffold_created
worker_request_transmitted
worker_response_received
worker_inference_count
successful_model_controlled_external_action_count
p1_package_frozen
postfreeze_replay_completed
postfreeze_replay_passed
```

`worker_request_transmitted=true` فقط زمانی است که sanitizer، effective request را به
endpoint inference upstream فرستاده باشد؛ loopback host call به‌تنهایی launch نیست.
هر request منتقل‌شده یک inference محسوب می‌شود، حتی اگر transport، truncation یا schema
بعداً fail شود.

`worker_response_received` فقط دریافت HTTP response و حداقل یک body byte یا SSE event
را نشان می‌دهد؛ terminal completeness predicate جداست. اگر finalization/freeze شکست
خورد، گزارش نباید scaffold را frozen بنامد. پس از transmission و replay موفق،
`p1_launch_started=true` و `worker_inference_count=1` ثبت می‌شود؛ در replay ناموفق،
واقعیت inference گزارش می‌شود ولی state transition مجاز نیست.

## پیامد و عدم تغییر گذشته‌نگر

- runهای frozen قبلی اصلاح یا بازتفسیر نمی‌شوند.
- `RUN_PROTOCOL.md`، `ARTIFACT_ROUTING.md` و master prompt موجود تغییر نمی‌کنند؛
  قرارداد one-shot جدید این semantics را برای r02 تخصصی می‌کند.
- redesign راهبردی به دو lane «اکتشاف سریع / promotion سخت‌گیرانه» تصمیم جداگانه‌ای
  برای چرخه‌های بعد است و در این patch تصویب نمی‌شود.
- `F1-X`، `F1` و `R` باز می‌مانند و `root_release_gate=FAIL` است.
