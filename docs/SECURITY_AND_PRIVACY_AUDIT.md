# Security and privacy publication gate

Date: 2026-08-22  
Scope: every non-Git file in the sanitized public archive.

## Passed local checks

- 11,457 canonical source files were hashed and classified before copying;
- 853 selected first-party files were routed through the sanitizer;
- 10,568 files were excluded or represented only by a pointer/hash;
- no unresolved `REQUIRES_HUMAN_DECISION` row was published;
- no high-signal cloud/API token, private key, credential URI, bearer value,
  private IPv4 address, non-author email, `.env`, database, raw log, symbolic
  link, AppleDouble file, or file larger than 10 MB remains;
- automation contracts/runtime state, operational repair histories, internal
  worker contracts, host-environment records, and `.lake/build` outputs are
  excluded and retained only by source hash where appropriate;
- no concrete local-user path remains; operational path schemas are represented
  only by source hashes in the exclusion ledger;
- the top-level manifest verifier rejects tampering, unsafe paths and sidecars,
  and symbolic links;
- GitHub Actions permissions are read-only and the checkout action is pinned by
  full commit SHA.

Historical files are archival records, not automatically trusted executable
instructions. Embedded manifests authenticate original pre-redaction runs; the
top-level public manifest authenticates the sanitized public bytes.

## Tool limitation

An optional Codex Security Deep Scan could not start because its parent session
did not provide the managed filesystem permission profile required for a
read-only worker. It was not retried and is not represented as a PASS. The gate
therefore relies on deterministic multi-pattern scans, allow/deny filename and
file-type checks, complete publication ledgers, exact manifest tests, and final
Git/index/archive inspection.

This gate does not certify mathematical correctness, novelty, or peer review.
