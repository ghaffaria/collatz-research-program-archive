# DECISION-0013 — P8 PIIS r02 readiness open cut routing to fresh N8 discovery

Date: `2026-08-06`

Status: `ACCEPTED_READINESS_OPEN_CUT_REROUTE_TO_FRESH_P1_N8_DISCOVERY`

Authority: prospective autonomous transition under `DECISION-0003` and `AUTONOMY_CONTRACT.json`.

## 1. Exact predecessor and classification

The predecessor task is `t_31af29fd`, run
`20260806T205724Z__P08__F1-X__piis-r02-narrow-audit-readiness__r02`. Its exact controller
observation is frozen at:

```text
00_governance/automation/history/P8_PIIS_R02_READINESS_OPEN_CUT_t_31af29fd.json
sha256=eb1759641064e843b2771cc72c1b1b1cf7c9eea6105057883d4d128efef490b0
```

The predecessor summary and exact downstream question are imported there verbatim. The incoming
immutable request has SHA-256
`b5e4fe84cd1e24030931c51adb7d5dd43951c068def436a91d4e4e25f2602af2` and validates against the
transition-request schema and autonomy-contract role and budget constraints.

The P8 r02 manifest has SHA-256
`a448908b750a66240b3ceddec57186604f680a91fa95d73252cafe1dd1f9b23b`; its sidecar has SHA-256
`0ad886a8a9f2f973b44531cd2212ef722fc7b5d049c17dac72cdcb30ec722b56`; and its post-freeze replay is
`PASS` at SHA-256 `cefd0ef56eb25669d7a52aa36daa38bba6fa3b553df813dab36e61d5502e886f`.
A fresh controller replay checked all ten manifest entries and the sidecar. This establishes artifact
identity and route admissibility only, not mathematical correctness.

The fixed outcome `READINESS_OPEN_CUT_PIIS_R02_N8` is classified `READINESS_OPEN_CUT`. It is not a
technical failure, not a refutation, not a certificate, not root logical closure, and not a hard stop.

## 2. Strongest surviving result and non-promotion

The readiness package preserves exactly six narrow `AUDIT_PASS` results at their frozen scopes:

1. `R02-C1/BL-PIIS-R02-01-TOTALIZED-EXACT-CYLINDER`;
2. `R02-C2/BL-PIIS-R02-02-TERMINAL-AWARE-EXACT-CYLINDER`;
3. `R02-C3/BL-PIIS-R02-03-DIAGONAL-STABILIZATION`;
4. `R02-C4/BL-PIIS-R02-04-INFINITE-TERMINALIZED-IMAGE`;
5. `N6_TO_N7_MINIMAL_FIXED_START_EDGE`; and
6. `N5A_N5B_ABSTRACT_CHAIN_TRANSLATION`.

Their strongest target-adjacent consequence is the local result N7: every fixed positive odd start
with an infinite nonterminal exact itinerary has unbounded excess `E_j`. These results remain
`valid-local-result` only. This decision does not upgrade them to a certificate, formalization,
universal target theorem, program proof candidate, or root result.

## 3. Decisive open cut

Route exactly this statement, without strengthening or weakening it:

```text
N8 / OBL-PIIS-R01-SUBCRITICAL-UNBOUNDED-IMAGE:
No scoped fixed positive odd integer has an infinite nonterminal exact itinerary
with E_j unbounded and 3^j*2^(j+E_j)<=10^j for every j>=1.
```

For a fixed positive odd start `n`, the exact notation is:

```text
m_0=n
m_k>1 for every k>=0                         [all-stage nonterminality]
a_k=v2(3m_k+1)
m_(k+1)=(3m_k+1)/2^a_k
A_j=sum_(0<=i<j) a_i
E_j=A_j-j
```

The active F1-X scope retains every lift `n=16q+r>1`, `q>=0`, `r in {7,11,15}`. A discovery
candidate may use a wider fixed-positive-odd statement only if the scoped all-lifts claim follows by
an explicit restriction; it may not replace all lifts by three representatives or by varying finite
starts.

