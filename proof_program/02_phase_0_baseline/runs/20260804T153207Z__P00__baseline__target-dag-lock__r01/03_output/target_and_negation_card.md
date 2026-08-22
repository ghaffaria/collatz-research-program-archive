# Target and negation card

## Root target `R`

Let `Z_{>0}` be the positive integers and let the raw Collatz map `C : Z_{>0} → Z_{>0}` be

```text
C(n) = n/2      if n is even,
C(n) = 3n + 1   if n is odd.
```

Iteration is defined by

```text
C^0(n) = n,
C^(k+1)(n) = C(C^k(n)).
```

The locked root theorem is

```text
R: ∀ n ∈ Z_{>0}, ∃ k ∈ Z_{≥0} : C^k(n) = 1.
```

Status: `open`. This Phase-0 run contains no proof candidate.

## Terminal convention

“Terminates” means “hits 1 at some finite iterate.” The raw map is not artificially stopped at 1: `1 → 4 → 2 → 1`. A witness `k=0` is allowed for `n=1`. Any program using a stopped state, sink, or sentinel must prove that its acceptance condition is equivalent to finite hitting of 1 under the raw map; a synthetic sink is not the theorem.

## Exact logical negation

```text
¬R: ∃ n ∈ Z_{>0}, ∀ k ∈ Z_{≥0} : C^k(n) ≠ 1.
```

The imported exhaustive failure-mode split `E0` classifies such a non-hitting forward orbit as either eventually periodic without reaching the trivial cycle (the `E1` obstruction) or unbounded and nonperiodic (the `E2` obstruction). This split does not prove the exclusion of either case.

## First-descent route target

```text
F1: ∀ n ∈ Z_{>1}, ∃ k ∈ Z_{≥1} : C^k(n) < n.
```

With the usual strong-induction implication `F2`, a proof of `F1` would imply `R`. The antecedent `F1` remains open. The exact current mod-16 refinement is:

- local `L13/16`: every lift of residues `{0,1,2,3,4,5,6,8,9,10,12,13,14}` has a raw-map iterate strictly below its original start;
- open `F1-X`: every `n>1` with `n mod 16 ∈ {7,11,15}` has a raw-map iterate strictly below its original start.

No claim about a residue representative substitutes for every lift.

## Map substitutions

Any shortcut or odd-only Syracuse map is a different transition system until a separately stated equivalence/simulation obligation aligns:

- domains and quantifiers;
- number of raw steps represented by each compressed step;
- treatment of `1`, `2`, and the `1–4–2` cycle;
- preservation of hitting 1;
- preservation of strict descent below the original start, not merely an intermediate value;
- realizability of every symbolic parity word/path used.

No such new bridge is proved in Phase 0.
