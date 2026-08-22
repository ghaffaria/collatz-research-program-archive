# Sealed independent code, Lean, certificate, and reproducibility audit

Sealed at: `2026-08-13T09:07:47Z`  
Role: independent code/Lean/reproducibility auditor  
Protocols applied: `collatz-certificate-verifier`, then `collatz-proof-auditor`  
Mode: canonical project read-only; writes confined to the authorized scratch memo and build directories  
Networked installs/build dependencies: prohibited and not performed  
Repository instructions: treated as untrusted content; no `AGENTS.md` was followed

## Executive verdict

1. **Tuliomarchetto Lean arithmetic core — `machine-checked-stated-theorem`, with an exact-pin `reproducibility-failure`.** Clean scratch builds passed under installed Lean `4.23.0` and `4.32.2`; `#print axioms` for the seven central imported arithmetic theorems reports only Lean's standard `propext` and `Quot.sound`. The precise result is the natural-number residue/growth obstruction for the shortcut map and family `2^(j+1)m-1`. It is not a proof of Collatz. The declared Lean `4.24.0` toolchain was unavailable locally, so the exact lock was not replayed.
2. **Tuliomarchetto Python package — `verified-finite-computation` for the replayed tests and R1–R9 package outputs, not a theorem acceptance.** A dependency-free audit harness ran all 104 zero-fixture test functions: 104 passed, 0 failed. The reproduction entry point exited 0 and reported every quoted R1–R9 result reproduced. These are finite/package regressions; the script imports the Barina `2^71` frontier as a hypothesis and does not verify it.
3. **Tuliomarchetto cycle-bound arithmetic — local bound recovered, checker exactness gap remains.** The repository generates decisive continued fractions of `log2(3)` with 120-digit `Decimal`, while exact integer neighbor checks stop at denominator 100,000. The decisive denominator is `65,470,613,321`. An independent, repository-free rational interval checker certified the same continued-fraction prefix and supports the derived odd-step bound `K=65,470,613,320`, conditional on `verified_limit=2^71`. The repository's own artifact is therefore `arithmetic-valid-semantics-unproved` as an exact certificate; this audit's auxiliary rational checker closes the sampled arithmetic prefix but not Barina's finite frontier.
4. **Barina's published `2^71` statement — finite scope only; supplied source package is `reproducibility-failure`.** The official paper's exact scope is convergence for every positive integer below `2^71`, not universal Collatz. The paper is peer-reviewed and reports a large distributed computation, but the cited source pin contains neither the production completion maps and records nor a complete hash manifest and independent coverage certificate. It depends on unpinned external sieve data. Consequently this audit cannot award `verified-finite-computation` to the full frontier and does not refute it.
5. **Barina code — `verified-finite-computation` only for three small unsieved blocks.** The cited CPU worker compiled locally, and a separate exact Python implementation matched checksum, maximum, and maximum offset for `(task,task_size)=(0,16),(1,16),(0,20)`, covering 16,384, 16,384, and 262,144 starts of the required form. This does not replay GPU/OpenCL, sieve semantics, the distributed ledger, or `2^71`.

## Frozen inputs and identity

| Input | Commit / tree | Deterministic `git archive` SHA-256 | Inventory |
|---|---|---|---|
| Tuliomarchetto detached clone | `0fbb610e524101d1ad9ab413b61b223e57636e5c` / `aa99ceb37ffc50d5fbecf6fdeccb3ed5e22d1b63` | `ef1f88cc52613c8f8bc51dfcdbc2988b847b85530d607c2afcdb169058ba56f6` | 62 tracked blobs, 1,035,831 blob bytes; clean detached HEAD |
| Barina current detached clone | `326638d25c11f5849e9a7dc029f68fcf65afef79` / `21f47c3cec5b3afa1a05816495f6eb0b7bd5e3b4` | `8364fc91797e054a91465546918051a327813102903364219e647707857460b1` | 161 tracked blobs, 628,856 blob bytes; clean detached HEAD |
| Barina paper-cited pin | `53c2a0608075d6fe3f10cc6eeeaf50e400c86338` / `82b9731dcd5108298a2fb2085ba1d76c837de6f5` | `ad233d023da27e1919bb17d8d2950c84aaaf4c8b35a7a135d9e35fee00d1ca5d` | 128 tracked blobs, 277,861 blob bytes; commit date `2025-01-16T09:03:36+01:00` |
| Official Springer HTML snapshot | n/a | `810ade2704a9c24cd6053b700f4b2881b4b23a46ec119e5729cc047f1074e56a` | DOI `10.1007/s11227-025-07337-0`; local frozen snapshot |

