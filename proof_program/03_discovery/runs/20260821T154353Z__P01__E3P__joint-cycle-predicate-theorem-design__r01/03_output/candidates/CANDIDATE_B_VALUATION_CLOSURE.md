# Candidate B — Supercritical valuation with ternary closure fragment

```text
candidate_id: CAND-B-VC3-v1
brief_id: CB-JOINT-CYCLE-PREDICATE-v1-20260821T154353Z
role: sealed Candidate-B theorem designer
peer_reports_seen:false
author_side_decision: pursue
```

## Formal statement

For `p>=1`, an odd `m>=3`, and an ordered word `b=(b_0,...,b_{p-1})` in positive integers, put

```text
A_0=0,                         A_s=sum_{0<=i<s} b_i,
B_0=0,                         B_s=sum_{0<=j<s} 3^(s-1-j) 2^A_j,
z_s=(3^s m+B_s)/2^A_s,        alpha_p=ceil(p log_2 3),
d=2^A_p-3^p,                  R=B_p-dm.
```

`VC3(p,m,b)` holds iff, in the displayed order:

1. every `z_s`, `0<=s<=p`, is a positive odd integer, `z_0=m`, and for every `s<p`,
   `v2(3z_s+1)=b_s` and `z_{s+1}=S_ODD(z_s)`;
2. `z_s>m` for `1<=s<p`, `z_p>=m`, and `z_0,...,z_{p-1}` are pairwise distinct;
3. `b` is primitive (not a proper power), with the displayed rotation uniquely minimum-normalized by `z_0=m`;
4. synchronized Route E holds: `m in C_{m,p}` and `2^alpha_p<=Q_{m,p}(p)`;
5. the valuation sum is supercritical: `d>0` (equivalently `A_p>=alpha_p`);
6. only the ternary fragment of closure is retained:
   `R=0 (mod 3)`, equivalently `z_p=m (mod 3)` because
   `R=2^A_p(z_p-m)`.

The candidate theorem is the single all-period assertion

```text
THM-B-VC3-EMPTY:
for every p>=1, every odd m>=3, and every b in Z_{>=1}^p,
not VC3(p,m,b).
```

The quantifier order is deliberately `forall p, forall m, forall ordered b`; no period is fixed before the theorem and no starting integer changes with depth.

## Witness definition and coverage map

A witness is exactly `(p,m,b,A_0,...,A_p,B_0,...,B_p,z_0,...,z_p)` satisfying the six clauses. It retains transition order, the exact valuation word and partial sums, one actual orbit segment, synchronized depth `L=p`, state distinctness, primitive word, unique minimum rotation, positivity, the closure sign, and one residue of return.

Given a positive nonterminal primitive minimum-normalized cycle, rotate it to its unique minimum `m`, take its minimal period `p`, its ordered exact valuations as `b`, and its states as `z_s`. Exact closure gives `z_p=m`, hence `d>0` and `R=0`; the accepted Route-E envelope gives clause 4. Thus every target cycle maps directly to a `VC3` witness. Coverage is a direct extraction from a cycle, not a search that reconstructs a cycle from the predicate.

## Preserved and discarded information

Preserved: one fixed integer `m`; all `p` ordered exact transitions; `b`, every `A_s`, and every reconstructed `z_s`; positivity/nonterminality; distinct sources; primitive/minimum normalization; `L=p`; Route-E survival sorting; `d>0`; and return modulo `3`.

Discarded: the equality `z_p=m`; the equality `dm=B_p`; full divisibility `d|B_p`; exact closure in every modulus; and identification of the endpoint with the initial state. Consequently `VC3` is necessary, not sufficient, for a cycle.

## Strict advantage over Route D/E

`VC3` is Route E plus information from the actual ordered orbit: it couples Route-E survival to the actual cumulative valuation threshold and a closure residue. It is therefore not an independently sorted marginal sieve.

An exact strict witness is `(p,m)=(17,27)`. The first 17 members of `C_{27,17}` are

```text
[27,31,41,47,55,63,71,73,83,91,95,97,103,107,109,111,121].
```

Here

```text
Q_{27,17}(17)=45585182181294080000/323115204357
Q_{27,17}(17)-2^27=2217393570241839104/323115204357>0,
```

so Route E admits the pair. Its actual word and partial sums are

```text
b=[1,2,1,1,1,1,2,2,1,2,1,1,2,1,1,1,2],
A_s=[0,1,3,4,5,6,7,9,11,12,14,15,16,18,19,20,21,23].
```

The 17 source states are distinct and uniquely minimized by 27, and the word is primitive because 17 is prime and the word is nonconstant. But `alpha_17=27>A_17=23`; also `R mod 3=2`. Hence `VC3` rejects this exact Route-E object. This is a finite exact witness of strictness, not an all-period proof.

## All-`p` leverage and cheapest falsifier

The named mechanism is **first supercritical valuation crossing**. If clause 5 holds, there is a first

```text
tau=min{s>=1: 2^A_s>3^s}.
```

Before `tau` the multiplicative slope is nonsupercritical; at `tau` the exact high-valuation transition creates a discrete drop that must still be absorbed by the affine term `B_tau` while every state remains above the same minimum. The proposed uniform bridge is:

