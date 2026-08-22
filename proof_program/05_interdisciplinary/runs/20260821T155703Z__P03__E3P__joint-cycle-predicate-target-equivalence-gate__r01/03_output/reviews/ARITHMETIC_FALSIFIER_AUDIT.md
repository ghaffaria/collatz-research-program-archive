# P3 arithmetic/model falsifier audit

```text
review_id: P3-JOINT-CYCLE-GATE-v1-20260821T155703Z
role: arithmetic/model falsifier
recommendation: KILL-CANDIDATES
selection: none
peer_review_outputs_seen: false
```

## Answer-first findings

| Severity | Location | Claim | Exact failure or evidence | Impact | Disposition |
|---|---|---|---|---|---|
| `P0` | Candidate A, `A-EMPTY` | `OJS-BCR(p)` is empty for every `p>=2`. | At `p=2`, `27 -> 41 -> 31`; the depth-two continuations are `27->41->31`, `41->31->47`, and `31->47->71`. Thus `(27,41)` satisfies every displayed clause, including `27<=31<41`, but is not a return. | The proposed all-`p` elimination theorem is refuted exactly. | `kill`; verdict `refuted`. |
| `P0` | Candidate B, `OBL-B-CROSSING-RESIDUE` to `THM-B-VC3-EMPTY` | The named crossing bridge would exclude every `VC3` witness. | The bridge concludes “descent/early repeat **or** residue mismatch.” But `VC3` permits `z_p=z_i` for `1<=i<p`: only `z_0,...,z_{p-1}` are required pairwise distinct. Hence the early-repeat branch is compatible with the predicate. Excluding that branch requires excluding a positive nonterminal tail cycle, i.e. importing the periodic target again. | The named theorem does not imply the candidate theorem as stated and is not a sufficient single P4 obligation. | `kill`; verdict `incomplete` / `new-bridge-required`. |
| `P1` | Candidate B, clause 6 | Return modulo `3` supplies a substantive closure mechanism. | From the last exact transition, `z_p = 2^{-b_{p-1}} (mod 3)`. Therefore `z_p=m (mod 3)` is only the parity condition `b_{p-1}` even when `m=1 (mod 3)`, and odd when `m=2 (mod 3)`. Equivalently, `R=B_p-(2^{A_p}-3^p)m=0 (mod 3)` retains only one bit of the final valuation. | The residue fragment is exact but too shallow to demonstrate a materially simpler all-period elimination mechanism. | `kill` as frozen; strongest status `valid local definition with open target-level bridge`. |
| `P1` | Candidate C, two-block delayed-descent lemma | The open lemma is materially simpler than E3P and promotion-ready. | Its exact necessary consequence is: whenever a primitive minimum-preserving prefix has `2^{A_p}>3^p`, its first descent time must be at most `2p`. This is a new universal first-descent bound over arbitrary starts and unbounded `p`; no symbolic mechanism is supplied, and the memo explicitly leaves landing-family control open. A bounded negative search cannot establish this advantage. | Definition-level relaxation is real, but the promotion gate requiring a demonstrated smaller all-`p` mechanism is not met. | `kill` as frozen; verdict `conditional-result` only if the delayed-descent lemma is assumed. |

## Definition and arithmetic lock

The audited map is the terminalized odd-only map

```text
S_ODD(u)=(3u+1)/2^v2(3u+1)
```

on positive odd integers; `1` is terminal and is not continued as a nonterminal cycle. For an exact segment,

```text
A_s=sum_{i<s} a_i,
B_s=sum_{j<s} 3^(s-1-j)2^A_j,
2^A_s y_s=3^s y_0+B_s.
```

At a period-`p` return, `d=2^A_p-3^p>0` and `d y_0=B_p`. All three coverage maps are valid forward projections of a primitive minimum-normalized cycle. None supplies a reverse decoder. A nonterminal fixed point is impossible: `(2^a-3)m=1` forces `a=2,m=1`, which is terminal; hence restricting A/C coverage to `p>=2` loses no target cycle.

Terminal semantics are sound in the displayed witnesses: all required states are at least `m>=3`. No candidate uses a residue representative for all lifts, and all keep a single start through the claimed window.

## Independent exact replay

