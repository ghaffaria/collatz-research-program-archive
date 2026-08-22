# Candidate C — Two-block positive-defect reconstruction relaxation

```text
candidate_id: C-RR-TWO-BLOCK-POSITIVE-DEFECT-v1
brief_id: CB-JOINT-CYCLE-PREDICATE-v1-20260821T154353Z
role: sealed P1 Candidate C theorem designer
peer_reports_seen:false
author_side_decision: pursue (P3 comparison only; no P4 authorization)
```

## Formal statement

Let `R_C(p,m)` be the following finite witness predicate. The proposed candidate theorem is

```text
THM-C-RR-v1: for every integer p>=2 and every odd integer m>=3, not R_C(p,m).
```

### Variables and ordered quantifiers

For every `p in Z`, `p>=2`, and every odd `m>=3`, `R_C(p,m)` means that there exist, in orbit order,

```text
(y_0,...,y_{2p}) in (positive odd integers)^(2p+1),
(a_0,...,a_{2p-1}) in (positive integers)^(2p),
```

such that all clauses below hold.

### Witness definition

1. `y_0=m` and, for every `0<=i<2p`,

   ```text
   a_i=v2(3y_i+1),             3y_i+1=2^a_i y_{i+1}.
   ```

   Thus this is one actual ordered `S_ODD` segment, not independently chosen survivor points.
2. `y_i>=m` for `0<=i<=2p`; `y_i>m` for `1<=i<p`; and `y_0,...,y_{p-1}` are pairwise distinct.
3. The ordered word `(a_0,...,a_{p-1})` is primitive (not a proper power).
4. With

   ```text
   A_s=sum_{0<=i<s}a_i,
   B=sum_{j=0}^{p-1}3^(p-1-j)2^A_j,
   A=A_p,                       d=2^A-3^p,
   ```

   require only `d>0`.

The exact affine identity gives

```text
2^A y_p=3^p m+B,
Delta:=B-dm=2^A(y_p-m)>=0.
```

An exact cycle has `Delta=0`. The relaxation deliberately permits `Delta>0`; it does **not** require `y_p=m`, `d|B`, `m=B/d`, or repetition of the first block in the second block.

## Cycle-to-predicate coverage map

Given any positive nonterminal primitive minimum-normalized period-`p` cycle, set `m` to its unique minimum, list its ordered states and exact valuations twice, and take the first `2p` transitions. Distinctness, minimum normalization, exact transitions, synchronized depth `L=p`, and `d>0` all follow. A proper-power valuation word would force a shorter return, contrary to primitive period. Hence every target cycle maps to `R_C(p,m)`.

Coverage is a trivial forward projection once the full cycle is supplied; decoding an `R_C` witness back to a cycle is neither required nor available.

## Preserved and discarded information

Preserved jointly: one starting integer; transition order; exact valuation word and partial sums; positive ordered reconstruction; common membership in one real orbit segment; pairwise distinct first-block sources; minimum normalization; primitive word; the sign `2^A>3^p`; and synchronized depth `L=p` through an endpoint-complete `2p` window.

Discarded: zero return defect `Delta=0`, closure `y_p=m`, divisibility `d|B`, integral reconstruction `m=B/d`, periodic repetition, and primitive return itself. Thus the predicate is necessary, not sufficient, for a cycle.

## Strict advantage over Route D/E

Every `R_C(p,m)` witness lies in Route E's `K_p`: `m in C_{m,p}`; the first `p` sources are distinct members of `C_{m,p}` because their next `p` states stay above `m`; and

```text
1<=y_p/m<=2^(-A)Q_{m,p}(p),
2^A>3^p  =>  2^A>=2^alpha_p,
```

so `Q_{m,p}(p)>=2^alpha_p`. The inclusion is strict. Exact regression gives `(p,m)=(17,27)` in `K_17`: the first 17 survival-sorted elements are

```text
[27,31,41,47,55,63,71,73,83,91,95,97,103,107,109,111,121],
Q=45585182181294080000/323115204357,
Q-2^27=2217393570241839104/323115204357>0.
```

But the actual first valuation word from 27 is

```text
[1,2,1,1,1,1,2,2,1,2,1,1,2,1,1,1,2],
A=23,  d=2^23-3^17=-120751555<0,
```

so `R_C(17,27)` is rejected. This uses the valuation/order correlation that Route E's sorted marginal product discards.

## All-p leverage and cheapest falsifier

The named elimination bridge is the **two-block delayed-descent lemma**:

```text
For every p>=2 and odd m>=3, if one exact S_ODD segment has
y_i>=m (0<=i<=p), distinct minimum-normalized first-block sources,
a primitive first word, and 2^A>3^p,
then y_j<m for some p<j<=2p.
```

