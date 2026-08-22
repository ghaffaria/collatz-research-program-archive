# Independent proof audit — adaptive shallow factorwise no-go v3

## Findings

No actionable `P0`, `P1`, `P2`, or `P3` finding was found in the frozen v3 package.

| Severity | Location | Claim | Failure or evidence | Counterexample/test | Impact | Repair |
|---|---|---|---|---|---|---|
| None | P4-v3 package | The v3 package repairs the P7-v2 dependency/self-description finding without changing the audited mathematical result. | `rho_p` and `E_p(m)` are now defined in the packet; the P1 manifest, P2 manifest, and P7-v2 report are externally hash-pinned; `DEPENDENCY_LOCK.md` identifies the exact theorem-bearing P1/P2 files. All local entries, external entries, nested manifest entries, and common-input pins checked below match. The reorganized theorem wording was re-audited and has exact semantic parity with the v2 theorem. | Fresh symbolic checks of the witness, survival/order-statistic edge, logarithmic constants, threshold comparison, Route-D comparison, adaptive corollary, and scope boundary; exact regression rerun: `6,757` checks, `PASS`. | The prior provenance-only `P3` is closed in this fresh immutable version. No mathematical verdict is inherited merely from P7-v2. | None. Preserve v3 as frozen; do not repair it in place. |

There is no decisive failure inside `LEM-C-ADAPTIVE-SHALLOW-FACTORWISE-NOGO-v3`. The first decisive open edge toward the mission target remains downstream: a decision procedure retaining exact joint closure, transition order, divisibility, positive reconstruction, exact valuations, distinctness, primitive return, synchronized `L=p`, or deeper/unbounded state is outside the killed subclass and requires a new bridge.

## Frozen inputs and identity checks

This was a source-read-only audit. Only this report was written; no P1, P2, P4, or prior P7 artifact was modified.

### P4-v3 package and direct external dependencies

The supplied P4-v3 manifest identity is exact:

| Artifact | Bytes | Verified SHA-256 |
|---|---:|---|
| P4-v3 `08_manifest/manifest.json` | — | `78f795244acc5d70d755ae8e409e9386a1270dce8ab8374f28c31b8ee8247144` |
| `00_input/DEPENDENCY_LOCK.md` | `1416` | `3c3fd6edb187bf299be7f9854a4c9f184caee9c30e6a88d0e28962ebe7367f51` |
| `03_output/OBLIGATION_PACKET.md` | `3176` | `c44ecd3d37a0f4439c40a79450dcfca4db53a9c9b8457b7ca404900c42154ce1` |
| `09_handoff/handoff.json` | `498` | `ac136531dd9ade29122b8e65c6006176c340daa92a9dc07971615e2ca1d773eb` |
| External P1 `manifest.json` | — | `398198026ff3bdcd4f700548d449f40f90448d98794bc05207ea8c70d40539f9` |
| External P2 `manifest.json` | — | `763bba99fcd747e74f53c92de86fa3930832734b45c3393e08c4bc79e574c340` |
| External P7-v2 `AUDIT_REPORT.md` | — | `3928337eb0b7f74d44bf52429efb4afb4165c24a40ef00a60017c56efdd7ecdf` |

The content of P4-v3 `manifest.sha256` equals the independently recomputed manifest digest. Every declared local byte size and hash matches, and every direct external dependency resolves under the canonical proof-program root with the declared hash.

### Nested manifest replay

Every local entry of the externally pinned P1 manifest matches:

| P1 entry | Bytes | Verified SHA-256 |
|---|---:|---|
| `01_contract/discovery_contract.md` | `1062` | `2c64a863c1c6bc3a62e08d6447335b65e2c54eb6ab3d3496a163733c60954b02` |
| `03_output/ADVERSARIAL_FALSIFIER_REPORT.md` | `8427` | `ac84d4b962769405036031cd3c7f157bc948254f5647caec99b444733f5e1239` |
| `03_output/DISCOVERY_PACKET.md` | `8210` | `c82999cb2da494ab0ad07dd3945a497ebc7d304772ca8f04fa2eca8d9a72bd12` |
| `05_tests/adaptive_shallow_survival_microcheck.py` | `1192` | `248a8a42346f3341ae30980c371f2ecadbf2e906e2890b09b8f7883d49fe8281` |
| `09_handoff/handoff.json` | `602` | `7f199fa58ccec7dfb777a2f0b69fafe015a7803ba8c4d9be6913aff92ac635fe` |