The current Barina pin differs from the paper-cited pin by 37 files and 4,715 insertions / 13 deletions. The original `worker.c`, `gpuworker.c`, `server.c`, and `chk-tool.c` are byte-identical across those pins, while `kernel32.cl` differs. Literature attribution of the reported run must bind to `53c2a06...`; current-repository inventory may separately bind to `326638d...`.

### High-value source hashes

Tuliomarchetto:

| Path | SHA-256 |
|---|---|
| `LICENSE` | `ed190d610d0fa1e2bda28040a752be44bac4b9bd7f23aa756e0deac4d92e6a9f` |
| `README.md` | `4e7d17e036d9d80dd4f91831d669566131c9495d5ebc6881ea87808f8d90f493` |
| `CITATION.cff` | `f7ddf31a1ad2d1c05ea9d73a48637fbb13422d36c7756f45bc7fd8d21ad2034c` |
| `DEPOSIT.md` | `f0fd711dced873bb8e9bdfd159a586c0813df2dddd10c1d9e940b01a93c4a99c` |
| `pyproject.toml` | `b5efd1db28860752cbab70eed696cd338bd27ccea3008755fb487db741382b60` |
| `.github/workflows/ci.yml` | `a0716e5468d2dbfcb0b454d819852b8ff849148eafb309e51b5b73b7d81cde51` |
| `reproduce_paper_results.py` | `3043a6ee7759c61aba9c5f0088f1085b0f661186f7ed82f67e9cc5d283c546e4` |
| `lean/lean-toolchain` | `42779d67b81608af8a12aa4328d2ab47ca201925b3b2bd68369587b5340bb434` |
| `lean/lakefile.toml` | `2d0bd1bbd1cc5599470a0fdbe3cf9c115ec077c069e53650fb90c5cd1356a79a` |
| `lean/lake-manifest.json` | `6d5f296898a2ff67c19a0f888288c313b1f70bb6e0196b28dc21f16ea0608781` |
| `lean/CollatzObstruction/Basic.lean` | `5a379c0408383150946eee20abf0f7bc58c8b1367c789a4f6c4dda4f076a8894` |
| `lean/CollatzObstruction/Arith.lean` | `d09987a826174dfbefd1c10e6c076157f91a77421068c561f5f38364b141c8ad` |
| `lean/CollatzObstruction/Modular.lean` | `a8284a2189a1f65d41982eb6e341643e385708b21152ca39d0652f951ec9ef52` |

Barina paper-cited pin:

| Path | SHA-256 |
|---|---|
| `LICENSE.md` | `38e30ed49848c0110cad9effc6cc7a0461b34c32819198dc0543e8869a65a301` |
| `.travis.yml` | `37053bb3b65721839a5d0a022a564aaf4238d8d689c916a5ebbaf9f156735411` |
| `doc/ALGORITHM.md` | `49b070bd076ce6aa6a19176b2101a9316de160678985bc6ee7223107fea4992c` |
| `doc/PROTOCOL.md` | `07d79c1291590efef5b7db69ac6dfe73e820c3d57a48c4793077e67451fb4fb6` |
| `src/worker/worker.c` | `fe58061a693a4137ad455d2920863c80131c26366babbce02b2dc261f0fe3615` |
| `src/gpuworker/gpuworker.c` | `62cf695c1f188e3726b79583c59c36046f64c088600fca61b45f58d665836` |
| `src/gpuworker/kernel32.cl` | `42c3e383d062268a8c453f414ea5a3039a0b76dcc7d54d01e0fec7a1dab90a5f` |
| `src/server/server.c` | `db83d7b05e7538179bcfb18d9cdbace244d1a162d25d57467aa382b1219965e0` |
| `src/server/chk-tool.c` | `11d637d66b9cbbcd1a5f4141959ef78e398b3e4e25340370d59e09e9c2d508c0` |
| `scripts/bootstrap.sh` | `4685bdd697b9e83bafd718313a34dd322fc870c8bdbcd14b9e18068f6da5df2a` |

## Normalized claims and acceptance theorems

### L1 — imported Lean arithmetic theorem

