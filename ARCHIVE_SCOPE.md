# Archive scope

## Source and preservation model

The input was the read-only canonical tree at the 2026-08-21 closure. Every
regular file was hashed and classified before copying. The public export is a
new namespace; it is not byte-identical to the canonical source because host
paths and other private data were redacted and public-facing clarifications
were added.

## Included

- first-party mathematical notes, formal statements, code, tests, certificates,
  audits, handoffs, readiness records, obstruction pointers, and rejected-route
  records with scientific or governance value;
- a compact catalog of the strongest surviving claims and explicit exclusions;
- closure reports and machine-readable provenance;
- the full publication inventory plus redaction and exclusion ledgers.

## Excluded or represented only by a pointer/hash

- agent-memory dumps, internal prompts and contracts, raw workshop transcripts,
  cumulative runtime snapshots, process state, logs, credentials, and private
  infrastructure coordinates;
- scratch environments, caches, compiled binaries, dependencies, temporary
  builds, `.DS_Store`, AppleDouble files, and symbolic links;
- byte-identical duplicates and very large raw indices whose scientific content
  is represented by normalized summaries or hashes;
- downloaded third-party PDFs, repositories, and full texts without an explicit
  redistribution basis.

No row was published under an unresolved `REQUIRES_HUMAN_DECISION`
classification. The CSV ledgers are the authoritative file-by-file record.

## Integrity semantics

`original_sha256` authenticates the frozen canonical input bytes.
`public_sha256` authenticates the corresponding sanitized or repaired public
file where one exists. Historical manifests embedded inside `proof_program/`
authenticate their original runs; they are provenance records and are not
expected to validate against redacted public copies. `PUBLIC_MANIFEST.json`
authenticates this public repository itself.

