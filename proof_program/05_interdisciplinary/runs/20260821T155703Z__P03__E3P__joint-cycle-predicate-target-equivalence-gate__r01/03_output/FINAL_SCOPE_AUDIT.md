# Final independent scope audit — P3 joint-cycle predicate gate

```text
audit_role: fresh independent Collatz proof/scope auditor
audited_artifact: P3_GATE_SYNTHESIS_CANDIDATE-v1.md
expected_sha256: 1ebee259dd8e8a037f0de096d823b46be4177cd46f3b893cf0b0709743603e50
observed_sha256: 1ebee259dd8e8a037f0de096d823b46be4177cd46f3b893cf0b0709743603e50
artifact_integrity: PASS
overall_verdict: valid-local-result
tournament_decision: KILL-CANDIDATES SUPPORTED
promotion_count: 0
P4_authority: none
E3P: OPEN
E3A: OPEN
raw_root: OPEN
```

## 1. Answer-first conclusion

The frozen synthesis candidate supports `KILL-CANDIDATES` as a decision about
the three frozen promotion candidates and no broader class. Candidate A's
universal emptiness theorem is `refuted`. Candidate B's universal theorem is
`incomplete` because its proposed bridge is not a fully quantified implication
to witness emptiness and does not demonstrate a materially smaller all-period
mechanism. Candidate C's universal theorem is `incomplete` because its named
bridge is propositionally the universal negation of its witness predicate.

No real nonterminal cycle is excluded. The result is therefore a
`valid-local-result` about this P3 selection gate, not a proof of E3P, E3A, or
the Collatz root. No P4 packet, new synthesis, manifest, or handoff is
authorized by this audit.

## 2. Findings ordered by severity

| Severity | Location | Claim | Failure or evidence | Impact | Repair class |
|---|---|---|---|---|---|
| `P0` | Candidate A, `A-EMPTY`; synthesis lines 26–36 | `OJS-BCR(p)` is empty for every `p>=2`. | Exact replay gives `27 -> 41 -> 31 -> 47 -> 71`. At `p=2`, `(27,41)` has distinct sources, minimum `27`, endpoint `31` in `[27,41)`, and all required depth-two continuations stay at least `27`. Thus it is an `OJS-BCR(2)` witness and not a return. | The proposed all-`p` theorem is `refuted`; A cannot be promoted. | `architecture-invalid` for frozen A's emptiness route. |
| `P0` | Candidate B lines 84–101; synthesis lines 48–49 | `OBL-B-CROSSING-RESIDUE` is a sufficient, concrete bridge to `THM-B-VC3-EMPTY`. | The bridge does not bind all variables or define the descent/repeat interval. If “repeat” includes the endpoint, `VC3` permits `z_p=z_i` for `1<=i<p`, so the bridge can be true while the witness exists. Excluding that tail cycle imports the periodic target. If “early repeat” means only indices `<p`, source distinctness already excludes it and the remaining statement is essentially the unsupported negation of the other witness clauses. | The proposed bridge is not a frozen theorem that implies emptiness with smaller structure. B is `incomplete` and not promotion-ready. | `new-bridge-required`. |
| `P0` | Candidate C lines 21–58 and 100–109; synthesis lines 52–71 | The two-block delayed-descent lemma is a separate, simpler elimination bridge. | Write `H` for the exact-segment, first-block minimum/distinctness/primitive, and `2^A>3^p` clauses; write `D` for `y_j>=m` on `p<j<=2p`. Then `R_C` is exactly `exists segment: H and D`, while the proposed universally quantified lemma is `for every segment, H implies not D`. These are logical negations of one another. | The bridge is witness emptiness rewritten as bounded first descent, not a separate mechanism. C is `incomplete` and fails the theorem-advantage gate. | `new-bridge-required`. |
| `P1` | Candidate B clause 6; synthesis lines 40–48 | Return modulo `3` retains a substantive global closure coupling. | From the last transition, `2^{b_{p-1}}z_p=3z_{p-1}+1`, hence `z_p congruent (-1)^{b_{p-1}} (mod 3)`. Thus `z_p congruent m` reduces to: impossible if `m congruent 0`; last valuation even if `m congruent 1`; last valuation odd if `m congruent 2`. Earlier partial sums do not enter this residue test. | This is an exact `valid-local-result`, but it does not demonstrate an all-period elimination mechanism. | `scope-reduction`. |
| `P1` | Candidate B lines 46–54 and 90–101 | The crossing obligation uses materially smaller data than E3P. | The predicate and bridge still depend on a full exact length-`p` orbit segment, the ordered valuation word and partial sums, minimum/distinctness/primitive conditions, synchronized Route E, the supercritical sign, and an endpoint residue. No invariant, induction, order, or reduced state space is supplied. | Definitional relaxation and cheap checking do not satisfy the promotion brief's theorem-advantage requirement. | `new-bridge-required`. |
| `P2` | Candidate B lines 22–32 and 93–97 | All definitions and quantifiers are freeze-ready. | `C_{m,p}` and `Q_{m,p}` are imported rather than defined locally, “uniquely minimum-normalized” is prose rather than a separate predicate, and the bridge does not explicitly quantify `p,m,b,tau` or its event interval. The witness quantifier order itself is uniform in `p`. | The bridge is not compilation-ready even apart from its logical insufficiency. | `new-bridge-required`. |
| `P2` | Candidate C lines 13–21 and 60–64 | Coverage is formally stated over the complete target domain `p>=1`. | `R_C` is stated only for `p>=2`. The missing case is mathematically harmless: a positive odd fixed point would satisfy `(2^a-3)m=1`, forcing `a=2,m=1`, which is terminal. The candidate memo does not itself discharge this case in its coverage section. | Local statement-completeness gap only; it does not affect `KILL-CANDIDATES`. | `local-fix`. |
| `P3` | Synthesis lines 40–46 | The mod-3 reduction is described only as final-valuation parity relative to `m`. | The displayed congruence is correct, but the complete reduction also has the impossible branch `m congruent 0 (mod 3)`. | Precision/clarity only; no gate or scope change. | `local-fix`. |