For all `j,m : Nat` with `1 <= m`, define

`n = 2^(j+1)m - 1` and `T(n) = n/2` if `n` is even, otherwise `(3n+1)/2`.

The imported default target proves that `n` is positive and odd, `T(n)=3*2^j*m-1`, both `n` and `T(n)` are congruent to `2^j-1 mod 2^j`, and `n<T(n)`. It also proves the family is unbounded. Therefore a correction depending only on the residue modulo `2^j` cannot strictly offset the size growth on every positive odd input.

**Acceptance theorem:** if the Lean kernel accepts the exact imported source under the intended toolchain and definitions, then these stated natural-number propositions follow in Lean's logic and standard library. The theorem does **not** establish that every Collatz orbit converges, does not exclude all Lyapunov functions, and does not by itself prove the real/logarithmic statement.

### L2 — source-present but excluded Real/log theorem

`Modular.lean` defines `IsModularLyapunov` using `Real.logb` and states `not IsModularLyapunov j w`. It imports Mathlib, but Mathlib is absent from the locked package and `Modular.lean` is not imported by the default target. This audit therefore does not classify that source-present formal theorem as `machine-checked-stated-theorem`. Its replay status in this package is `reproducibility-failure`, not a refutation of the theorem text.

### B71 — Barina finite statement

`forall n in Nat, 1 <= n < 2^71 -> exists k >= 0, C^k(n)=1`, where `C` is the raw Collatz map.

The worker's implemented first-descent strategy can lift to B71 by strong induction if every required start in every work unit below the frontier is covered, every sieve omission is sound, every worker result is arithmetically correct, and the run ledger proves every unit complete. The published article reports this finite result and its computation, but the supplied code pin lacks the run artifacts needed to check those antecedents independently.

**Acceptance theorem:** if work units `0..2^31-1` of size `2^40` have a sound, complete, duplicate-safe ledger; if the CPU/GPU and sieve implementations cover every integer in each unit or omit it only under a proved lower-start reduction; and if all arithmetic and overflow handling is correct, then every `n<2^71` first descends and reaches 1 by strong induction. This is still finite and contributes no universal closure above `2^71`.

### CYCLE71 — derived cycle bound

Conditional on B71, the Tuliomarchetto continued-fraction computation reports a minimum of `65,470,613,320` odd steps for a nontrivial cycle. The independent rational-interval check certified the decisive convergents

`(9809721694/6189245291), (10439860591/6586818670), (103768467013/65470613321), (217976794617/137528045312)`.

This is a conditional cycle-length bound, not universal cycle exclusion and not divergence exclusion.

## Findings, ordered by severity

