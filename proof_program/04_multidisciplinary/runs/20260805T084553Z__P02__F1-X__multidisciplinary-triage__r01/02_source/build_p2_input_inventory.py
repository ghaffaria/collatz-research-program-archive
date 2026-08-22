#!/usr/bin/env python3
"""Combine common-input and role-tree validation into a frozen P2 inventory."""

import json
import sys
from pathlib import Path


if len(sys.argv) != 5:
    raise SystemExit("usage: build_p2_input_inventory.py MULTI_VALID AUDITOR_VALID INVENTORY SHA_LEDGER")

multi_path, audit_path, inventory_path, ledger_path = map(Path, sys.argv[1:])
multi = json.loads(multi_path.read_text(encoding="utf-8"))
audit = json.loads(audit_path.read_text(encoding="utf-8"))
if multi["overall"] != "PASS" or audit["overall"] != "PASS":
    raise SystemExit("input validation did not pass")
if multi["records"] != audit["records"]:
    raise SystemExit("common record replays differ across role validation")
inventory = {
    "schema_version": "collatz-p2-frozen-input-inventory/v1",
    "source_manifest_path": multi["manifest_path"],
    "source_manifest_sha256": multi["manifest_sha256"],
    "common_record_count": multi["common_records_expected"],
    "total_common_bytes": multi["total_common_bytes"],
    "consumed_records": multi["records"],
    "role_skills": [multi["role_skill"], audit["role_skill"]],
    "overall": "PASS",
}
inventory_path.write_text(json.dumps(inventory, indent=2, sort_keys=True) + "\n", encoding="utf-8")
lines = [f"{record['actual_sha256']}  {record['actual_size_bytes']}  {record['absolute_path']}" for record in multi["records"]]
for skill in inventory["role_skills"]:
    lines.append(f"{skill['actual_tree_sha256']}  TREE  {skill['absolute_path']}")
ledger_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
