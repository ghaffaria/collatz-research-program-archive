# Candidate A — Ordered Joint-Survivor Bottom-Cell Re-entry

```text
candidate_id: CA-OJS-BCR-v1
brief_id: CB-JOINT-CYCLE-PREDICATE-v1-20260821T154353Z
target: JOINT-CYCLE-PREDICATE-AND-COVERAGE-v1
verdict: fixed-p-only / refuted as an emptiness route
author-side decision: kill
peer_reports_seen:false
```

## Formal statement

Let `S=S_ODD`. For `p>=2`, define `OJS-BCR(p)` to contain an ordered tuple
`(m_0,...,m_{p-1})` of positive odd integers, with the derived endpoint
`m_p=S(m_{p-1})`, exactly when:

1. `m_{i+1}=S(m_i)` for every `0<=i<p` (the equation for `i=p-1`
   defines the endpoint);
2. all `m_0,...,m_p` are nonterminal (`>1`), and the tested continuations
   below do not hit `1`;
3. `m_0,...,m_{p-1}` are pairwise distinct and
   `m_0< m_i` for `1<=i<p`;
4. synchronized survival holds at depth `L=p`:
   `S^j(m_i)>=m_0` for every `0<=i<=p` and `1<=j<=p`;
5. writing `q=min_{1<=i<p}m_i`, the weak return condition is the rank-cell
   condition

   ```text
   m_0 <= m_p < q.
   ```

The proposed elimination theorem was

```text
for every p>=2, OJS-BCR(p) is empty.                 (A-EMPTY)
```

It would imply absence of every positive nonterminal cycle. It is false.

### Variables and ordered quantifiers

```text
forall p in Z, p>=2:
  there do not exist odd m_0,...,m_{p-1}>1 such that
  [ordered transition, distinctness, unique minimum,
   synchronized L=p survival, and bottom-cell re-entry] hold.
```

No residue representative or depth-dependent change of `m_0` is permitted.
The tuple is the first `p` sources of one actual integer orbit.

## Witness definition and cycle-to-predicate coverage map

Given a positive nonterminal primitive minimum-normalized cycle of minimal
period `p`, rotate it uniquely so that its minimum is `m_0` and list its
ordered states as `(m_0,...,m_{p-1})`. A nonterminal fixed point would satisfy
`(2^a-3)m_0=1`; the only positive odd solution is `a=2,m_0=1`, which is
terminal, so `p>=2`. Exact orbit order gives condition 1; primitivity gives
distinctness; minimum rotation gives condition 3; periodicity gives every
synchronized survival condition; and `m_p=m_0<q` gives condition 5. Thus
coverage is direct once the already-canonical cycle is supplied. It does not
reconstruct a cycle from an arbitrary predicate witness.

## Preserved and discarded information

Preserved jointly: one fixed starting integer; exact transition order; the
exact valuation word implicit in those transitions; valuation partial sums;
positive reconstruction; pairwise source distinctness; unique-minimum
normalization; common membership in one orbit segment; and synchronized
depth `L=p` (indeed through all continuations demanded in condition 4).

Discarded: exact closure `m_p=m_0`; `d=2^A-3^p>0`; `d|B`; the equality
`d m_0=B`; primitive return; and any assertion that the endpoint is one of
the sources. Consequently a witness is necessary, not sufficient, for a
cycle.

## Intended strict advantage over Route D/E

Route E sorts independent members of `C_{m,p}`. `OJS-BCR` instead requires
the unique ordered orbit issuing from `m`, keeps its sources jointly
synchronized, and asks its endpoint to re-enter the bottom rank cell. This is
a genuine strengthening.

An exact Route-E pass rejected by Candidate A is `(p,m)=(17,31)`. The first
17 members of `C_{31,17}` are

```text
31,41,47,55,63,71,73,83,91,95,97,103,107,109,111,121,125.
```

With `alpha_17=27`,

```text
Q_{31,17}(17)
= 1672197902455275520 / 11967229791
= 2^27 + 65983509453340672 / 11967229791 > 2^27.
```

Also `31 in C_{31,17}`, so Route E admits the pair. Its actual ordered
17-source segment begins

```text
31,47,71,107,161,121,91,137,103,155,233,175,263,395,593,445,167
```

and has endpoint `m_17=251`, whereas the second-smallest source is `47`.
Hence it fails `m_17<47` and Candidate A rejects it.

## All-p leverage and cheapest falsifier

The intended mechanism was an **ordered bottom-cell vacancy theorem**: use
the exact orbit order and the `p`-synchronized survivor constraints to forbid
an endpoint from entering below every nonminimum source, uniformly in `p`.
This loses divisibility and appeared cheaper than enumerating full canonical
cores.