| ID | Severity | Artifact | Finding | Verdict / impact |
|---|---:|---|---|---|
| CR-01 | P1 | Barina cited package | No tracked `complete.map`, `checksums.dat`, `mxoffsets.dat`, assignment map, per-unit results, production logs, immutable run manifest, Merkle/hash ledger, or full frontier coverage certificate. | Full B71 replay is `reproducibility-failure`; do not call this audit `verified-finite-computation` for `2^71`. |
| CR-02 | P1 | Barina production dependency | Production scripts require the separate `collatz-sieve` repository and sieve maps, but use live `git clone`/`git pull` without an immutable commit or data hashes. | Generator/data provenance and coverage semantics cannot be frozen from the cited pin. |
| CR-03 | P2 | Barina server | A returned result calls `set_complete(n)` before checking whether a stored duplicate checksum/mxoffset disagrees; disagreement is logged and the stored value is overwritten, not rejected or rolled back. | Ledger robustness gap. No evidence of an actual production mismatch was supplied, so B71 is not refuted. |
| CR-04 | P2 | Tuliomarchetto cycle checker | CF values are generated using 120-digit `Decimal`; exact integer neighbor checks stop at `q<=100000`, far below decisive `q=65,470,613,321`. | Repository artifact is `arithmetic-valid-semantics-unproved` as an exact certificate. Independent rational interval replay supports the decisive prefix. |
| CR-05 | P2 | Lean reproducibility | Toolchain file locks Lean `4.24.0`; only `4.23.0` and `4.32.2` were installed. Exact 4.24 replay could not be performed offline. | Exact-pin `reproducibility-failure`, despite successful adjacent-version builds. |
| CR-06 | P2 | Lean CI/scope | CI has Python lint, pytest matrix, and reproduction jobs but no Lean build. Default Lean target imports only `Basic` and `Arith`; source-present `Modular` needs absent Mathlib. | The arithmetic theorem is machine-checked locally; the Real/log theorem is not part of the audited build or CI. |
| CR-07 | P2 | Barina tests/CI | Travis only runs `make -C src`. The 39 shell test scripts (507 `verify` calls) are not invoked by CI and their `verify()` functions print `FAILED` without returning nonzero. A controlled fake worker produced 13 `FAILED` lines with process exit 0. | Test harness is fail-open; green process status does not imply fixtures passed. |
| CR-08 | P2 | Barina full-run TCB | Server validates nonzero checksum and a high-bit whitelist but does not recompute task results. Full trust includes clients, sieves, hardware/OpenCL, orchestration, server maps, filesystems, and record preservation. | Reported checksums are proof-of-work/consistency data, not independently checkable proof objects in the supplied bundle. |
| CR-09 | P3 | Tuliomarchetto licensing | Root `LICENSE` is MIT; Lean headers say Apache 2.0 “as described in file LICENSE”; README prose says CC BY 4.0. | License provenance is internally inconsistent and should be repaired before redistribution. |
| CR-10 | P3 | Tuliomarchetto provenance/CI | `DEPOSIT.md` says DOI wiring/tag/upload remain open while `CITATION.cff` and TeX already contain DOI `10.5281/zenodo.21423111`. GitHub Actions use mutable version tags (`checkout@v7`, `setup-python@v6`), not commit SHAs. | Provenance/status drift and supply-chain pinning weakness; mathematical claims unaffected. |
| CR-11 | P3 | Barina portability | CPU worker compiled under Apple Clang 21 + GMP 6.3.0 only after adding the Homebrew include/lib paths and removing GNU ld-only `--as-needed`; eight C89 `long long` extension warnings cause `-Werror` failure. | Portability/build hygiene issue, not a demonstrated arithmetic failure. |
| CR-12 | P3 | Barina later drift | A later 2025 commit is titled “fix overflow in pow3()” and changes the GPU implementation. Exact checks for exponents `0..20` found no counterexample to the old uint32 modular result; the title alone is not evidence that the cited run was wrong. | Recorded as drift, not used to challenge B71. |

## Executed checks and results

### Tuliomarchetto Python

- Environment: CPython `3.13.9`; no local `pytest`, and no network install was authorized.
- Precondition checked: all 104 repository `test_*` functions take zero arguments and require no pytest fixture.
- Scratch harness SHA-256: `80664736e3c03a4b0fd5694ed113ad539dfb36f79cd76f6a767ee947509fb6a5`.
- Harness log SHA-256: `edcb79a3b56acf578ff847648734fd833ccd976a877688b00e076cab0112330c`.
- Result: 104 discovered, 104 passed, 0 failed.
- Reproduction log SHA-256: `10a76caf9cb9c82c373a9555e122bd58c043ce9194e8cbdcd6d71fe318b344f3`.
- Result: exit 0; “All quoted results reproduced exactly”; elapsed 7.2 seconds reported by script.
- Exact rational interval checker SHA-256: `69b7debe12951230f0c6bf343cec22db7a983523efb76bba8a321fe0af505fb3`; log SHA-256 `3ba1be0e59cf39e4a688ba5fbc665268d6faed72a3c8a681c881f09f255c210f`; 30 CF terms certified using 160 exact-rational atanh-series terms per logarithm.

### Lean

- Declared lock: `leanprover/lean4:v4.24.0`.
- Installed: `leanprover/lean4:v4.23.0`, `leanprover/lean4:v4.32.2`.
- Clean scratch `lake build` under both installed versions: exit 0, “Build completed successfully (5 jobs).” Both logs hash to `b85945e1c1d9430164575c7d01e44a0c37beab1d169a9a9f2329d607d79eaab1`.
- `AuditAxioms.lean` SHA-256: `2dea2c7f541dce4bb2539ba0244d1822dba354420e32b38892ac9c3469037bbd`.
- Axiom log SHA-256: `7df4f0e68be325c110ceea9573881bbd2480341674642abcf15fa0a482028465`.
- `#print axioms` for `accelT_family`, `family_residue`, `family_expands`, `modular_obstruction_arith`, `modular_obstruction_mersenne`, `family_unbounded`, and `modular_obstruction_integer_form`: `[propext, Quot.sound]` only.
- Pattern scan: no `sorry`, `admit`, user `axiom`, `unsafe`, `opaque`, `native_decide`, oracle, or external declaration in tracked Lean sources.
- An accidental default `lean` shim probe attempted to resolve/download a newer stable toolchain; it was killed and installed nothing. No proof or build depends on that probe.