This would prove `THM-C-RR-v1` uniformly in `p`. It is materially simpler to falsify than E3P: one pair `(p,m)` and exactly `2p` iterations suffice; no return, divisor search, canonical-core reconstruction, or period scan is needed. It is also a finite-window descent statement, not cycle nonexistence restated. Its proof is open.

An author-side exact regression found no falsifier for odd `3<=m<500000` and `2<=p<=120`; this is only bounded regression and has no universal force.

## Mandatory obstruction-test results

| Test | Result |
|---|---|
| Accepted shallow no-go | Not in the killed class: sources, valuations, order, and one start are coupled; `L=p`. No independent factorwise choice is used. |
| Mersenne family | For `y_0=2^N-1` inside its long exact `S_ODD` run, `a_i=1`, hence `A=p` and `d=2^p-3^p<0`; it is rejected. Landing-family entry overhead still requires a symbolic bound and remains an attack, not a solved theorem. |
| All-lift failure | Inapplicable: the predicate evaluates one actual integer `m`, never a residue representative for all lifts. |
| Fixed-depth harmonic obstruction | Avoided in its exact scope because `L=p`, but no uniform proof of the delayed-descent lemma is supplied. Harmonic growth in `Q` is not claimed as elimination. |
| Primitive/minimum normalization | Explicitly retained; terminal `m=1`, rotations away from the minimum, and power words are excluded. |
| Exact return/divisibility | Intentionally removed. `Delta>=0` replaces `Delta=0`; therefore the witness is necessary only. |
| Terminalized/totalized semantics | `m>=3` and every displayed state is `>=m`, so the segment never reaches 1 and no continuation through 1 occurs. |
| Changing start with depth | Forbidden by construction: the same `m` generates all `2p` transitions. |
| Necessary versus sufficient | Only `cycle => R_C` is claimed. No converse is claimed. |
| Unbounded periods | The bridge is quantified over all `p`; bounded checks do not discharge it. |
| Valuation-one congruences | Exact valuations retain them; long all-one runs fail `d>0` rather than becoming false positives. |
| Route-E harmonic versus factorwise failure | `Q` is used only to prove `R_C subset K_p`; elimination depends on actual `A`, not a factorwise relaxation. |

## Mandatory target-equivalence answers and verdict

1. **Coverage:** trivial forward projection from a canonical cycle; checking a witness reconstructs only a finite segment, not a full cycle.
2. **E3P in disguise:** no, not definitionally. `R_C` has no return decoder; its emptiness is a stronger sufficient finite-window theorem. Accidental extensional equivalence is not asserted.
3. **Discarded exact data:** `y_p=m`, `Delta=0`, `d|B`, `m=B/d`, block repetition, and primitive return.
4. **New mechanism:** exact cumulative-valuation sign followed by a bounded delayed-descent conclusion in the next `p` steps.
5. **Advantage over Route E:** it restores the actual word/order correlation and strictly shrinks `K_p`.
6. **Route-E pass rejected:** `(17,27)`, with the exact data above.
7. **Mersenne/shallow obstruction:** the accepted factorwise no-go does not apply; pure Mersenne runs fail `d>0`. Landing overhead remains open.
8. **All-`p` route:** yes at statement level through the delayed-descent lemma, not a collection of fixed-`p` reductions; no proof is claimed.

**Verdict:** `non-target-equivalent / all-p bridge open`. Pursue for adversarial P3 comparison only.

## Open bridges

- `OBL-C-RR-01`: prove or falsify the two-block delayed-descent lemma symbolically for unbounded `p`.
- `OBL-C-RR-02`: control the bounded entry overhead of the exact landing families under the `S_ODD` clock.
- `OBL-C-RR-03`: decide whether a genuine noncycle `R_C` witness exists; its absence in a bounded regression is not evidence of emptiness.

## Claim ledger

| ID | Type | Claim | Status |
|---|---|---|---|
| C-RR-01 | `DEF-C` | Definition of `R_C`, `Delta`, and `THM-C-RR-v1`. | exact definition |
| C-RR-02 | `LEM-C` | Every target cycle maps to an `R_C` witness. | proved by two-block projection |
| C-RR-03 | `LEM-C` | `R_C(p,m) => m in K_p`; inclusion is strict at `(17,27)`. | symbolic implication plus exact regression |
| C-RR-04 | `OBL` | Two-block delayed descent for all unbounded `p`. | open |
| C-RR-05 | `OBS` | No falsifier in the stated bounded author-side regression. | finite regression only |
| C-RR-06 | `REF` | Finite emptiness, agent agreement, or Route-E membership is not promoted to E3P, E3A, or the root. | enforced |

## Independence declaration

`peer_reports_seen:false`. I read only the complete common brief and the paths enumerated by its common-input manifest. I did not inspect another candidate output or peer report, did not communicate with another designer, and created no P4, handoff, or manifest. Operational role separation is not human-independent mathematical verification.
