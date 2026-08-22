# واژگان اعتبار و شواهد

## محور ۱ — هویت و integrity

- `UNPINNED`: نسخه یا bytes دقیق معلوم نیست.
- `HASH_PINNED`: path/bytes با hash قفل شده‌اند.
- `FROZEN_PACKAGE`: package و manifest نسخه‌دار و غیرقابل‌تغییرند.
- `SUPERSEDED`: artifact حفظ می‌شود ولی authority جاری ندارد.

Integrity فقط می‌گوید «چه بایتی بررسی شد»؛ حقیقت ریاضی را نتیجه نمی‌دهد.

## محور ۲ — reproducibility

- `REPLAY_UNAVAILABLE`: داده، محیط یا artifact لازم موجود نیست.
- `PARTIAL_REPLAY`: subset یا چند microcase مستقل replay شده‌اند.
- `CROSS_VERSION_REPLAY`: نسخه‌های مجاور build شده‌اند، نه pin دقیق.
- `EXACT_PIN_REPLAY`: نسخه و محیط ادعاشده دقیقاً replay شده است.
- `REPRODUCIBILITY_FAILURE`: replay مقرر کامل نشده یا accounting/provenance ناقص است.

## محور ۳ — verdict ریاضی

- `refuted`
- `incomplete`
- `conditional-result`
- `valid-local-result`
- `verified-finite-computation`
- `machine-checked-stated-theorem`
- `proof-candidate-no-gap-found-in-this-audit`
- `not-a-formal-claim`

این vocabulary مطابق auditor است. `proved Collatz` از یک audit یا graph projection صادر نمی‌شود.

## محور ۴ — implication به proof DAG

- `none`: هیچ یال معتبر به گرهٔ بالادستی ندارد.
- `guardrail`: فقط یک route class را محدود یا falsifier فراهم می‌کند.
- `conditional`: با فرض bridgeهای فهرست‌شده implication دارد.
- `target-reaching`: یک obligation رسمی را واقعاً می‌بندد؛ در snapshot حاضر نمونه‌ای برای ریشه وجود ندارد.

## محور ۵ — publication و review

- `preprint`
- `peer-reviewed-finite`
- `repository-artifact`
- `machine-checked-at-stated-scope`
- `independently-audited`
- `community-acceptance-UNKNOWN`

Publication status با theorem scope و replay status متعامد است.

## واژگان یال

`asserts`، `has_bytes`، `hashed_as`، `normalized_into`، `supported_by`، `replayed_by`، `audited_by`، `classified_as`، `crosswalked_to`، `depends_on`، `trusts`، `excludes_from_tcb`، `does_not_imply`، `conditionally_implies`، `blocks`، `refutes`، `preserves_scope`، `supersedes` و `references`.

