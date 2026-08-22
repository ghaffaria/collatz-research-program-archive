# Scope

Target lock: test `HYP-UFR-R23-PRIME-CANCELLATION-ROTATION-CODE-DISTANCE-DISTRIBUTION-SYNCHRONIZATION-OBSTRUCTION` only conditional on a prompt-typed nonterminal exact odd-positive-integer cyclic return of arbitrary finite unbounded period. The source retains recurrence, odd integrality, positivity, strict original minimum, closure, `q/c`, cyclic order/multiplicity, and every actual-prime sign/zero/valuation/normalized-unit/cancellation-depth branch `(a,g,h,U,V,kappa)`. A card fails if compilation/decoding is not total, metric structure is an encoding artifact, same-code quantitative predicates do not cross with explicit arbitrary-source constants, theorem provenance is absent, exceptions are incomplete, or no exact target implication exists.

Corrected stress lock: for every `N>=2`, `m=2^N-1` has

```text
x_r = 3^r 2^(N-r) - 1                 (0<=r<N),
b_r = 1                               (0<=r<N-1),
b_(N-1) = 1 + v2(3^N-1) >= 2.
```

For `r<N-1`, `3x_r+1=2(3^(r+1)2^(N-r-1)-1)` and the factor is odd; for the final record `3x_(N-1)+1=2(3^N-1)`. Thus the first `N` records have exactly `N-1` ones and one exceptional final valuation. Adding a one-hot root field gives pairwise field-Hamming distance exactly `4` among all `N` record-boundary rotations, relative distance `4/N`, and radius-4 list size `N`. Exact instances `N=2,...,12` passed. This is prefix-only; closure is not claimed.

Fresh canonical compiler: alphabet `Sigma={0,1,2,3}`; `N(n)=1^L 0 bin_L(n+1)`; signed and reduced-rational payloads are canonical. Every field is `2 N(type) N(length) payload`; every record is `3 N(record_type) N(field_count)` followed by fields. Time records contain source values and all replay tags; event records contain actual prime, branch, `a,g,h,U,V,kappa`, with typed undefined values. Record-stream parsing, original-index sort, prime sort and exact replay provide the decoder. Malformed, noncanonical, truncated and trailing input is rejected. Delimiters, lengths, root/index labels and tags are artifacts unless a source theorem makes them decisive.

Morphology: universal conditional arithmetic over an unbounded union of finite variable-length words. Per-source finiteness is not a finite reduction. The decisive open cut is OBL-UFR-R23-01 nonartificial exact compiler/decoder semantics AND OBL-UFR-R23-02 arbitrary-source same-code quantitative crossing AND OBL-UFR-R23-03 exact target lifting. The immediate valid mathematical handoff is r22. Frozen r23-v1 is failed-author provenance only: its F-R23-05 statement falsely asserted `N` initial valuation ones. It is not copied, repaired, promoted, or used as mathematical evidence.

# Representations

## CODE-R23V2-A — rooted cyclic record-boundary Hamming distance-distribution

Compile the full source to length-tagged records, form all legal record-boundary rotations, align at each declared cut, and use unit symbol Hamming distance. Every rotated stream parses and decodes by index-sort and exact replay. Fresh complete rational diagnostics are:

```text
122 lengths=[688,1136,724], total=2548, events=[2,3,2]
H=[[0,1143,1205],[1143,0,1212],[1205,1212,0]]
overlap=[[2548,1405,1343],[1405,2548,1336],[1343,1336,2548]]
root/b H=[[0,4,4],[4,0,4],[4,4,0]]

113 lengths=[686,858,510], total=2054, events=[2,2,1]
H=[[0,897,1047],[897,0,1011],[1047,1011,0]]
overlap=[[2054,1157,1007],[1157,2054,1043],[1007,1043,2054]]
root/b H=[[0,4,4],[4,0,4],[4,4,0]]
```

Raw distances depend on grammar lengths, field tags and alignment. Parsed `(root,b)` distance removes much artifact but loses states and complete actual-prime decoding. The corrected prefix family has pairwise parsed distance 4 and unbounded radius-4 lists. There is no source-forced lower separation or closure-forced incompatible upper/list predicate on the same complete metric; no coding theorem is imported; no target decoder exists. Decision: author-side `REF`; first failed predicate is OBL-UFR-R23-02.

## CODE-R23V2-B — self-synchronizing record-cut Levenshtein code

Use exactly the same complete stream and decoder, all legal record cuts, and ordinary unit insertion/deletion/substitution cost. No outer code, checksum, repeated marker, private synchronization string, padding, or favorable cut is added. Fresh matrices are:

```text
122 edit=[[0,480,480],[480,0,566],[480,566,0]]
ordered enumerator={0:3,480:4,566:2}
113 edit=[[0,410,461],[410,0,460],[461,460,0]]
ordered enumerator={0:3,410:2,460:2,461:2}
```

For `W=R_0...R_(p-1)`, deleting `R_0` and inserting it at the end gives `d_edit(W,R_1...R_(p-1)R_0)<=2|R_0|`. A shortest-record cut therefore has relative edit distance at most `2/p`. This universal content-free upper bound defeats uniform positive relative cut separation but supplies no contradiction with an independently source-forced lower bound. Delimiters guarantee parsing, not recurrence-driven synchronization, and no close pair decodes to a smaller target. Decision: author-side `REF`; C2/C3 crossing and OBL-UFR-R23-03 fail.

## CODE-R23V2-C — actual-prime event incidence/error pattern

The lossless component stores every sorted actual-prime event with branch, `a,g,h,U,V,kappa`; the declared metric projection is a binary time-by-prime grid for defined positive `kappa`, with missing events zero and rotations shifting time rows. Starts `7` and `23` share valuations `(1,1)` and then diverge at `2/5`. Fresh typed replay gives one positive-kappa event at time 1 for prime 5 in both cases. Their coordinate sets are `[3,5]` and `[3,5,37]`, yet both rotation matrices are

