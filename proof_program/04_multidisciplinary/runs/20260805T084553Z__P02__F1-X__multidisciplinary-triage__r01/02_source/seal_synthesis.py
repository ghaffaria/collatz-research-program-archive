#!/usr/bin/env python3
"""Hash, timestamp, and permission-seal the validated synthesis bytes."""

import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


if len(sys.argv) != 2: raise SystemExit("usage: seal_synthesis.py RUN_ROOT")
root = Path(sys.argv[1]).resolve()
validation = json.loads((root / "05_tests/synthesis_validation.json").read_text(encoding="utf-8"))
if validation["status"] != "PASS": raise SystemExit("synthesis validation failed")


def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()


paths = sorted((root / "03_output/synthesis").glob("*")) + [root / "02_source/synthesis_response.json"]
records = [{"path": str(path), "size_bytes": path.stat().st_size, "sha256": sha(path)} for path in paths if path.is_file()]
sealed_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
seal_path = root / "03_output/synthesis/synthesis_seal.json"
seal_path.write_text(json.dumps({"schema_version":"collatz-p2-synthesis-seal/v1","sealed_at_utc":sealed_at,"immutable_after_seal":True,"artifacts":records}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
for path in paths + [seal_path] + list((root / "06_logs/synthesis").glob("*")):
    if path.is_file(): path.chmod(0o444)