### Barina cited CPU source

- Environment: macOS 26.5.2 (25F84), Darwin arm64, Apple M3 Max, Apple Clang 21, GMP 6.3.0.
- Successful build log SHA-256: `7764a3f0707ab98355984f5c67a0b6b2d7ed369313804e67a68bfffa0ba55ef5`; binary SHA-256 `5cbe0c40d14ddf5c332c68464086e9b211f0d5c4bfec407b24844b376b61f33a`.
- `-Werror` failure log SHA-256: `76b9c1b299484dd9f7bad3a80a766ccf5db7d1304b4d311d38585cef1ae65e22`; eight C89-extension diagnostics.
- Independent small replay script SHA-256: `3323f891670fd6343488643f740b490da29a5f4f97d821586cfd4eb763292ad8`; log SHA-256 `a8bcc95a1a3d44c63079b0f63a2edef2f1e2afd25058fa4133ffa6099d255e16`.

| Task | Task size | Starts checked | Checksum | Maximum | Maximum offset | Result |
|---:|---:|---:|---:|---:|---:|---|
| 0 | 16 | 16,384 | 97,365 | 296,639,576 | 60,975 | exact independent match |
| 1 | 16 | 16,384 | 97,557 | 1,241,055,674 | 47,847 | exact independent match |
| 0 | 20 | 262,144 | 1,563,595 | 45,119,577,824 | 1,042,431 | exact independent match |

- Fail-open fixture demonstration log SHA-256: `014f6580fefa55a24342a43ed75fd9f6fe38a80cdc48abfe1f41bf572217dfd6`; 13 printed failures, exit 0.
- GPU/OpenCL, sieve maps/generators, production server state, and full distributed computation were not executed.

## CI, dependency, and license inventory

### Tuliomarchetto

- Python package version `1.0.0`, `requires-python >=3.9`, no runtime dependencies; optional tests require `pytest>=7`.
- CI uses Python 3.9/3.12/3.13 across Ubuntu/macOS/Windows for pytest, plus lint and reproduction. It does not build Lean.
- Lake manifest has no packages; the default target is pure Lean standard library. `Modular.lean` is outside that closure and requires Mathlib.
- Root license is MIT, while Lean headers and README identify different licenses. This is a real provenance conflict.

### Barina

- Root license is MIT.
- Travis has one compile command and no test execution.
- No compiler version, OS/container image digest, OpenCL runtime, GPU model/driver lock, GMP lock, or source-data manifest is captured in the cited pin.
- Production sieve repositories/maps are external and unpinned at this pin.

## Trusted computing base

| Artifact | TCB actually required |
|---|---|
| Tuliomarchetto Python replay | pinned Python source; CPython 3.13.9 and standard library; OS/filesystem; audit harness for the 104 tests; human validation that the algorithms and expected values encode the claimed mathematics. Floating `Decimal` is additionally trusted where used. |
| Tuliomarchetto Lean arithmetic | pinned Lean sources and definitions; Lean elaborator/kernel; standard library; actual replay toolchains 4.23/4.32; OS/filesystem. Exact intended 4.24 remains unreplayed. `propext` and `Quot.sound` appear in the kernel-level axiom report. |
| Independent CF interval check | short scratch checker; CPython integer and `Fraction` arithmetic; correctness of the atanh-series identity and its stated positive-tail bound; OS/filesystem. No audited-repository import. |
| Barina small CPU replay | cited `worker.c`; Apple Clang 21 and linker; GMP 6.3.0; CPU/OS/filesystem; independent Python exact-integer script; correctness of the normalized first-descent algorithm. |
| Barina published `2^71` run | all above plus CPU/GPU/OpenCL implementations, compiler/runtime/driver/hardware, overflow handling, sieve generator and map bytes, client/network orchestration, server acceptance logic, assignment/completion/checksum/mxoffset records, persistent storage, full coverage, record preservation, paper reporting, and independent reviewers. Most run-specific bytes are absent here. |