```text
[[0,2,2],[2,0,2],[2,2,0]],
ordered enumerator={0:3,2:6}, radius-2 list size=3 at every center.
```

The full records distinguish values and extra primes; the metric projection loses them. Restoring all values returns to lossless serialization without a prime-essential same-code theorem. Private prime blocks or padding manufacture distance, and deleting prime fields leaves recurrence/closure semantics. Decision: author-side `REF`; C2/C3 and target implication fail.

Duplicate-family test: A uses full-stream Hamming/overlap distributions, B uses edit synchronization under cut movement, and C uses typed actual-prime incidence coordinates. Their metric objects and first failures differ. Removing coding language leaves serialization geometry, a generic cut operation, or lossy prime incidence—not a surviving independent mechanism.

# Falsifiers

1. Rational primitive `(1,2,2)` and rotations: complete exact matrices above coexist; decoder integrality, not distance, rejects source membership.
2. Rotated `(1,1,3)`: unrooted valuation rotations have distance 2 and root labels raise it to 4 while only one root has the minimum tag.
3. `m=16k+11`: `q=(0,8k+6,2k+2)`, `c=(16k+12,-16k-10)` was expanded symbolically and checked at `k=0,...,12`; lengths and prime support are unbounded.
4. The 34-step odd-only `47->23` trace fails closure before cyclic code admission.
5. Corrected `m=2^N-1`: exact `N=2,...,12` valuation vectors, full pairwise parsed matrices, ordered distance/overlap enumerators and list sizes pass the `N-1` ones plus one exceptional statement; no closed-source claim is made.
6. Starts `7/23`: fresh complete `(a,g,h,U,V,kappa)` events and positive-kappa incidence show identical coarse rotation geometry despite different full histories.
7. Terminal `(2)`, proper power `(2,2)->(2)`, all-ones, rotations, zero/same/opposite/terminal/undefined events, repeated/single primes, renaming, C2 empty/nonempty, boundary, small-period, delimiter/padding and exceptional branches produce no branch-complete conflict.
8. Source/root/prime/metric/separation/overlap/theorem/artifact/exception/target deletion and anti-alias tests all trigger. Failed r23-v1 remains immutable provenance rather than a repair base.

# Survivors

No representation survives. `survivors=[]`; `proof_candidate=none`; `root_release_gate=FAIL`.

ZERO_SURVIVOR_BRANCH: valid. Route this fresh frozen r23v2 package to `collatzproof` for narrow classification and one genuinely different sibling route. Ordinary zero-survivor mathematical failure is not a pause, compiler route, verifier route, auditor route, readiness route, integration route, state change, or root release.

# Bridge Status

Translation contracts:

- Source to A: total length-tagged encode, record-boundary rotations, fixed cut alignment, parse/index-sort/prime-sort/replay decoder. Full raw geometry retains all bytes but is artifact-sensitive; the root/b projection is lossy.
- Source to B: same encode/decode and ordinary Levenshtein metric. The delete/reinsert path proves cut closeness but has no target semantics.
- Source to C: full typed events are lossless; positive-kappa incidence is a metric projection whose information loss is witnessed by 7/23. Full recovery removes the incidence advantage.

Candidate tools/observations are separate from theorem connection: the total serializer/decoder, fresh complete rational matrices, corrected prefix rotation-list lemma, adjacent-cut edit lemma, and typed incidence gap are author-side `candidate-complete`. They do not close the decisive cut. No imported theorem or machine-ready finite obligation exists.

Frozen obligation DAG: OBL-UFR-R23-01 AND OBL-UFR-R23-02 AND OBL-UFR-R23-03 would imply the still-open `OBL-PD-CORE-R01-UNIFORM-FAMILY-REJECTION`. All three remain open. All r19-r22 obligations, canonical-core emptiness, N8 periodic and aperiodic branches, N8, N1 checkpoint totality, N4 scoped coverage, F1-X, F1, F0 and R remain open. The decisive cut is an exact nonartificial compiler metric plus incompatible arbitrary-source predicates plus exact target lifting.

Computation/certificate plan and TCB: exact arithmetic was used for author-side falsification only. A future finite candidate would require a frozen parser, source replay, cut/root/multiplicity check, complete metric/enumerator/ball/list replay, artifact-stripped recomputation, exact theorem hypotheses/constants, a separately established arbitrary-source reduction and an independent checker. Current diagnostics under `98_scratch/not_evidence` are explicitly not canonical evidence and authorize no verifier route.

Handoff: next independent role is `collatzproof` only for package/claim-scope classification and sibling routing. It receives no proposed independent mathematical verdict.

# Limitations and Nonclaims

`NO_MATHEMATICAL_CORRECTNESS_CLAIM` is made for candidate derivations, diagnostics, package validation, or this author-side zero-survivor result. No Collatz statement is established or refuted. Rational pseudocycles, the 47 trace, and corrected nonclosed prefixes are falsifiers, not nontrivial integer cycles.

The r23-v1 package is immutable failed-author provenance because its frozen F-R23-05 statement is false. Validator acceptance correctly assessed its package contract, not its mathematics. This r23v2 package independently recomputed its compiler diagnostics and corrected stress lemma; it does not silently promote other r23-v1 claims.

No universal no-go is claimed for coding, Hamming geometry, edit synchronization, distance distributions, list decoding or actual-prime representations beyond CODE-R23V2-A/B/C. No imported uniform theorem chain, finite reduction, machine-ready obligation, exact target descent, proof candidate, compiler authorization, verifier/audit/readiness authorization, integration, P3 admission, state mutation or root release exists.