No additional P0–P3 defect was found in the synthesis candidate's final scope
claims, arithmetic ledger, or authority boundaries.

## 3. Normalized target and quantifiers

The locked map is the terminalized odd-only map

```text
S_ODD(u)=(3u+1)/2^v2(3u+1)
```

on positive odd integers, with `1` terminal and excluded from nonterminal
cycles. The periodic target is

```text
for every integer p>=1,
there exists no positive nonterminal primitive minimum-normalized
S_ODD cycle of minimal period p.
```

An admissible promotion candidate needs two distinct statements with unchanged
period quantification:

```text
Coverage:
  for every p and every target period-p cycle C,
  there exists a witness w with P(p,w).

Elimination:
  for every p and every witness w,
  not P(p,w).
```

The second statement must follow from a sufficiently specified all-`p`
mechanism that is materially smaller than the exact canonical cycle core.
Writing `forall p` around witness emptiness establishes uniform syntax, not a
theorem advantage.

For a period return with valuation word `a_0,...,a_{p-1}`,

```text
A_s=sum_{i<s}a_i,
B_s=sum_{j<s}3^(s-1-j)2^A_j,
2^A_s y_s=3^s y_0+B_s,
d=2^A_p-3^p,
d y_0=B_p>0.
```

Therefore `d>0` is necessary for a positive cycle. All three frozen coverage
maps are sound forward projections from a supplied target cycle. A and C lose
no target at `p=1` because the sole positive odd fixed point is terminal `1`.

## 4. Candidate gate assessment

| Gate | A | B | C |
|---|---|---|---|
| Total predicate / ordered quantifiers | Pass for `p>=2`; the nonterminal `p=1` target is empty. | Predicate quantifiers are uniform; imported definitions and bridge quantifiers are not self-contained. | Pass for `p>=2`; missing explicit `p=1` discharge is local only. |
| Cycle-to-witness coverage | Pass by minimum rotation and exact orbit extraction. | Pass by exact extraction and accepted Route-E necessity. | Pass by listing the cycle twice. |
| At least three genuinely joint fields | Pass. | Pass. | Pass. |
| Strict rejection beyond Route E | Exact finite example `(17,31)` passes. | Exact finite example `(17,27)` passes. | Exact finite example `(17,27)` and symbolic `R_C subset K_p` pass. |
| Exact-cycle data removed | Return, positive `d`, divisibility, primitive return. | Endpoint equality, `dm=B`, divisibility. | Zero defect, return, divisibility, block repetition. |
| Definitionally identical to exact cycle core | No; explicit noncycle witness. | No; extensional relation remains open. | No; extensional relation remains open. |
| Separate materially simpler all-`p` mechanism | Fail: theorem refuted. | Fail: bridge ambiguous/insufficient and no reduced mechanism shown. | Fail: bridge is exactly predicate emptiness. |
| Promotion disposition | `refuted`; kill. | `incomplete`; kill frozen B. | `incomplete`; kill frozen C. |