Every local entry of the externally pinned P2 manifest matches:

| P2 entry | Bytes | Verified SHA-256 |
|---|---:|---|
| `01_contract/COMMON_BRIEF-v1.md` (`superseded-before-output`) | `7440` | `c88d74f1c78744f3a1cc133b777b32a25cd4cbb31d877bc8361f13cf689981e8` |
| `01_contract/COMMON_BRIEF-v2.md` | `6631` | `cf521cdd795d310784e11fc117345f30beaa3920c69fcce7ad9bbb7153b8d148` |
| `01_contract/COMMON_INPUT_MANIFEST-v1.json` (`superseded-before-output`) | `2012` | `bd0e83b4191c7641e330603fda8c2dcd4a9450f3c76190685cf21a717e2dbf6a` |
| `01_contract/COMMON_INPUT_MANIFEST-v2.json` | `2179` | `5861b7650627e4e05a0c0646869dfbfee7ab0d2c835aed0a50cab0b6782370fa` |
| `03_output/MULTIDISCIPLINARY_META_SYNTHESIS.md` | `5920` | `4953723796133430a4482f9a6d91c78c4ab489e870a2fdc4ba008b1ee815aff6` |
| `03_output/memos/S01_THEOREM_DESIGNER.md` | `7775` | `ac365fb9e3c2b0dc4fc7c425be04804d29bff6ba865cb6805a0aad73e9092a16` |
| `03_output/memos/S02_CYCLE_ARITHMETIC.md` | `6793` | `7e999e334565157f095057a663d385e641765d1db957cdca7af3f1869be7b788` |
| `03_output/memos/S03_OBSTRUCTION_SPECIALIST.md` | `7550` | `b67688d7ffaedb0ce795e39385bd48fd64e9f8620be3f58202be44c9ae5dc7f8` |
| `03_output/memos/S04_DIOPHANTINE_APPROXIMATION.md` | `8587` | `0cee6aee7b40872637ad30173d4ef97995f9c02055aef39d3586e4b18a6a0f82` |
| `06_logs/brief_v1_supersession.md` | `543` | `35221158afb8cd5a560a76a5f5f68f70c0404c789a29ac04170d34bed6bf6497` |
| `09_handoff/handoff.json` | `576` | `e3e620408122823b7c12c585b62b5a5d5e86e07d954a19bcf6e2525d5e47d221` |
| `09_handoff/run_manifest.md` | `551` | `6868a2e2b58ab85baed178ab37203eebbc81020b41215581174ca9d35b3c85aa` |

All nine inputs pinned by `COMMON_INPUT_MANIFEST-v2.json` also match:

| Common input | Verified SHA-256 |
|---|---|
| `00_governance/ROADMAP.md` | `d45fd3e45e4e6b04e400b65529de27f5a3777f93cca382a48242d74393061ce9` |
| `00_governance/RUN_PROTOCOL.md` | `bb0c32777664187e4e65583b1d054a0671753d92a0bcb1eb71848906586aafa0` |
| `00_governance/ARTIFACT_ROUTING.md` | `99a678bf1150328a8bae251a9146630dba7661555f962e2b4a889cb472bf95b8` |
| `00_governance/PROJECT_TREE.md` | `35392e2e253d194dd1a85688f456b7abbe695f1d320ead5b901497886ee5c262` |
| Defensible mathematical findings report | `bae4b3670f16f355a8d29f58f79da8a8d5da7d3286f4ba53d7f7ebc68c6b48ca` |
| W2 discovery result | `42e418ea156def89bc928481487678e45adad27ce19583d74c160c4cb8fd79b7` |
| Independent W2 audit | `2c00d81cd94c33583dd0b29219b9df1af7ed69ee92de8884262316b446a99da2` |
| W2 readiness assessment | `5500e78716e51880e1300d1480c8df25c061cfe3fa146d43cef1cbe967140dc7` |
| Predecessor Route-D claim ledger | `1a6723d4d662b78e8f58024e5e0791d96a84027f9930497aed9353bcd77e63fd` |