```text
OBL-B-CROSSING-RESIDUE:
at the first supercritical crossing of any primitive, distinct,
minimum-preserving exact odd segment, either a descent/early repeat occurs
or z_p is not congruent to m modulo 3.
```

This is materially simpler in data than E3P: it asks only for a sign crossing and one endpoint residue, not `d|B_p` or exact return. It is a genuine all-`p` route if proved uniformly; separate verification of each `p` would not satisfy the obligation.

The cheapest falsifier is one exact nonreturn segment with fixed `m`, distinct sources, `A_p>=alpha_p`, `z_p>=m`, primitive `b`, and `z_p=m (mod 3)`. It can be sought by direct integer iteration, stopping at first descent/repeat and checking only cumulative valuations and the endpoint residue. Bounded searches are regression only. In an author-side exact scan over odd `3<=m<10^7`, through first descent/repeat or `p=999`, no supercritical nonreturn segment was found; this supplies no universal inference and is not an independently replayed certificate.

## Mandatory obstruction tests

1. **Accepted shallow no-go:** does not apply to the predicate class: `VC3` retains one ordered exact orbit, actual valuations, and `L=p`. It forbids reviving the killed independent-factorwise method.
2. **Mersenne and landing families:** a long Mersenne rising prefix has `b_i=1`, hence `A_p=p<alpha_p`, and an all-one word is nonprimitive for `p>1`. A fixed landing prelude followed by an arbitrarily long valuation-one run still has `A_p=p+O(1)<alpha_p` eventually. These families do not witness `VC3`, although they still kill fixed-horizon substitutes.
3. **All-lift failure:** not triggered. The witness uses the actual fixed integer `m` and its exact transitions, not a minimum residue representative or an existential quotient edge.
4. **Fixed-depth harmonic obstruction:** avoided only in its exact scope because `L=p`. Harmonic growth still prevents deriving a uniform minimum bound from `Q` alone; the new work must come from `A_s` and the crossing.
5. **Primitive/minimum normalization:** explicit in clauses 2–3; powers and alternate rotations are excluded.
6. **Exact return/divisibility:** deliberately absent. Only `d>0` and `R mod 3=0` survive; neither is promoted to `d|B_p` or return.
7. **Terminalized versus totalized:** `m>=3` and all reconstructed states are at least `m`, so the segment never reaches `1`; no continuation through `1` is used.
8. **Changing start with depth:** forbidden by the ordered quantifiers and witness; one `m` supports the whole length `p`.
9. **Necessary versus sufficient:** coverage is proved; sufficiency is expressly denied. A noncycle `VC3` witness would falsify the proposed elimination bridge, not Collatz.
10. **Unbounded periods:** the formulation and crossing obligation quantify over all `p` at once. No bounded scan or family of fixed-`p` finite sets is offered as closure.

## Target-equivalence answers and verdict

1. Coverage is direct extraction and does not require solving the full reconstruction problem.
2. Predicate emptiness is **not definitionally E3P**: exact return and full divisibility are absent. Whether the relaxed class happens extensionally to contain only cycles is open; that risk is an explicit bridge, not an assumed fact.
3. Discarded information is exact endpoint equality, `dm=B_p`, and `d|B_p`.
4. The loss exposes the first-crossing/residue mechanism and a cheap orbit-segment falsifier.
5. The strict advantage is actual cumulative valuation plus a closure residue on top of synchronized Route E.
6. Route-E-pass/predicate-reject example: exactly `(17,27)` above.
7. The accepted Mersenne/shallow-factorwise obstruction does not defeat this joint mechanism; it constrains proof attempts that collapse back to fixed depth or marginals.
8. There is a stated all-`p` bridge, not merely a fixed-`p` reduction; it remains unproved.

Verdict: **admissible, non-target-equivalent at the definitional level, and pursue**, with high risk concentrated in `OBL-B-CROSSING-RESIDUE` and in proving that its apparent simplicity is real rather than hidden E3P hardness.

## Open bridges and claim ledger

- `DEF-C-B1`: the exact definition of `VC3` above.
- `LEM-C-B1`: every positive nonterminal primitive minimum-normalized cycle yields a `VC3` witness (proved by extraction plus the accepted Route-E necessity).
- `OBS-B1`: `(17,27)` passes Route E and fails `VC3` by the exact fractions and word above.
- `OBL-B1`: prove or refute `OBL-B-CROSSING-RESIDUE` uniformly in `p`.
- `OBL-B2`: determine whether a noncycle `VC3` witness exists; absence in bounded regression is not evidence of emptiness.
- `REF-B1`: reject any inference from fixed-`p` scans, Mersenne rarity, or `R mod 3=0` alone to universal cycle exclusion.

## Independence declaration

I inspected only `COMMON_BRIEF-v1.md` and the raw files named by its common-input manifest. I did not inspect any peer report or other candidate output, did not communicate with another designer, and created no P4, handoff, manifest, or auxiliary artifact. Operational role separation is not human-independent verification and does not remove correlated model error.
