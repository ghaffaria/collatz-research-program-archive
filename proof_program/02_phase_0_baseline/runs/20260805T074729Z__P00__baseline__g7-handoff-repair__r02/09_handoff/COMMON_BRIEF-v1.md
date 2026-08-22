# COMMON_BRIEF-v1

- Brief ID: `COLLATZ-P1P2-COMMON-BRIEF-v1-r02`
- Source run: `20260805T074729Z__P00__baseline__g7-handoff-repair__r02`
- Parent frozen baseline: `20260804T153207Z__P00__baseline__target-dag-lock__r01`
- Consumption rule: future P1 and P2 must consume the identical `COMMON_INPUT_MANIFEST-v1.json` bytes and SHA-256.
- Seal rule: this is a new run-scoped v1 repair instance explicitly authorized for G7. It does not alter r01. After this run is frozen, any further correction requires a successor brief instance in a new run.
- Repair scope: handoff schema/identity only; theorem, maps, DAG, statuses, prompts, budgets, leakage rules, and objective are unchanged.
- Literature cutoff: `2026-08-03`; no live-source freshness is implied.
- Current root state: `R=open`; proof candidate `none`; imported root release gate `FAIL`.

## Locked theorem

On `Z_{>0}`, define the raw map

```text
C(n)=n/2 if n is even; C(n)=3n+1 if n is odd.
C^0(n)=n; C^(k+1)(n)=C(C^k(n)).
```

Target:

```text
R: ∀ n>0, ∃ k≥0 : C^k(n)=1.
```

Negation:

```text
¬R: ∃ n>0, ∀ k≥0 : C^k(n)≠1.
```

Terminal means finite hitting of 1 under the raw map. Shortcut, odd-only, residue, graph, probabilistic, or solver models require separate, explicit bridges back to this statement.

## Frozen baseline

- `R` is open and no root proof candidate is present.
- Route `F` is open at `F1`; exact residual `F1-X` covers every lift of `{7,11,15} mod 16`.
- `L13/16` has imported frozen local statuses only: Verifier `verified-exact-certificate`, Auditor `valid-local-result`, Readiness local `certificate-verified`. It does not close `F1` or `R`.
- Route `E` is open at both `E1` and `E2`.
- Direct route `D` has no candidate.
- `P6` counting-to-forward-coverage is an unscoped research bridge outside the live DAG.
- deterministic minimum-CRT representative transitions are refuted in their historical scope.
- the exact finite-state + bounded-correction + globally bounded-block architecture for `log n+U(s)` is strategy-blocked by the registered `2^N-1` obstruction; this does not refute all ranking methods or `F1-X`.
- current compiler skill is not production-proven; frozen retest package verdict is `reproducibility-failure/FAIL` because a documented invocation was omitted (`87` actual versus `86` declared).

## Common research question

Which **one precise, falsifiable sub-obligation, bridge, or obstruction** should be frozen next to maximize information about the live proof DAG, with priority evidence currently favoring obstruction-first triage of `F1-X` but with `E`, scoped `P6`, and a genuinely direct `D` candidate kept as explicit alternatives?

The recommended bounded objective is not “prove Collatz” or even “prove F1-X.” It is to produce or kill one versioned mechanism, bridge, or subnode with an exact statement and acceptance predicate.

## Mandatory adversarial constraints

Every applicable candidate must confront: `2^N-1`; multiple lifts of one residue; representative-versus-class semantics; successor completeness and transition soundness; terminal/well-founded and finite-to-infinite bridges; overflow/truncation/sign; duplicate/missing edges; min/max and sentinel errors; `NaN`/`Inf` and exact versus floating arithmetic; formal/human theorem alignment; parity-word/path realizability; original-start descent; density/probability/almost-all versus universal quantifiers; cycles versus unbounded nonperiodic orbits; inverse abundance versus forward coverage; admissible image versus junk states; and raw/shortcut/odd-only alignment.

## P1 prompt — locked before execution

