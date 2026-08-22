# Publication map

This classification covers every current filesystem entry under the canonical proof-program root without modifying it.
The canonical root is represented publicly as `[LOCAL_PROJECT_ROOT]/proof_program`.

## Counts

| Classification | Files | Source bytes |
|---|---:|---:|
| `EXCLUDE` | 1764 | 63324588 |
| `MAIN_REPOSITORY` | 36 | 3004467 |
| `POINTER_ONLY` | 8804 | 6315833953 |
| `REDACT_AND_PUBLISH` | 853 | 5438040 |

## Deterministic routing

- The frozen release is the primary source for the main paper repository.
- First-party scientific outputs, source, tests, certificates, audits, handoffs, and safe governance records route to the public archive.
- Absolute local paths, private infrastructure coordinates, and third-party email addresses require redaction before copying.
- Run input copies and byte-identical duplicates are represented by hash pointers.
- Scratch trees, private prompts/contracts, operational state/logs, build artifacts, binaries, copied dependencies, and third-party full texts are excluded.
- The frozen source and public exports are not byte-identical or replay-identical after redaction and restructuring.

`REQUIRES_HUMAN_DECISION` is reserved for unresolved licensing/privacy ambiguity. No such row may pass the publication gate.