### Audited-v2 identity used for parity

The externally pinned P7-v2 report matches the supplied `3928337e...` digest. Its own manifest entries match, including handoff SHA-256 `99f7a1546743fb3feed6a70ad96e985894af90e8c825e6ac7633c41991ce39d4`; that P7 manifest has SHA-256 `026dc4f426b4127f52cf44ff1de49b699dbe1ba6fc239fe093886c323a51d0e9`.

The exact v2 source identified inside the pinned report was read only for theorem parity. Its identities match the audit record:

| V2 source artifact | Verified SHA-256 |
|---|---|
| P4-v2 `manifest.json` | `3ee2d43ec618fd6aafcc7a5828241720c95584425758d61996bd40d61837652f` |
| P4-v2 `OBLIGATION_PACKET.md` | `8e4e2ca16bce58f34e1abe76153c95edc9e65861dbcc039b3fa458f7a0615c6d` |
| P4-v2 `handoff.json` | `94afab0c08f7326064e0ae4afbe61a9a17fdb03187ff1e1456f7179562834ae8` |
| P4-v2 `open_obligations.md` | `f9fe1cae1f930abbafea2eaa2e6ee84e407eeeeee2e2eef227b747504b58e9f0` |

Thus the v3 dependency chain is replayable and the comparison target is the same byte-identified theorem that P7-v2 audited.

## Theorem wording and semantic-parity audit

The wording did change: v3 converts the v2 key-value ledger into a self-contained ordered theorem, defines the two previously imported Route-D symbols, expands the pointwise/adaptive consequence, and states the forbidden implications in prose. The theorem was therefore re-audited from its v3 wording.

No mathematical strengthening or weakening was found:

- domain and map remain positive odd integers under terminalized `S_ODD(u)=(3u+1)/2^v2(3u+1)`, with `1` excluded from a nonterminal cycle;
- quantifier order remains `forall L>=1`, then every `p>=1` satisfying the same depth inequality, then every nonempty `D subset {0,...,L}` containing `L`, and finally every `d in D`;
- `H=2^(L+1)`, `m=H-1`, `C_{m,d}`, `c_{m,d}(r)`, `Q_{m,d}(p)`, and `alpha_p` are unchanged;
- v3's pointwise “explicit non-exclusion witness minimum at every qualifying `(p,L)`” is the direct pointwise form already proved and audited in v2; the adaptive-subsequence sentence is the same schedule-level corollary;
- `rho_p=2^alpha_p/3^p` and `E_p(m)=product_{0<=r<p}(1+1/(3(m+2r)))` exactly match `COMMON_BRIEF-v2.md` and the definitions reconstructed in P7-v2;
- the necessary depth condition and its `L>=log_2 log p-O(1)` interpretation retain the same direction and method-subclass qualifier;
- v3 preserves, and makes more explicit, that joint closure/order/divisibility/return predicates, synchronized `L=p`, deeper or unbounded state, E3P, E3A, first descent, and the raw root are outside scope.

## Normalized theorem and map convention

Let

```text
S_ODD(u)=(3u+1)/2^v2(3u+1)
```

act on positive odd integers, with `1` terminal and excluded from nonterminal cycles. For odd `m>=1`, set

```text
C_{m,0}={odd y>=m},
C_{m,d}={odd y>=m : S_ODD^i(y)>=m for 1<=i<=d}  (d>=1),
```

enumerate each set increasingly as `c_{m,d}(r)`, and define

```text
Q_{m,d}(p)=product_{0<=r<p}(3+1/c_{m,d}(r)),
alpha_p=min{a in Z:2^a>3^p},
rho_p=2^alpha_p/3^p,
E_p(m)=product_{0<=r<p}(1+1/(3(m+2r))).
```