The accepted shallow independent-factorwise no-go does not directly contain any
of A/B/C: each retains one actual ordered orbit and depth growing with `p`.
Escaping that no-go is only a scope fact and supplies no positive evidence for
emptiness. Pure Mersenne valuation-one prefixes fail B/C's `d>0` clause;
landing-prefix control remains open. None of the candidates uses a
representative-only lift or changes its starting integer inside one witness.

## 5. Exact arithmetic replay

All arithmetic used by the synthesis decision was recomputed with exact
integers and rational fractions.

1. Candidate A falsifier:

   ```text
   S_ODD orbit: 27,41,31,47,71
   first valuations: 1,2
   A_2=3
   2^A_2-3^2=-1
   ```

   Depth-two continuations from `27`, `41`, and `31` are respectively
   `(27,41,31)`, `(41,31,47)`, and `(31,47,71)`. This exactly refutes
   `A-EMPTY`.

2. Route-E strictness for A at `(p,m)=(17,31)`:

   ```text
   first 17 survivors:
   31,41,47,55,63,71,73,83,91,95,97,103,107,109,111,121,125

   Q=1672197902455275520/11967229791
   Q-2^27=65983509453340672/11967229791 > 0
   S_ODD^17(31)=251
   ```

   The second-smallest source is `47`; endpoint `251` is outside `[31,47)`.

3. Route-E strictness for B/C at `(p,m)=(17,27)`:

   ```text
   first 17 survivors:
   27,31,41,47,55,63,71,73,83,91,95,97,103,107,109,111,121

   Q=45585182181294080000/323115204357
   Q-2^27=2217393570241839104/323115204357 > 0

   valuation word:
   1,2,1,1,1,1,2,2,1,2,1,1,2,1,1,1,2
   A_17=23
   d=2^23-3^17=-120751555
   S_ODD^17(27)=445
   ```

   Hence this Route-E object is rejected by both B and C through `d<0`.

4. Candidate C affine identity at `(17,27)`:

   ```text
   B=246146159
   B-dm=3506438144
   2^23(445-27)=3506438144
   ```

5. Candidate B residue identity:

   ```text
   R=B_p-(2^A_p-3^p)m=2^A_p(z_p-m)
   R congruent 0 (mod 3) iff z_p congruent m (mod 3)
   z_p congruent 2^(-b_(p-1)) congruent (-1)^b_(p-1) (mod 3)
   ```

The negative author-side scans for B and C were not used as evidence for any
universal claim and were not needed for this gate verdict.

## 6. Implication and scope ledger

| Node | Supported status | Exact implication limit |
|---|---|---|
| Candidate A | `refuted` as an emptiness theorem; its coverage predicate and finite strictness are `valid-local-result`. | The counterexample kills A only; it says nothing about existence of a real cycle. |
| Candidate B | `incomplete`; definition, coverage, modular reduction, and finite strictness are `valid-local-result`. | No sufficiently specified theorem eliminates every `VC3` witness. |
| Candidate C | `incomplete`; definition, coverage, affine identity, `R_C subset K_p`, and finite strictness are `valid-local-result`. | Universal emptiness is only a `conditional-result` if the equivalent delayed-descent assertion is assumed. |
| Frozen tournament | `valid-local-result`: `KILL-CANDIDATES`, select none. | Applies only to A/B/C in their frozen versions; it does not kill all future joint predicates. |
| E3P | `OPEN`. | No nonterminal periodic orbit was excluded for all unbounded periods. |
| E3A | `OPEN`, separate. | No claim about fixed positive injective nonperiodic escape was proved or refuted. |
| Raw Collatz root | `OPEN`. | Neither periodic nor aperiodic failure mode is closed. |

## 7. Final verdict and confidence limits

`KILL-CANDIDATES` is supported. The decisive basis is not reviewer agreement:
A has an exact counterexample; B fails the frozen implication/specification and
theorem-advantage gates; C's proposed bridge is logically identical to its
emptiness target. The synthesis correctly keeps `P4_freeze=NOT_AUTHORIZED` and
keeps E3P, E3A, and the raw root `OPEN`.

This audit is an independent artifact-and-logic pass, not human peer review or
a formal proof-assistant verification. Its strongest classification is
`valid-local-result` for the scoped P3 gate decision. The minimal next action
within this audit is the mandated stop: promote none and make no downstream
claim or dispatch from these frozen candidates.
