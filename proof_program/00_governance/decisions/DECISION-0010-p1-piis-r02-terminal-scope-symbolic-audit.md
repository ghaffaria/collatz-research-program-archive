# DECISION-0010 — P1 PIIS r02 terminal-scope author revision routing to fresh symbolic audit

Date: `2026-08-06`

Status: `ACCEPTED_FOR_VERSIONED_NARROW_SYMBOLIC_AUDIT`

Authority: prospective autonomous transition under `DECISION-0003` and `AUTONOMY_CONTRACT.json`.

## 1. Exact predecessor and classification

The predecessor task is `t_d7fa65ad`, run
`20260806T184214Z__P01__F1-X__positive-integer-image-separator-triage__r02`.
Its exact controller observation is frozen at
`00_governance/automation/history/P1_PIIS_R02_AUTHOR_REVISION_t_d7fa65ad.json`.
The task summary and requested independent-audit question are imported there verbatim.

The package manifest has SHA-256
`ba60e356a45805824145bd2e1342a12017855fb098cde7c5e65d5477fa001197`;
the manifest sidecar has SHA-256
`d3150a2e69b5eb77bb2649ec452d5080b051045b85afa5b2c3ec83ab8d5df8be`;
and the post-freeze replay is `PASS` with SHA-256
`fdc0d3355ec736d3d8c7e2721ee2754948d5367fa1301621d2c010770f027eb5`.
The outcome-neutral package validator returned `ACCEPT`.

A fresh controller replay checked all 16 manifest entries, all 30 frozen source identities,
19 final regular files, file/directory modes, and the request identity. A fresh execution of the
frozen exact regression script again returned `PASS` for 7,140 terminal-filter checks and 336
nesting checks. These results establish artifact identity and finite regression behavior only;
they do not establish mathematical correctness.

The predecessor outcome `P1_AUTHOR_REVISION_CANDIDATE_READY` is classified `GO` only to a fresh
independent narrow symbolic audit. It is not a machine-ready obligation, certificate, verifier
report, audited implication, readiness result, or closure of a target-reaching cut.

## 2. Preservation and canonical indexes

The r02 discovery/author run remains frozen in place. It is not edited, moved, duplicated, or
promoted. Its obstruction and rejected-route bytes remain canonical in that run and are indexed
only by the new immutable pointers:

```text
90_obstructions/OBS-P1-F1X-PIIS-R02.pointer.json
91_rejected_routes/REJECT-P1-F1X-PIIS-R02.pointer.json
```

The P1 r01 and P7 r01 packages, their decisions, histories, pointers, counterexamples, and partial
audit statuses remain unchanged. The r02 revision does not erase the r01 failures; it proposes
separately typed replacement statements for fresh audit.

## 3. Why the next role is the proof auditor

The r02 package is explicitly symbolic and contains no finite certificate, machine-ready
acceptance predicate, solver artifact, Lean source, or verifier question. `RUN_PROTOCOL.md` routes
a symbolic candidate without a machine artifact directly to a fresh Proof Auditor. Therefore the
next profile is `collatzauditor` with `collatz-proof-auditor`; Compiler, Certificate Verifier,
Readiness, P3 integration, and external review are not admissible in this transition.

The author, controller, and auditor remain distinct. The new auditor receives exact frozen bytes
and hashes, no desired verdict, and no authority to repair the candidate in place.

## 4. Frozen r02 symbolic-audit obligation

A fresh independent auditor must assess, without strengthening their domains, all four r02
candidate statements:

1. `BL-PIIS-R02-01-TOTALIZED-EXACT-CYLINDER`: both directions of the exact totalized cylinder for
   every positive valuation word and positive integer start, including positivity, oddness,
   intermediate exact valuations, and modulus `2^(A_j+1)`.
2. `BL-PIIS-R02-02-TERMINAL-AWARE-EXACT-CYLINDER`: the terminalized length-`j` prefix equals the
   totalized congruence class intersected with `tilde m_k(n)!=1` exactly for `0<=k<j`; endpoint
   `tilde m_j=1` is allowed and no later valuation is inferred.
3. `BL-PIIS-R02-03-DIAGONAL-STABILIZATION`: compatibility, nesting, cofinal modulus growth,
   diagonal positivity/oddness, and both directions of eventual least-residue stabilization as a
   pure `Z_2` membership statement, with no terminal conclusion.
4. `BL-PIIS-R02-04-INFINITE-TERMINALIZED-IMAGE`: eventual stabilization together with independent
   all-stage nonterminality is equivalent to generation of the infinite terminalized exact word.

The auditor must separately test the corrected DAG annotation:

```text
N6-NEW-UNBOUNDED-STATE-INVARIANT
=> N7-BOUNDED-EXCESS-BAD-IMAGE-EXCLUSION
```

on fixed positive odd starts, while reserving N5A/N5B for abstract-compatible-chain translation.
It must not silently promote the author-side label on N7. The imported P7 r01 statuses remain
fixed only as follows: C3 is `AUDIT_PASS` on fixed positive odd starts; C4 is `AUDIT_PASS` only as
the exact checkpoint/excess identity.

Mandatory hostile cases are `(4,2)`, `(4,2,2,...)`, the all-ones inverse limit `-1`, the varying
starts `2^N-1`, `(1,1,3)^infinity`, terminal endpoint handling, and all lifts of residues
`{7,11,15}`. The auditor must report the earliest failed predicate for every non-pass claim and
the strongest surviving narrow formulation.

Allowed package outcomes are a fixed narrow pass, a fixed partial pass with exact failures, a fixed
failure with exact counterexample/predicate, or an exact technical abort. Every non-hard-stop
outcome returns to the controller through one immutable request.

## 5. Decisive open cut and fixed proof boundary

Even if every r02 statement survives audit, the decisive open cut remains:

```text
N8 / OBL-PIIS-R01-SUBCRITICAL-UNBOUNDED-IMAGE:
exclude a scoped fixed positive odd infinite nonterminal exact itinerary for which
E_j is unbounded while 3^j*2^(j+E_j)<=10^j for every j.
```

The following remain fixed:

```text
p3_admissible=false
p3_started=false
integration_started=false
N8=open
N1-CHECKPOINT-TOTALITY=open
F1-X=open
F1=open
R=open
proof_candidate=none
root_release_gate=FAIL
```

This decision authorizes one independent symbolic-audit transition only. It neither proves the
Collatz conjecture nor authorizes root release.