N8 is selected because N7 closes only the bounded-`E` branch. N4, N2, N3, F1-X-to-F1 coverage, and
F0 remain separate downstream obligations and may not be absorbed into or silently assumed by N8.

## 4. Authorized next role and lineage

Route one fresh P1 discovery transition:

```text
semantic_lineage=P01/F1-X/n8-subcritical-unbounded-image-triage/r01
profile=collatzmind
required_skills=the-mind-of-a-mathematician,collatz-autonomous-proof-loop
prompt=00_governance/prompts/P1_F1X_N8_SUBCRITICAL_UNBOUNDED_IMAGE_DISCOVERY_R01_LAUNCH_PROMPT_FA.md
```

The role is discovery and falsification only. It may design representations, formulate bounded
candidate lemmas, kill routes, and return zero to two survivors. It may not compile, verify,
independently audit, assess readiness, formalize, integrate fields, perform external review, mutate
global state/registries, or release the root theorem.

## 5. Obstruction-first acceptance predicate

Admit three to six nonduplicate representations and select at most two survivors. Zero survivors is a
valid mathematical outcome. Every survivor must make all of the following explicit and pass its
cheapest decisive falsifier:

```text
one fixed positive odd start retained throughout
all-stage nonterminality retained as an independent predicate
E_j unbounded retained without replacing it by average drift or a bounded horizon
3^j*2^(j+E_j)<=10^j retained for every j>=1, not merely on a selected subsequence
all n=16q+r lifts retained for q>=0 and r in {7,11,15}
exact source/target objects and loss-accounted translation
strict theorem advantage over restating N8 or checkpoint totality
separate correctness, fixed-positive realizability, and N8 implication obligations
no minimum-representative or varying-start promotion
no finite, density, probability, genericity, compactness, or solver evidence promoted to universality
compatibility with every frozen PIIS obstruction and rejected route
```

Mandatory hostile cases include `(4,2)`, `(4,2,2,...)`, the all-ones chain, the varying-start family
`2^N-1`, the abstract periodic word `(1,1,3)^infinity`, terminal endpoint `1`, starts `7` and `23`,
and all residue lifts. In particular, `(1,1,3)^infinity` blocks the invalid implication
"unbounded `E` implies checkpoint exit" for abstract words; it does not settle N8 because it lacks a
fixed positive realization.

Do not revive finite-cylinder compactness without positive-image control, stabilization without the
all-stage terminal mask, pure congruence as a terminalized prefix, unbounded `E` as an exponential
rate theorem, finite-state plus bounded correction plus globally bounded block length, a uniform
checkpoint index, first-renewal forcing, minimum-representative reasoning, or
distributional-to-universal promotion unless a genuinely new hypothesis defeats the recorded witness
without weakening N8.

## 6. Evidence typing, TCB, and handoff

The discovery TCB is limited to exact frozen input bytes and hashes, exact integer/rational arithmetic
used in displayed derivations, explicitly stated definitions, and any small checker source included in
the run. Finite tests, package validation, hash agreement, model agreement, solver status, Lean
acceptance, heuristic plots, and statistical behavior are non-TCB for the universal statement.

A symbolic survivor returns to the controller for a fresh independent implication-audit decision. A
machine-ready obligation may return to the controller for a compiler decision. The discovery author
must not select or execute its own downstream certifier. A no-survivor outcome preserves every exact
obstruction and returns N8 for another sibling route. A technical abort returns the first exact failed
predicate. Every non-hard-stop outcome emits exactly one immutable controller request.

## 7. Fixed proof boundary

```text
p3_admissible=false
p3_started=false
integration_started=false
N8=open
N1-CHECKPOINT-TOTALITY=open
N4-SCOPED-DOMAIN-COVERAGE=open
F1-X=open
F1=open
R=open
proof_candidate=none
root_release_gate=FAIL
```

This decision authorizes exactly one fresh discovery transition. It neither proves the Collatz
conjecture nor reaches the external root-release gate.
