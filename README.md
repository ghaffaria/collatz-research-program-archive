# Collatz Research Program — Sanitized Public Archive

> The Collatz conjecture remains open.  
> This archive contains no proof candidate.  
> The strongest surviving outputs are local necessary conditions,
> method-class obstructions, and reproducible finite computations.  
> Internal agent audits are not human peer review.

This is a fresh, sanitized public export of a governed research program closed
on 2026-08-21. The immutable private/canonical source was not edited. The
archive preserves first-party scientific outputs, checks, audit decisions,
rejected routes, obstruction records, and safe governance context while
excluding private runtime state, prompts/contracts, logs, secrets, binaries,
scratch environments, duplicated evidence, and third-party full texts.

## What survived

- exact local identities and necessary conditions;
- a survival-sorted envelope and independently factorized method obstructions;
- finite computations and their verification records;
- explicit failed routes, supersession decisions, and scope warnings;
- a complete source-file classification and public redaction/exclusion ledger.

The strongest review draft and hardened public verifier live in the companion
repository: [collatz-survival-sorted-envelopes](https://github.com/ghaffaria/collatz-survival-sorted-envelopes).

## How to read this archive

Start with [ARCHIVE_SCOPE.md](ARCHIVE_SCOPE.md), [STATUS.md](STATUS.md), and
[catalog/CATALOG.md](catalog/CATALOG.md). The sanitized historical tree is under
`proof_program/`. Hashes of source bytes in the inventory refer to the frozen
canonical input; public hashes refer to sanitized/repaired output bytes.

Historical files may use superseded terms. In particular, “false positive” in
a necessary-condition discussion means only an explicit candidate that passes
the relaxation; it does not mean a proven non-cycle or a counterexample to the
Collatz conjecture. See [HISTORICAL_TERMINOLOGY.md](HISTORICAL_TERMINOLOGY.md).

## Verify the public bytes

Python 3.9 or later is sufficient:

```sh
python3 code/verify_manifest.py . PUBLIC_MANIFEST.json
shasum -a 256 -c PUBLIC_MANIFEST.sha256
python3 -m unittest discover -s tests -v
```

Embedded run manifests describe pre-redaction historical bytes; use the
top-level public manifest for this sanitized repository.

## Publication boundary

No arXiv or journal submission was made. Publication of this archive does not
establish novelty, correctness by human peer review, or progress on the root
Collatz claim. The archive is a reviewable scientific record, not a proof.

## Licenses

Original documentation is offered under CC BY 4.0 and original code under MIT;
see [LICENSE](LICENSE) and [docs/LICENSE.md](docs/LICENSE.md). Third-party works
are not relicensed or redistributed merely because they are cited.
