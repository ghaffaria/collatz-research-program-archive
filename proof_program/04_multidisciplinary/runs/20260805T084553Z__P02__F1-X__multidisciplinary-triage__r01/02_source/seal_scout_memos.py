#!/usr/bin/env python3
"""Hash, timestamp, visibility-attest, and permission-seal all scout memo bytes."""

import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path


if len(sys.argv) != 2:
    raise SystemExit("usage: seal_scout_memos.py RUN_ROOT")

root = Path(sys.argv[1]).resolve()
validation = json.loads((root / "05_tests/scout_validation.json").read_text(encoding="utf-8"))
if validation.get("status") != "PASS" or validation.get("scout_count") != 6:
    raise SystemExit("scout validation did not pass")
identities = json.loads((root / "01_contract/scout_identities.json").read_text(encoding="utf-8"))["scouts"]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


sealed_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
seals = []
visibility = []
hash_lines = []
for index, identity in enumerate(identities):
    scout_id = identity["scout_id"]
    memo = root / f"03_output/memos/{scout_id}.md"
    raw = root / f"02_source/raw_scout_responses/{scout_id}.json"
    execution = json.loads((root / f"06_logs/scouts/{scout_id}/execution.json").read_text(encoding="utf-8"))
    preflight = json.loads((root / f"06_logs/scouts/{scout_id}/prompt_preflight.json").read_text(encoding="utf-8"))
    events = [json.loads(line) for line in (root / f"06_logs/scouts/{scout_id}/events.jsonl").read_text(encoding="utf-8").splitlines() if line]
    thread_id = next(event["thread_id"] for event in events if event.get("type") == "thread.started")
    words = len(re.findall(r"\S+", memo.read_text(encoding="utf-8")))
    if not 700 <= words <= 1300:
        raise SystemExit(f"canonical memo word budget outside accepted approximate range: {scout_id}={words}")
    memo_record = {
        "scout_id": scout_id,
        "memo_id": identity["memo_id"],
        "lens_id": identity["lens_id"],
        "memo_path": str(memo),
        "memo_size_bytes": memo.stat().st_size,
        "memo_sha256": sha256(memo),
        "canonical_word_count": words,
        "raw_response_path": str(raw),
        "raw_response_sha256": sha256(raw),
        "card_sha256": identity["card_sha256"],
        "schema_sha256": identity["schema_sha256"],
        "sealed_at_utc": sealed_at,
        "immutable_after_seal": True,
    }
    seals.append(memo_record)
    hash_lines.append(f"{memo_record['memo_sha256']}  {memo.relative_to(root).as_posix()}")
    visibility.append(
        {
            "scout_id": scout_id,
            "thread_id": thread_id,
            "batch": 1 if index < 3 else 2,
            "fresh_ephemeral_context": True,
            "filesystem_policy": "zero-read (:root deny)",
            "common_manifest_sha256": "87c0354d2cbe8d6ef4b313da300c0caba3caed1d7a959762d8634f3a1247aec1",
            "common_record_count": 29,
            "own_card_sha256": identity["card_sha256"],
            "role_skill_tree_sha256": "591e67406fa57d5b98c11e54b77129c46c52ab1478dc30f70eee59587b6c980f",
            "prompt_sha256": execution["prompt_sha256"],
            "p1_research_artifacts_visible": False,
            "peer_cards_or_memos_visible": False,
            "synthesis_or_audit_visible": False,
            "completed_external_action_items": execution["completed_external_action_items"],
            "injected_p1_hits": preflight["injected_p1_hits"],
            "injected_peer_card_hits": preflight["injected_peer_card_hits"],
            "platform_instruction_tcb": preflight["platform_instruction_tcb"],
        }
    )

(root / "03_output/memo_seals.json").write_text(
    json.dumps({"schema_version": "collatz-p2-memo-seals/v1", "sealed_at_utc": sealed_at, "memos": seals}, indent=2, sort_keys=True) + "\n",
    encoding="utf-8",
)
(root / "03_output/memo_hashes.sha256").write_text("\n".join(hash_lines) + "\n", encoding="utf-8")
(root / "03_output/context_visibility_ledger.json").write_text(
    json.dumps({"schema_version": "collatz-p2-context-visibility/v1", "scouts": visibility, "shared_model_correlation_limit": True, "provider_side_context_correlation_not_locally_attestable": True}, indent=2, sort_keys=True) + "\n",
    encoding="utf-8",
)

for path in list((root / "03_output/memos").glob("*.md")) + list((root / "02_source/raw_scout_responses").glob("*.json")) + list((root / "06_logs/scouts").glob("*/*")) + [root / "03_output/memo_seals.json", root / "03_output/memo_hashes.sha256", root / "03_output/context_visibility_ledger.json"]:
    if path.is_file():
        path.chmod(0o444)
