# Independent proof audit — adaptive shallow factorwise no-go v2

## Findings

No `P0`, `P1`, or `P2` mathematical finding was found in the frozen local theorem. The first issue is provenance-only:

| Severity | Location | Claim | Failure or evidence | Counterexample/test | Impact | Repair |
|---|---|---|---|---|---|---|
| `P3` | `OBLIGATION_PACKET.md`, `dependencies_and_hashes`, conclusion, and Route-D paragraph; P4 `manifest.json` | The frozen packet is self-contained and its final manifest records the dependencies needed for `rho_p<E_p(m)`. | The packet uses `rho_p` and `E_p(m)` without defining them, calls the envelope “displayed” although it is not displayed there, and says P1 identities will be recorded in the final manifest; the P4 manifest records only its three local files and no external input identities. The definitions are recoverable from the hash-verified `COMMON_BRIEF-v2.md`. | Recompute with `rho_p=2^alpha_p/3^p` and `E_p(m)=product_{0<=r<p}(1+1/(3(m+2r)))`; the Route-D inequality is valid. | No logical edge fails, but the frozen P4 package is not independently self-describing or dependency-complete. | `local-fix`: do not alter this frozen source; in any future immutable version, define both symbols and pin the P1/P2 input paths and hashes explicitly. |

There is therefore no earliest decisive failure inside `LEM-C-ADAPTIVE-SHALLOW-FACTORWISE-NOGO-v2`. The earliest decisive open edge toward the mission target occurs only after the local theorem: a decision procedure that retains exact joint closure, transition order, divisibility, primitive return, or synchronized depth `L=p` is outside the killed subclass and still requires a new bridge.

## Frozen inputs and identity checks

Read-only audit. No source artifact was edited.

| Input | Verified SHA-256 |
|---|---|
| P4 `manifest.json` | `3ee2d43ec618fd6aafcc7a5828241720c95584425758d61996bd40d61837652f` |
| P4 `OBLIGATION_PACKET.md` | `8e4e2ca16bce58f34e1abe76153c95edc9e65861dbcc039b3fa458f7a0615c6d` |
| P1 `manifest.json` | `398198026ff3bdcd4f700548d449f40f90448d98794bc05207ea8c70d40539f9` |
| P1 `DISCOVERY_PACKET.md` | `c82999cb2da494ab0ad07dd3945a497ebc7d304772ca8f04fa2eca8d9a72bd12` |
| P1 `ADVERSARIAL_FALSIFIER_REPORT.md` | `ac84d4b962769405036031cd3c7f157bc948254f5647caec99b444733f5e1239` |
| P1 exact microcheck | `248a8a42346f3341ae30980c371f2ecadbf2e906e2890b09b8f7883d49fe8281` |
| P2 `manifest.json` | `763bba99fcd747e74f53c92de86fa3930832734b45c3393e08c4bc79e574c340` |
| `COMMON_BRIEF-v2.md` | `cf521cdd795d310784e11fc117345f30beaa3920c69fcce7ad9bbb7153b8d148` |
| `COMMON_INPUT_MANIFEST-v2.json` | `5861b7650627e4e05a0c0646869dfbfee7ab0d2c835aed0a50cab0b6782370fa` |
| P2 meta-synthesis | `4953723796133430a4482f9a6d91c78c4ab489e870a2fdc4ba008b1ee815aff6` |
| S01 / S02 / S03 / S04 sealed memos | `ac365fb9e3c2b0dc4fc7c425be04804d29bff6ba865cb6805a0aad73e9092a16` / `7e999e334565157f095057a663d385e641765d1db957cdca7af3f1869be7b788` / `b67688d7ffaedb0ce795e39385bd48fd64e9f8620be3f58202be44c9ae5dc7f8` / `0cee6aee7b40872637ad30173d4ef97995f9c02055aef39d3586e4b18a6a0f82` |

Every file entry and byte size in the P1, P2, and P4 manifests matched. All nine paths in `COMMON_INPUT_MANIFEST-v2.json` also matched their pinned hashes. The Route-E substrate was checked in the pinned defensible-findings report (`bae4b3670f16f355a8d29f58f79da8a8d5da7d3286f4ba53d7f7ebc68c6b48ca`), raw discovery result (`42e418ea156def89bc928481487678e45adad27ce19583d74c160c4cb8fd79b7`), independent audit (`2c00d81cd94c33583dd0b29219b9df1af7ed69ee92de8884262316b446a99da2`), readiness assessment (`5500e78716e51880e1300d1480c8df25c061cfe3fa146d43cef1cbe967140dc7`), and predecessor Route-D claim ledger (`1a6723d4d662b78e8f58024e5e0791d96a84027f9930497aed9353bcd77e63fd`).

