# Lean external artifact verification

Source: `tuliomarchetto/collatz@0fbb610e524101d1ad9ab413b61b223e57636e5c`.

## Exact statement scope

Default Lean target imports `Basic` and `Arith`. It machine-checks a narrow natural-number residue/growth obstruction used in the modular-Lyapunov note. It does **not** prove Collatz termination, universal absence of Lyapunov functions, or the Real/log theorem in `Modular.lean`.

## Replay

- pinned toolchain in repository: Lean `4.24.0`;
- exact 4.24.0 toolchain was unavailable locally, so exact-pin replay verdict is `reproducibility-failure`;
- clean cross-version builds passed under installed Lean 4.23.0 and 4.32.2;
- source search found no `sorry`, `admit`, custom `axiom`, `unsafe`, native oracle, or equivalent escape marker;
- `#print axioms` under 4.32.2 reported only standard `propext` and `Quot.sound` dependencies for the inspected theorem chain.

Python side: ۱۰۴ از ۱۰۴ test function در dependency-free audit harness پاس شد و `reproduce_paper_results.py` کامل اجرا شد. این replay فقط repository claims خودش را می‌سنجد.

Verdict: `machine-checked-stated-theorem` برای theorem حسابی محدود در buildهای cross-version؛ `reproducibility-failure` برای pin دقیق 4.24.0؛ هیچ root implication.

## Barina certificate boundary

کد paper-cited با GMP build شد و سه block کوچک با replay مستقل دقیقاً تطبیق داشت. اما completion map تمام `2^31` work unit، checksumها، logها و pin/hash وابستگی sieve منتشر/موجود نبودند. بنابراین full `2^71` به `verified-finite-computation` مستقل ارتقا پیدا نکرد؛ در این intake یک نتیجهٔ peer-reviewed متناهی با replay کامل محلیِ unavailable است.