1. Candidate A's falsifier replays as shown above. Its valuations are `(1,2)`, so `A=3` and `2^A-3^2=-1`; dropping positive denominator/return arithmetic is exactly what admits it.
2. For Route E at `(p,m)=(17,31)`, the first 17 survivors replay as

   ```text
   [31,41,47,55,63,71,73,83,91,95,97,103,107,109,111,121,125]
   ```

   and

   ```text
   Q=1672197902455275520/11967229791,
   Q-2^27=65983509453340672/11967229791>0.
   ```

   The actual endpoint is `S_ODD^17(31)=251`, not in the bottom cell `[31,47)`. Thus A's strict Route-E rejection is correct but does not rescue its false emptiness theorem.
3. For `(17,27)`, the Route-E survivors and fraction replay exactly:

   ```text
   [27,31,41,47,55,63,71,73,83,91,95,97,103,107,109,111,121]
   Q=45585182181294080000/323115204357,
   Q-2^27=2217393570241839104/323115204357>0.
   ```

   The actual valuation word has sum `A_17=23`, so `d=2^23-3^17=-120751555`; its endpoint is `445`, and B's `R mod 3=2`. Hence the B/C strictness examples are correct finite witnesses.
4. Candidate C's identity also replays: for `(p,m)=(17,27)`, `B=246146159` and

   ```text
   B-dm = 3506438144 = 2^23(445-27).
   ```

5. Exact regression over every odd `3<=m<2,000,000`, following the real orbit until first descent/repeat or 240 odd steps, found no supercritical prefix `2^A_s>3^s` before descent/repeat. Consequently it found no B crossing-residue or C two-block falsifier in that range. This is `verified-finite-computation` only for the stated bounded falsification scan; it supplies no universal support.

The Mersenne rising prefixes have valuation word all `1`, so `A_p=p` and fail `d>0`; this correctly rejects the shallow witness family itself. It does not control a variable landing prelude, which remains open for B/C. The accepted shallow independent-factorwise no-go therefore neither directly refutes nor validates these joint predicates.

## Candidate gate matrix

| Gate | A | B | C |
|---|---|---|---|
| Total definition / quantifier order | pass | pass, but bridge quantifiers/conclusion do not close the predicate | pass |
| Every real target cycle maps to witness | pass | pass | pass |
| At least three joint fields retained | pass | pass | pass |
| Strict strengthening over Route D/E | exact finite witness passes | exact finite witness passes | exact finite witness passes |
| Exact-cycle data genuinely discarded | pass | pass: exact return/divisibility discarded | pass: zero defect/return/repetition discarded |
| Emptiness non-target-equivalent by definition | yes, but false | yes by syntax; extensional/bridge burden open | yes by syntax; stronger descent theorem open |
| Concrete materially simpler all-`p` elimination theorem | refuted | fail: early-repeat branch imports the target | fail: stated bound, no elimination mechanism |
| Mersenne / landing / lift / terminal tests | Mersenne not decisive; exact falsifier kills | pure Mersenne rejected; landing open; lift/terminal sound | pure Mersenne rejected; landing open; lift/terminal sound |
| Fixed-`p` versus uniform `p` | false uniform theorem; only filters remain | syntactically all-`p`, substantively unclosed | syntactically all-`p`, substantively unproved |
| Promotion gate | fail | fail | fail |

## Strongest supported classification and recommendation

- **A:** a valid joint necessary filter and exact strictness example survive, but `A-EMPTY` is `refuted`. `kill`.
- **B:** cycle-to-witness coverage, modular identity, and finite strictness are valid local results. The candidate theorem is `incomplete`; its named bridge neither eliminates endpoint early repeats nor demonstrates smaller structure than the periodic target. `kill`.
- **C:** coverage, the affine defect identity, `R_C subset K_p`, and finite strictness survive. Emptiness is only a `conditional-result` under an unproved universal two-block first-descent lemma. No promotion-grade mechanism is present. `kill`.

Final recommendation: **`KILL-CANDIDATES` / select none**. Preserve `E3P-ALL-UNBOUNDED-PERIODS-v1`, `E3A-FIXED-POSITIVE-APERIODIC-ESCAPE-v1`, and the raw Collatz root as `OPEN`. No P4, synthesis, manifest, or handoff is authorized by this audit.

## Independence and limits

I read the complete P3 brief, its input manifest, every file admitted by the pinned P1 manifest, and the pinned accepted shallow-no-go report. I did not inspect any peer P3 review output and did not communicate with another reviewer. Exact computation was used only for replay and bounded falsification. Absence of a bounded falsifier and agreement among agents have no proof force.
