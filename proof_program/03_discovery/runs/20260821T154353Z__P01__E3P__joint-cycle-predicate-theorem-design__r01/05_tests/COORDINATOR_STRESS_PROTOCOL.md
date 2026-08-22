# Coordinator stress protocol

This protocol was frozen before any candidate memo was read.

## Semantic gates

1. Expand all quantifiers and distinguish `p` fixed from `forall p`.
2. Exhibit the cycle-to-witness map without using an unknown choice beyond the cycle data.
3. Identify at least three genuinely joint retained fields.
4. Identify at least one exact-cycle condition that is removed or relaxed.
5. State the implication supplied by witness emptiness and separately state the proposed easier elimination theorem.

## Cheap adversaries

- `z=2^(p+1)-1` and its exact increasing `p`-step valuation-one segment;
- exact landing families in `7,11,15 mod 16`;
- two lifts of one residue class with different terminal/landing behavior;
- a nonreturning actual orbit segment passing every retained prefix condition;
- a valuation word with positive partial-sum/minimum inequalities but failed `d|B`;
- a divisible reconstruction that becomes the full exact cycle and therefore triggers target-equivalence;
- a witness construction whose start changes with depth;
- a fixed-`p` finite search with no uniform period cutoff.

## Decision matrix

- coverage false or open at full-cycle scope: `kill`;
- full exact-cycle equivalence with no independent relaxation/elimination theorem: `target-equivalent`, `kill`;
- only separately finite after fixing `p`: `fixed-p-only`, `kill`;
- Mersenne family passes and no nonfactorwise all-`p` mechanism is stated: `kill`;
- statement complete, coverage closed/small, strict strengthening established, target-equivalence avoided, and one falsifiable all-`p` theorem materially simpler than E3P is named: eligible for P3 survivor review, not yet P4.

Computation may find a counterexample or replay an identity. Absence of a finite counterexample cannot close any universal gate.