For every integer `L>=1`, integer `p>=1` satisfying

```text
H=2^(L+1)<=ln(p+1)/(4 ln 2),
```

and nonempty `D subset {0,...,L}` with `L in D`, put `m=H-1`. Then for every `d in D`,

```text
m in C_{m,d},
2^alpha_p<Q_{m,d}(p),
rho_p<E_p(m).
```

Under the explicit exhaustion assumption, `m` is therefore a non-exclusion witness candidate minimum for any decision rule using only the displayed Route-D envelope and the finite family of independently sorted survival products through maximum depth `L`; it is not proved to be a non-cycle.

## Claim and dependency ledger

| ID | Exact audited edge | Assessment |
|---|---|---|
| V3-C1 | For `z_r=H(r+1)-1`, `S_ODD^i(z_r)=3^i 2^(L+1-i)(r+1)-1>=z_r` for `0<=i<=L`, and the next valuation is exactly one for `i<L`. | `valid-local-result` |
| V3-C2 | Every `z_r` lies in every `C_{m,d}` with `d<=L`; hence `c_{m,d}(r)<=z_r<H(r+1)`. | `valid-local-result` |
| V3-C3 | The order-statistic bound and exact logarithmic inequalities imply `Q_{m,d}(p)>2*3^p>2^alpha_p`. | `valid-local-result` |
| V3-C4 | `m+2r<H(r+1)` implies `E_p(m)>2>rho_p`. | `valid-local-result` |
| V3-C5 | For every qualifying `(p,L)` and every allowed `D`, the same `m` passes all displayed independent factorwise tests; the pointwise and adaptive-subsequence no-go follow under the exhaustion assumption. | `valid-local-result` |
| V3-C6 | Avoiding this obstruction within the stated subclass requires `2^L>ln(p+1)/(8 ln 2)`, equivalently a necessary `L>=log_2 log p-O(1)` scale. | `valid-local-result` |
| V3-C7 | The theorem excludes a real cycle, proves `E3P-ALL-UNBOUNDED-PERIODS-v1`, handles E3A, proves first descent, or proves the raw Collatz root. | `incomplete`; none of these stronger claims follows. |

Logical dependencies for V3-C1 through V3-C6 are elementary integer identities, order statistics on explicit integer witnesses, the harmonic lower bound, the stated logarithmic inequality, and unique factorization. P1/P2 provide provenance and route semantics; the prior P7-v2 report provides comparison evidence, not a premise from which the v3 verdict is copied.

## Fresh symbolic checks

For

```text
y_i=3^i 2^(L+1-i)(r+1)-1,
```

and `0<=i<L`,

```text
3y_i+1=2(3^(i+1)2^(L-i)(r+1)-1).
```

The parenthesized factor is odd because `L-i>=1`; therefore the valuation is exactly one and `S_ODD(y_i)=y_{i+1}`. Also `(3/2)^i>=1`, so `y_i>=z_r>=m`. The distinct witnesses `z_0,...,z_r` all lie in `C_{m,d}` below or at `z_r`, which proves `c_{m,d}(r)<=z_r`; no representative-to-class lift is used.

Since `L>=1`, `H>=4`, and `x=1/(3H(r+1))` lies in `[0,1/12]`, the stated inequality `ln(1+x)>=3x/4` applies. Thus

```text
ln(Q_{m,d}(p)/3^p)
 > sum_{r<p} ln(1+1/(3H(r+1)))
 >= (1/(4H)) sum_{k=1}^p 1/k
 >= ln(p+1)/(4H)
 >= ln 2.
```

Hence `Q_{m,d}(p)>2*3^p`. Because `3^p` is not a power of two, minimality of `alpha_p` gives `2^alpha_p<2*3^p`.

For the Route-D line,

```text
H(r+1)-(m+2r)=r(H-2)+1>0.
```

