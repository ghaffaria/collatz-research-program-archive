# G11 — فرض‌های لازم برای implicationهای کلیدی

پرسش: هر انتقال مهم دست‌کم به چه فرض‌های صریحی وابسته است؟ «حداقلی» در اینجا یعنی فهرست لازمِ ثبت‌شده، نه اثبات independence منطقی فرض‌ها. شواهد: `E04`، `E06`، `E08`.

```mermaid
flowchart TD
  RAW["raw-map termination R"]
  F1["universal first descent"]
  A1["exact map simulation"]
  A2["terminal equivalence"]
  A3["descent below original start"]
  A4["well-founded strong induction"]

  POINT["fixed-positive pointwise claim"]
  B1["coverage of every integer"]
  B2["all real transitions included"]
  B3["sound weights / no fake probability"]
  B4["valid terminal semantics"]
  B5["lift back to raw map"]

  A1 -->|"depends_on"| F1
  A2 -->|"depends_on"| RAW
  A3 -->|"depends_on"| F1
  A4 -->|"conditionally_implies"| RAW
  F1 -->|"premise"| A4

  B1 -->|"depends_on"| POINT
  B2 -->|"depends_on"| POINT
  B3 -->|"depends_on"| POINT
  B4 -->|"depends_on"| POINT
  B5 -->|"depends_on"| POINT

  classDef goal fill:#ffe7e7,stroke:#a00;
  classDef assumption fill:#fff5cc,stroke:#9c7a00;
  class RAW,F1,POINT goal;
  class A1,A2,A3,A4,B1,B2,B3,B4,B5 assumption;
```

قاعدهٔ استفاده: route packet باید برای هر گره زرد status و evidence جدا بدهد؛ جمع‌کردن آن‌ها زیر عنوان کلی «bridge» کافی نیست.

