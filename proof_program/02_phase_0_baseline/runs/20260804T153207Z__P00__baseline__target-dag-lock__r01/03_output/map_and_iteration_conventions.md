# Map and iteration conventions

## Canonical semantics

The only root-authoritative dynamics in this program are the raw map on positive integers:

```text
C : Z_{>0} → Z_{>0}
C(n) = n/2 if 2 | n; otherwise C(n) = 3n+1.
```

`C^0` is the identity. A statement about `C^k` must specify whether `k` is allowed to be zero. Root hitting allows `k≥0`; nonterminal first descent uses `k≥1`.

All integer arithmetic is mathematical unbounded integer arithmetic unless a machine contract explicitly gives range/overflow proof obligations. Integer division is used only when divisibility is established.

## Derived maps permitted only with bridge obligations

### One-division shortcut map

```text
T(n) = n/2          if n is even,
T(n) = (3n+1)/2     if n is odd.
```

For an odd input one `T` step represents two raw steps; for an even input it represents one. Any use must carry a step-expansion trace and prove equivalence for the claimed hitting/descent property.

### Odd-only Syracuse map

For odd positive `m`,

```text
S(m) = (3m+1) / 2^v2(3m+1).
```

The domain is odd positive integers. Even inputs require normalization. Each `S` edge represents one raw odd step followed by a positive, input-dependent number of halving steps. A root or descent theorem requires an explicit simulation back to raw indices and the original start.

### Symbolic parity/block maps

A parity word or affine block is not automatically realizable by an integer orbit. Its contract must state congruence conditions, prove nonempty admissible lifts, enumerate all successors, and distinguish the admissible image from junk encoding states.

## Terminal and well-founded bridges

- “Hits 1” is the canonical terminal predicate.
- `0`, `-1`, an overflow value, a finite frontier, and synthetic sinks/sentinels are never terminals for the root theorem.
- A ranking/descent argument must name a well-founded order and prove strict decrease at the required checkpoints for every covered start.
- For first descent, the comparison is with the original `n`; descent below a later intermediate maximum is insufficient.
- Finite residue/graph coverage must include a theorem lifting nodes/edges to every integer in the claimed classes and a terminal bridge from accepted finite states to raw-map hitting.

## Alignment matrix required in later packets

| Claimed system | Domain | Edge meaning | Required raw bridge |
|---|---|---|---|
| raw `C` | all positive integers | one raw step | identity |
| shortcut `T` | all positive integers | one or two raw steps | exact expansion and hitting/descent preservation |
| odd-only `S` | odd positive integers | odd step plus all following halvings | normalization, variable expansion, terminal alignment |
| residue graph | quotient classes | symbolic/covered transitions | all-lifts coverage, transition soundness, realizability, terminal bridge |
| solver encoding | admissible bit/vector states | encoded relation | image characterization, junk-state exclusion, theorem alignment |

Phase 0 locks these conventions but proves no new equivalence.