Termwise comparison with the same harmonic product gives `E_p(m)>2`; the preceding threshold comparison gives `rho_p<2`; hence `rho_p<E_p(m)`. The depth hypothesis is exactly `p+1>=2^(4H)`, so the first boundary pair remains `(L,p,m)=(1,65535,3)`. Negating the obstruction inequality gives the advertised necessary depth condition with the correct strict direction.

## Model-lifting and scope assessment

- Every witness is an explicit positive odd integer and every transition is evaluated under the exact odd-only map. No finite quotient, minimum representative, probabilistic model, or selected residue lift is promoted to all integers.
- The witness states stay at least `m>=3`; terminalization at `1` is irrelevant to the proof.
- For fixed `(p,L)`, the same `m=z_0` survives every required depth. The sorted factors can come from different starts, exactly as permitted by the independently factorized relaxation; they are not claimed to be one orbit or one cycle.
- Passing the displayed necessary envelopes is a non-exclusion witness for the relaxation, not a sufficient cycle construction and not an exclusion of a real cycle.
- The exhaustion assumption is essential. Exact closure `2^A-3^p`, `d|B`, ordered transitions, positive reconstruction, exact valuations, distinctness, primitive return, synchronized `L=p`, and deeper/unbounded state are not covered.
- The pointwise theorem may be applied to an adaptive schedule only on periods for which its inequality holds. It cannot be extended to all adaptive schedules, and it does not touch synchronized `L=p`.

## Computation and formalization assessment

The pinned P1 regression script was inspected and rerun under Python 3. It returned

```text
{'status': 'PASS', 'exact_checks': 6757, 'role': 'regression-only'}
```

It checks sample Mersenne-prefix identities and an exact rational factor inequality. It does not prove the universal theorem, and v3 correctly labels bounded computation as regression only. The universal result is symbolic; no LP, graph, SAT/SMT, interval, exhaustive-search, solver, or proof-assistant certificate is claimed or required. Accordingly, neither `verified-finite-computation` nor `machine-checked-stated-theorem` is assigned to the theorem.

## Strongest surviving result and verdict

Under the displayed integer quantifiers, exact terminalized `S_ODD` map, and the explicit exhaustion assumption on the decision rule, v3 establishes an explicit non-exclusion witness candidate minimum for every qualifying `(p,L)` and every finite multiscale set `D`. It rules out the shallow adaptive independently factorized Route-D-plus-survival method subclass and yields the necessary depth-growth condition `L>=log_2 log p-O(1)` for that subclass only; the witness is not proved to be a non-cycle.

**Verdict: `valid-local-result`.**

This verdict is based on a fresh v3 statement, identity, dependency, lifting, and scope audit. It is not inherited from P7-v2. V3 does not establish `E3P-ALL-UNBOUNDED-PERIODS-v1`, exclude any real cycle, address the aperiodic escape branch, prove first descent, or prove the raw Collatz conjecture. Those stronger claims remain `incomplete`.

## Proof flags and confidence limits

The v3 handoff flags are correctly calibrated:

```text
proof_candidate: none
root_claim_changed: false
```

The package is a frozen symbolic candidate whose strongest audited status is a local method-class theorem. Hash agreement authenticates the bytes inspected, not mathematical truth. This audit did not perform external literature refresh, proof-assistant formalization, or human-independent expert review. Shared base-model/training correlation remains a confidence limitation. None of those limits widens the theorem's scope.

## Readiness handoff and minimal next action

`READY_FOR_SEALING_AS_P7_VALID_LOCAL_RESULT`: this report may be sealed as the independent P7 evidence for `LEM-C-ADAPTIVE-SHALLOW-FACTORWISE-NOGO-v3`. The prior P7-v2 provenance finding is repaired, the theorem has semantic parity with the audited v2 result, and no current package finding remains.

`NOT_READY_FOR_E3P_OR_ROOT_PROMOTION`: keep `E3P-ALL-UNBOUNDED-PERIODS-v1`, synchronized `L=p`, first descent, E3A, and the raw root open. Any positive continuation must define and justify a new exact joint closure/order/divisibility predicate or another mechanism outside the killed independently factorized subclass; further shallow factorwise testing is not such a bridge.