## Normalized theorem and map convention

`S_ODD(u)=(3u+1)/2^v2(3u+1)` acts on positive odd integers, with `1` terminal for the nonterminal-cycle program.

For every integer `L>=1`, every integer `p>=1` satisfying

```text
H=2^(L+1) <= ln(p+1)/(4 ln 2),
```

and every nonempty `D subset {0,...,L}` with `L in D`, set `m=H-1`. For `d>=1`, let

```text
C_{m,d}={odd y>=m : S_ODD^i(y)>=m for 1<=i<=d},
```

use the vacuous zero-step convention `C_{m,0}={odd y>=m}`, enumerate it increasingly by `c_{m,d}(r)`, and set

```text
Q_{m,d}(p)=product_{0<=r<p}(3+1/c_{m,d}(r)),
alpha_p=min{a in Z:2^a>3^p}.
```

Then, for every `d in D`, the same integer `m` lies in `C_{m,d}` and

```text
2^alpha_p < Q_{m,d}(p).
```

With the imported Route-D definitions

```text
rho_p=2^alpha_p/3^p,
E_p(m)=product_{0<=r<p}(1+1/(3(m+2r))),
```

the same witness also satisfies `rho_p<E_p(m)`.

## Claim and dependency ledger

| ID | Exact audited edge | Assessment |
|---|---|---|
| C1 | `z_r=H(r+1)-1` has `S_ODD^i(z_r)=3^i 2^(L+1-i)(r+1)-1` for `0<=i<=L`, with exact valuation one for `i<L`. | `valid-local-result` |
| C2 | `z_r in C_{m,d}` for every `d<=L`, so `c_{m,d}(r)<=z_r<H(r+1)`. | `valid-local-result` |
| C3 | The product lower bound implies `Q_{m,d}(p)>2*3^p>2^alpha_p`. | `valid-local-result` |
| C4 | `m+2r<H(r+1)` implies `E_p(m)>2>rho_p`. | `valid-local-result` |
| C5 | Any exclusion decision exhausted by the stated Route-D envelope and finitely many independently sorted survival products of maximum depth `L` has a false-positive minimum whenever the depth inequality holds. | `valid-local-result` |
| C6 | The local no-go excludes all positive cycles, proves `E3P-ALL-UNBOUNDED-PERIODS-v1`, proves first descent, or proves the raw Collatz root. | `incomplete` |
| C7 | The P2 synthesis itself is a proof of its portfolio conclusions. | `not-a-formal-claim`; its exact underlying claims retain their individual local, conditional, or open status. |

## Exact symbolic checks

### Map, survival, and order statistics

For `0<=i<L`, writing

```text
y_i=3^i 2^(L+1-i)(r+1)-1
```

gives

```text
3y_i+1=2(3^(i+1)2^(L-i)(r+1)-1),
```

whose parenthesized factor is odd. Thus the valuation is exactly one and the next odd-only state is `y_{i+1}`. Moreover `(3/2)^i>=1`, so `y_i>=z_r>=m`. The progression is strictly increasing in `r`; hence its first `r+1` members witness `c_{m,d}(r)<=z_r`. This also proves the required order statistics are total without a finite scan.

### Logarithmic constants and threshold

Because `H>=4`, `x=1/(3H(r+1))` lies in `[0,1/12]`. On the larger interval `[0,1/3]`,

```text
ln(1+x)>=3x/4
```

follows from the nonnegative derivative of `ln(1+x)-3x/4`. Therefore

```text
ln(Q_{m,d}(p)/3^p)
 > sum_{k=1}^p ln(1+1/(3Hk))
 >= (1/(4H)) sum_{k=1}^p 1/k
 >= ln(p+1)/(4H)
 >= ln 2.
```

The first inequality is strict because `c_{m,d}(r)<H(r+1)`. Hence `Q_{m,d}(p)>2*3^p`. Unique factorization gives that `3^p` is not a power of two, so the least threshold integer obeys `2^alpha_p<2*3^p`.

The depth hypothesis is exactly equivalent to

```text
p+1 >= 2^(4H).
```

Thus the advertised boundary `(L,p,m)=(1,65535,3)` is correct. Avoiding the obstruction eventually requires

```text
2^L > ln(p+1)/(8 ln 2),
```

which is precisely a necessary `L>=log_2 log p-O(1)` growth condition for this subclass, not a sufficient condition for exclusion.

### Route-D line

For every `r>=0`,

```text
H(r+1)-(m+2r)=r(H-2)+1>0.
```

The preceding logarithmic argument therefore gives `E_p(m)>2`. Since `2^alpha_p<2*3^p`, `rho_p<2`, and consequently `rho_p<E_p(m)`. The witness also has `m=H-1 congruent to 3 mod 4`, so it is not removed by the minimum congruence retained in the frozen Route-D substrate.