> You are the sealed P1 discovery role. Read only the exact files permitted by `COMMON_INPUT_MANIFEST-v1.json`. Do not inspect P2 outputs, other task contexts, or any desired verdict. Lock the target and classify morphology before proposing mechanisms. Run obstruction-first analysis in exactly four packets: `F_first_descent`, `E_failure_modes`, `D_direct_or_new`, and `X_exploratory_nonroute`. For every candidate state its exact advantage, definitions, dependencies, bridge deficit, strongest fast falsifier, applicable adversarial checks, sub-DAG, rejected alternatives, and `pursue/rework/kill` decision. Use only Phase-0 discovery vocabulary. Do not claim proof, verification, certificate acceptance, machine checking, readiness, or a root implication. Seal all four outputs and a hash ledger before learning anything from P2.

P1 limits: at most three surviving representations per branch, at least one obstruction/falsifier per candidate, at most 1,500 words per branch excluding exact statements/tables, at most three concurrent subagents, and no open-ended “continue searching” terminal task.

## P2 specialist prompt — locked before panel selection

> You are one sealed multidisciplinary scout. You receive only `COMMON_BRIEF-v1`, the exact common input manifest, hash-pinned raw inputs, and one discipline card selected before dispatch. You may not inspect P1, peer memos, synthesis, desired conclusions, or later state. Produce an independent memo that gives definitions, assumptions, the discipline’s exact contribution, its sharpest limitation/obstruction, one falsifier, one candidate proof obligation if justified, forbidden-inference checks, and rejected candidates. Separate theorem, experiment, heuristic, and analogy. Do not integrate disciplines, claim proof/verification, or infer a universal Collatz result from finite/statistical evidence. Seal the memo; it cannot be revised after unseal.

P2 limits: 4–8 scouts total, approximately 800 words per memo plus exact definitions/obligations, no peer visibility, at most three concurrent scouts. Prompt, discipline card, model/runtime/context policy, latency, budget, rejected candidates, leakage check, and token/cost must be logged; unavailable values are exactly `not-observable-from-agent-harness`.

## P2 synthesis prompt — locked

> In a fresh context, read only the sealed memo bytes named by their final hash plus this common packet. Produce a non-integrative comparison: agreements, conflicts, differing definitions/assumptions, distinct gaps, falsifiers, and priorities. Do not invent a hybrid model or reopen any memo. Seal the synthesis and its input ledger.

## P2 post-seal audit prompt — locked

> In a new independent Auditor context, read the fixed common packet, all sealed memos, and the sealed non-integrative synthesis read-only. Check map definitions, domains, quantifiers, evidence labels, root implications, leakage, and forbidden inferences. Do not integrate fields, repair text, request memo revisions, or extend scope. Freeze the report and input hashes.

## Visibility and leakage policy

1. P1 and P2 share only this brief, the same common manifest, and hash-pinned raw inputs.
2. P1 sees no P2 material until all P1 and P2 outputs are sealed.
3. A P2 scout sees no P1, peer, synthesis, or desired verdict.
4. Specialist prompts and discipline cards are frozen before dispatch; selection occurs later but cannot alter this brief.
5. After seal, no author may revise a memo/packet. A correction creates a successor version and retains the failed bytes.
6. Leakage checks record attempted path access, inherited conversation context policy, and all permitted inputs.
7. Shared model/training-corpus limitations are disclosed; agreement is not verification.

## Acceptance for seal

P1: four required branch packets plus hash ledger, target lock, morphology, obstruction ledger, representation comparison, sub-DAGs, and decisions.

P2: all independent memo packets sealed; input/output identities complete; non-integrative synthesis sealed; fresh post-seal audit frozen; unavailable harness values explicitly marked, not guessed.

Neither phase may promote a claim. P3 receives hash-pinned survivor packets, synthesis, audit, and selected raw memos/candidates. If no genuine cross-field interaction survives the deletion test, P3 must emit a hashed `no-genuine-integration-bypass` rather than deadlock or simulate integration.

## Hard stop inherited from Phase 0

This common brief is prepared only. P1 and P2 are not executed in the source chat/run. Execution requires a new explicit user instruction.

