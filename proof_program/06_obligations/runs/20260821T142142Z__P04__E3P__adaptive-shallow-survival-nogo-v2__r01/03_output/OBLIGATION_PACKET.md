# Frozen symbolic obligation packet

```text
node_id_and_version: LEM-C-ADAPTIVE-SHALLOW-FACTORWISE-NOGO-v2
statement_type: symbolic no-go for a proof-method subclass
domain: positive odd integers under terminalized S_ODD; integers p>=1, L>=1
ordered_quantifiers: forall L>=1, forall p>=1 satisfying H=2^(L+1)<=ln(p+1)/(4 ln2), forall nonempty finite D subset {0,...,L} with L in D
map_or_relation: S_ODD(u)=(3u+1)/2^v2(3u+1)
definitions:
  C_{m,0}={odd y>=m}; for d>=1, C_{m,d}={odd y>=m:S_ODD^i(y)>=m for 1<=i<=d}
  c_{m,d}(r)=r-th increasing member of C_{m,d}
  Q_{m,d}(p)=product_{0<=r<p}(3+1/c_{m,d}(r))
  alpha_p=min{a in Z:2^a>3^p}
  H=2^(L+1), m=H-1
conclusion:
  for every d in D, m in C_{m,d} and 2^alpha_p<Q_{m,d}(p)
  and rho_p<E_p(m) for the displayed Route-D envelope
architectural_implication:
  a decision rule exhausted by the displayed Route-D envelope plus finitely many independently sorted actual-integer survival products of maximum depth L cannot exclude all candidate minima along any infinite period subsequence satisfying the depth inequality
strict_advantage:
  extends the known constant-depth obstruction to shallow adaptive finite-multiscale factorwise sieves; yields necessary L>=log_2 log p-O(1) for this subclass only
dependencies_and_hashes:
  P1 DISCOVERY_PACKET.md and ADVERSARIAL_FALSIFIER_REPORT.md, identities to be recorded in final manifest
required_bridges_and_statuses:
  exact Mersenne progression; order-statistic bound; elementary log inequality; alpha_p threshold comparison
acceptance_predicate:
  every displayed quantified implication is valid with constants/directions checked, and the architectural scope excludes all closure/order/divisibility/primitive-return predicates not present in the decision rule
narrow_implication:
  KILL-SUBCLASS only; no real cycle is constructed or excluded
known_falsifiers_and_obstructions:
  boundary L=1,p=65535,m=3; C_{m,0} convention; scope widening; necessary-vs-sufficient confusion
resource_budget:
  symbolic audit; tiny exact regression only
exactness_standard:
  integer identities and exact rational inequalities; no floating point evidence
target_verifier_and_exact_question:
  no machine verifier needed; independent Proof Auditor must decide exact symbolic validity and scope
scope_classification:
  method-class no-go, not E3P theorem
finite_to_infinite_bridge:
  symbolic quantification over all qualifying p,L; no finite scan used
excluded_scope:
  synchronized L=p Route E; exact joint closure/order/divisibility filters; unbounded-state mechanisms; E3A; raw Collatz root
```

## Candidate proof

Let `z_r=H(r+1)-1`. For `0<=i<=L`, direct induction gives

```text
S_ODD^i(z_r)=3^i 2^(L+1-i)(r+1)-1>=z_r.
```

For `i<L`, the next valuation is exactly one. Hence `z_r in C_{m,d}` for every `d<=L`. Therefore `c_{m,d}(r)<=z_r<H(r+1)` and

```text
ln(Q_{m,d}(p)/3^p)
 > sum_{r<p} ln(1+1/(3H(r+1)))
 >= sum_{r<p} 1/(4H(r+1))
 >= ln(p+1)/(4H)
 >= ln2.
```

The middle inequality uses `ln(1+x)>=3x/4` for `0<=x<=1/3`; the harmonic bound is `sum_{k=1}^p 1/k>=ln(p+1)`. Thus `Q_{m,d}(p)>2*3^p`. Since `3^p` is not a power of two, `2^alpha_p<2*3^p`, proving the survival-product conclusion.

Also `m+2r<H(r+1)`, so the same argument gives `E_p(m)>2>rho_p`. The witness passes the displayed Route-D envelope too.

This proof never asserts that the independently sorted survivors are the states of a cycle. That absence is exactly why the conclusion is a no-go for the relaxation rather than a Collatz-cycle theorem.