## Model lifting and semantic boundaries

- **All lifts:** every `z_r` is an explicit positive odd integer and every claimed transition is evaluated under the exact map. No minimum residue representative, quotient edge, or selected lift stands for an entire residue class.
- **Terminalization:** `m>=3` and every displayed state is at least its own start, hence at least `3`. No state reaches `1`; totalizing the map at `1` cannot affect the argument.
- **One object:** for each fixed `(p,L)`, the same `m=z_0` survives every `d<=L`. The factors in each sorted product may come from different actual survivor starts; that is exactly the independently factorized relaxation being attacked. They are not asserted to be the ordered states of one orbit or cycle.
- **Necessary versus sufficient:** passing `rho_p<=E_p(m)`, survival membership, and the `Q` thresholds is only a false positive of necessary envelopes. It neither constructs nor excludes a real cycle.
- **Architectural scope:** C5 applies only when the complete exclusion decision contains no additional joint predicate beyond the displayed Route-D envelope and the finite family of independently sorted actual-integer products. Exact closure `2^A-3^p`, ordered transitions, `d|B`, positivity of reconstructed states, exact valuations, distinctness, primitive return, and a synchronized or deeper rule are expressly outside the theorem.

The theorem is pointwise in `(p,L)`, so it applies to an adaptive schedule `L=L(p)` on every infinite subsequence for which the inequality holds. It does not apply to synchronized `L=p`, unbounded-state mechanisms, or arbitrary Route-E extensions.

## P2 synthesis scope audit

No material synthesis overstatement was found. The sealed memos all use brief v2, declare `peer_reports_seen:false`, and match the hashes quoted by the synthesis. The synthesis:

- preserves S01's minority proposal without promoting its unproved joint-deficit target;
- retains S02's ordered word/permutation arithmetic as local semantic substrate rather than an all-period result;
- keeps S03's fixed-depth, least-lift, and factorwise no-go within its stated subclass and does not extend it to synchronized `L=p` or joint closure-aware mechanisms;
- keeps S04's phase-gap minimum bound conditional on source-verified effective constants and does not turn a growing bound on `m(p)` into a bound on `p`;
- leaves both `E3P-ALL-UNBOUNDED-PERIODS-v1` and the out-of-scope aperiodic branch open.

Its “independent agreement” language is accompanied by an explicit shared-model/training limitation and is not used as mathematical verification.

## Computation and formalization assessment

The P1 exact microcheck was rerun and produced `6,757` exact assertions with no assertion failure over its stated finite regression scope. It checks sample Mersenne identities and a rational factor inequality only. The universal result rests on the symbolic derivation above, not on this bounded run. No solver certificate, exhaustive all-parameter computation, or proof-assistant artifact is claimed or needed; no `verified-finite-computation` verdict is assigned to the universal theorem.

## Strongest surviving result and verdict

Under the displayed integer quantifiers, exact `S_ODD` map, and the exhaustion assumption on the decision rule, the packet establishes an explicit false-positive witness for every qualifying `(p,L)` and every finite multiscale set `D`. It kills the shallow adaptive independently factorized Route-D-plus-survival subclass and yields the necessary depth-growth condition `L>=log_2 log p-O(1)` for that subclass only.

**Verdict: `valid-local-result`.**

It does not establish `E3P-ALL-UNBOUNDED-PERIODS-v1`, exclude a real cycle, address the aperiodic escape branch, prove first descent, or prove the raw Collatz conjecture. Those stronger claims remain `incomplete`.

## Independence and confidence limits

This was a fresh audit with no desired verdict supplied. It checked the frozen P4 claim against P1, all four raw P2 memos, the P2 synthesis, brief v2, and the pinned predecessor Route-D/Route-E artifacts. It was not blind to the author-side falsifier because that report was a required input. No specialist was contacted and no source was repaired.

Operational separation does not remove shared base-model/training correlation. Hash agreement authenticates the bytes inspected, not their truth. No human-independent expert review, proof-assistant formalization, or external literature refresh was performed. The conditional Diophantine source claims in the P2 memos were checked only for synthesis scope, not independently source-certified.

## Minimal next action

Seal this report as the independent P7 evidence for the `valid-local-result` method-subclass no-go, while leaving `E3P-ALL`, first descent, and the root open. Do not repair the frozen P4 packet in place. If dependency-complete packaging is required, create a fresh immutable version that explicitly defines `rho_p` and `E_p`, pins the P1/P2 inputs, and changes no theorem scope. Any positive continuation must state a new exact joint closure/order/divisibility predicate; further shallow factorwise testing is not a bridge to E3P.
