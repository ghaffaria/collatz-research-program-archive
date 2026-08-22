# Replay-scope application note

This note applies the existing `collatz-common-input/v1` schema and frozen governance. It is not a new policy.

1. The predecessor `00_input/inherited_sources.sha256` ledger is historical evidence identified by path, size and SHA-256 in the predecessor replay classification.
2. Its honest current replay is `42/46 PASS`; the exact four failures are the four mutable governance state/registry paths.
3. Those four live paths may continue to evolve through authorized state transitions. Their earlier observed identities are evidence, not a required baseline.
4. The accepted attempt-01 run-local copies are immutable historical snapshots and are the only state/registry bytes admitted as successor replay-critical dependencies.
5. The live paths and historical inherited-sources ledger are absent from the successor common manifest and successor replay-critical dependency ledger.
6. Other frozen predecessor packages and explicitly hash-pinned external artifacts retain their exact identity checks. Writable external references are disclosed by the permission scan; a byte mismatch remains a failure.
7. The existing `scope` field distinguishes controller replay-only dependencies from P1-visible sanitized inputs. No `replay_mode` field or parallel schema is introduced.