The cheapest exact falsifier is already `p=2`:

```text
(m_0,m_1)=(27,41),     m_2=31,
27 -> 41 -> 31 -> 47 -> 71.
```

The sources are distinct, `27<41`, and `27<=31<41`. The depth-two checks are

```text
27 -> 41 -> 31 >=27,
41 -> 31 -> 47 >=27,
31 -> 47 -> 71 >=27.
```

No tested state is terminal. Thus `(27,41) in OJS-BCR(2)` but it is not a
return because `31!=27`. This exact integer calculation refutes `A-EMPTY`;
it is not evidence about E3P itself.

## Mandatory obstruction-test results

1. **Accepted shallow no-go:** the predicate is not independent-factorwise:
   it uses one ordered orbit and `L=p`, so the accepted Mersenne construction
   does not directly instantiate its tuple. Nevertheless an actual ordered
   false positive refutes the proposed vacancy mechanism more cheaply.
2. **Mersenne and landing families:** for `n_N=2^N-1` and a long enough
   valuation-one prefix, the ordered states strictly increase, so bottom-cell
   re-entry fails. Exact landing families therefore do not automatically pass
   the predicate merely by landing on such a prefix. This is not a universal
   exclusion of their pre-landing portions and supplies no theorem.
3. **All-lift failure:** avoided; no quotient edge or minimum residue
   representative is used. Every transition is checked on the same integers.
4. **Fixed-depth harmonic obstruction:** the fixed-`L` obstruction is avoided
   syntactically by `L=p`; this restores an unbounded depth quantifier and
   supplies no uniform bound.
5. **Primitive/minimum normalization:** genuine primitive cycles map by their
   unique minimum rotation. A predicate witness need not be a primitive
   return because return itself was removed.
6. **Exact return and divisibility:** deliberately absent. In the falsifier,
   valuations `(1,2)` give `A=3` and `2^A-3^2=-1`; this exhibits precisely
   how dropping the cycle arithmetic admits a noncycle.
7. **Terminalized versus totalized:** `1` and every continuation through `1`
   are excluded explicitly; the falsifier never reaches `1` in its required
   window.
8. **Changing start with depth:** avoided; a single `m_0` generates every
   source and every synchronized continuation.
9. **Necessary versus sufficient:** coverage is necessary-only. The `p=2`
   witness proves non-sufficiency.
10. **Unbounded periods:** the definition is uniform in `p`, but its proposed
    all-`p` elimination theorem is false. What remains is, at best, another
    separately fixed-`p` filter.

## Mandatory target-equivalence answers and verdict

1. Coverage is direct from a canonical cycle, but requires possessing its
   full ordered states; it is not an independent reconstruction theorem.
2. Predicate emptiness is not logically identical to E3P because noncycle
   witnesses exist. It is a strictly stronger assertion—and a false one.
3. Exact endpoint equality, positive denominator, divisibility, and primitive
   return are discarded.
4. The loss exposes an order-only bottom-cell vacancy attack; the `p=2`
   witness falsifies it.
5. The strict advantage is preservation of one ordered, synchronized orbit
   segment and the exact Route-E rejection `(17,31)` above.
6. The exact Route-E pass rejected by the predicate is `(17,31)`.
7. The accepted shallow/Mersenne obstruction does not directly defeat this
   joint construction, but it offers no rescue; the exact `27` orbit does.
8. There is no surviving all-`p` route. After `A-EMPTY` is refuted, the
   candidate is only a fixed-`p` sieve. Verdict: `fixed-p-only`; eliminate.

## Open bridges

No live bridge is claimed. Adding `d>0`, `d|B`, or exact endpoint equality
may remove the displayed witness, but would move toward Candidate B/full
closure; exact equality makes the decisive boundary the original periodic
target. Any fresh repair would require both a new false-positive analysis and
a genuinely uniform `p`-elimination theorem.

## Claim ledger

- `DEF-C`: `CA-OJS-BCR-v1` is the predicate defined above.
- `LEM-C`: every positive nonterminal primitive minimum-normalized cycle maps
  to an `OJS-BCR` witness.
- `OBS`: `(17,31)` passes Route E and fails Candidate A by exact arithmetic.
- `REF`: `A-EMPTY` is refuted by `(27,41)` with endpoint `31`.
- `OBL`: any repaired version must supply a non-target-equivalent uniform
  all-`p` elimination mechanism; none is supplied here.

## Independence declaration

`peer_reports_seen:false`. I inspected no peer report or other candidate
output and communicated with no other designer. Exact computation was used
only for bounded falsification/regression. No P4, root promotion, proof claim,
or novelty claim is made. Operational role separation is not independent
human verification.