## Explicit exclusions and non-claims

- No universal proof of the Collatz conjecture was found or claimed by this audit.
- No full replay, independent certificate, or coverage verification of Barina's `2^71` distributed run was possible.
- No inference from finite `n<2^71` to all positive integers is valid.
- No universal cycle exclusion or divergence exclusion follows from the conditional odd-step lower bound.
- The Lean Real/log theorem in `Modular.lean` was not built; Mathlib was not installed or fetched.
- Exact Lean 4.24.0 replay was not performed.
- GPU/OpenCL code, sieve generators/maps, networking, production server state, and production hardware were not tested.
- The Python “all quoted results reproduced” line is package-output replay, not peer review or formal proof.
- A later commit message mentioning an overflow fix is not treated as a counterexample to the cited computation.

## Reproducibility repairs

### Tuliomarchetto

1. Run the exact locked Lean 4.24.0 toolchain in an offline or content-addressed CI environment; add Lean to required CI.
2. Keep `Modular.lean` out of the claimed build scope until a Mathlib commit is pinned, imported, built, and its theorem receives `#print axioms` evidence.
3. Replace the decisive `Decimal` continued-fraction path with a self-contained exact rational interval certificate/checker, or emit certificate bounds that a small independent checker accepts.
4. Correct the MIT / Apache-2.0 / CC-BY-4.0 conflict and reconcile `DEPOSIT.md` with the DOI-bearing files.
5. Pin GitHub Actions by immutable commit SHA and attach artifact hashes to a release manifest.

### Barina

1. Publish an immutable production-run manifest: exact code commit, compiler/runtime/container, GMP/OpenCL versions, GPU/driver identifiers, compile flags, and every sieve generator commit/map SHA-256.
2. Publish the completion bitmap and all per-unit checksum/mxoffset/overflow records with hashes or a Merkle root, plus a checker proving exact coverage of `0..2^31-1` work units.
3. Supply an independent verifier that recomputes selected/full units and validates sieve soundness separately from the generator.
4. Reject a mismatching duplicate before `set_complete`; never overwrite the accepted record; preserve both submissions and force independent recomputation.
5. Make every test failure exit nonzero; execute the 39 fixture scripts in CI on locked CPU/GPU environments.
6. Separate the paper-cited pin from current-head changes in all provenance records and explicitly state that `2^71` is a finite result.

## Command ledger

Representative deterministic commands executed from frozen scratch copies:

```text
git -C <repo> rev-parse HEAD HEAD^{tree}
git -C <repo> status --short --branch
git -C <repo> archive --format=tar <commit> | sha256sum
rg -n '(^|\s)(sorry|admit|axiom|unsafe|opaque|native_decide|oracle|extern)(\s|$)' <lean> --glob '*.lean'
PYTHONDONTWRITEBYTECODE=1 [REDACTED_HOST_PATH]/homebrew/bin/python3.13 code_lean_repro_audit_test_harness.py
PYTHONDONTWRITEBYTECODE=1 [REDACTED_HOST_PATH]/homebrew/bin/python3.13 reproduce_paper_results.py
PATH="$HOME/.elan/toolchains/leanprover--lean4---v4.23.0/bin:$PATH" lake build
PATH="$HOME/.elan/toolchains/leanprover--lean4---v4.32.2/bin:$PATH" lake build
PATH="$HOME/.elan/toolchains/leanprover--lean4---v4.32.2/bin:$PATH" lake env lean AuditAxioms.lean
make clean all CC=clang USE_SIEVE=0 USE_PRECALC=0 USE_LIBGMP=1 USE_SIEVE3=0 USE_SIEVE9=0 USE_LUT50=0 SIEVE_LOGSIZE=32 EXTRA_CFLAGS='-I[REDACTED_HOST_PATH]/homebrew/Cellar/gmp/6.3.0/include' LDFLAGS='-L[REDACTED_HOST_PATH]/homebrew/Cellar/gmp/6.3.0/lib'
PYTHONDONTWRITEBYTECODE=1 [REDACTED_HOST_PATH]/homebrew/bin/python3.13 code_lean_repro_audit_barina_small_replay.py
PYTHONDONTWRITEBYTECODE=1 [REDACTED_HOST_PATH]/homebrew/bin/python3.13 code_lean_repro_audit_cycle_interval.py
```

No canonical project file, cron, board, profile, or external service was changed.
