#!/bin/zsh
set -eu

if [[ $# -ne 6 ]]; then
  print -u2 'usage: build_audit_prompt.sh RUN_ROOT COMMON_MANIFEST INPUT_VALIDATION AUDITOR_SKILL OUTPUT MEMO_SEALS'
  exit 64
fi
p2_aud_root=$1
p2_aud_manifest=$2
p2_aud_validation=$3
p2_aud_skill=$4
p2_aud_output=$5
p2_aud_memo_seals=$6

emit_file() {
  local label=$1 path=$2 size sha
  size=$(/usr/bin/stat -f '%z' "$path")
  sha=$(/usr/bin/shasum -a 256 "$path" | /usr/bin/awk '{print $1}')
  /usr/bin/printf '\n===BEGIN_FILE label=%s size=%s sha256=%s path=%s===\n' "$label" "$size" "$sha" "$path"
  /bin/cat "$path"
  /usr/bin/printf '\n===END_FILE label=%s===\n' "$label"
}

python3 - "$p2_aud_memo_seals" "$p2_aud_root/03_output/synthesis/synthesis_seal.json" <<'PY'
import hashlib,json,sys
from pathlib import Path
for ledger_path,key in ((Path(sys.argv[1]),'memos'),(Path(sys.argv[2]),'artifacts')):
 data=json.loads(ledger_path.read_text())
 for item in data[key]:
  path=Path(item.get('memo_path',item.get('path')))
  expected=item.get('memo_sha256',item.get('sha256'))
  if hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
   raise SystemExit('sealed input identity mismatch: '+str(path))
PY

{
  /usr/bin/printf '%s\n' 'COLLATZ SEALED P2 INDEPENDENT AUDIT BYTE FRAME v1'
  emit_file 'AUDITOR_ROLE_PROMPT' "$p2_aud_root/01_contract/auditor_role_prompt.md"
  emit_file 'AUDITOR_OUTPUT_SCHEMA' "$p2_aud_root/01_contract/auditor_output_schema.json"
  emit_file 'COMMON_INPUT_MANIFEST' "$p2_aud_manifest"
  /usr/bin/jq -r '.records[] | [.artifact_id,.absolute_path] | @tsv' "$p2_aud_validation" |
  while IFS=$'\t' read -r artifact_id artifact_path; do emit_file "COMMON_${artifact_id}" "$artifact_path"; done
  /usr/bin/find "$p2_aud_skill" -type f ! -type l -print0 | /usr/bin/sort -z |
  while IFS= read -r -d '' skill_path; do
    skill_rel=${skill_path#"$p2_aud_skill"/}
    emit_file "AUDITOR_SKILL_${skill_rel}" "$skill_path"
  done
  emit_file 'SEALED_MEMO_LEDGER' "$p2_aud_memo_seals"
  for memo_path in "$p2_aud_root"/03_output/memos/*.md; do emit_file "SEALED_MEMO_$(/usr/bin/basename "$memo_path" .md)" "$memo_path"; done
  emit_file 'SEALED_SYNTHESIS_LEDGER' "$p2_aud_root/03_output/synthesis/synthesis_seal.json"
  for synthesis_path in "$p2_aud_root"/03_output/synthesis/*; do
    [[ "$synthesis_path" == *'/synthesis_seal.json' ]] && continue
    emit_file "SEALED_SYNTHESIS_$(/usr/bin/basename "$synthesis_path")" "$synthesis_path"
  done
} > "$p2_aud_output"
