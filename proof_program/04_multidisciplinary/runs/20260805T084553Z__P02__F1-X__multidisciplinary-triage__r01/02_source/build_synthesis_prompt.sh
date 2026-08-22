#!/bin/zsh
set -eu

if [[ $# -ne 6 ]]; then
  print -u2 'usage: build_synthesis_prompt.sh RUN_ROOT COMMON_MANIFEST INPUT_VALIDATION SKILL_ROOT OUTPUT MEMO_SEALS'
  exit 64
fi

p2_syn_root=$1
p2_syn_manifest=$2
p2_syn_validation=$3
p2_syn_skill=$4
p2_syn_output=$5
p2_syn_seals=$6

emit_file() {
  local label=$1 path=$2 size sha
  size=$(/usr/bin/stat -f '%z' "$path")
  sha=$(/usr/bin/shasum -a 256 "$path" | /usr/bin/awk '{print $1}')
  /usr/bin/printf '\n===BEGIN_FILE label=%s size=%s sha256=%s path=%s===\n' "$label" "$size" "$sha" "$path"
  /bin/cat "$path"
  /usr/bin/printf '\n===END_FILE label=%s===\n' "$label"
}

python3 - "$p2_syn_seals" <<'PY'
import hashlib,json,sys
from pathlib import Path
data=json.loads(Path(sys.argv[1]).read_text())
for item in data['memos']:
 p=Path(item['memo_path'])
 if hashlib.sha256(p.read_bytes()).hexdigest()!=item['memo_sha256'] or p.stat().st_size!=item['memo_size_bytes']:
  raise SystemExit('sealed memo identity mismatch: '+item['scout_id'])
PY

{
  /usr/bin/printf '%s\n' 'COLLATZ SEALED P2 NON-INTEGRATIVE SYNTHESIS BYTE FRAME v1'
  emit_file 'SYNTHESIS_ROLE_PROMPT' "$p2_syn_root/01_contract/synthesis_role_prompt.md"
  emit_file 'SYNTHESIS_OUTPUT_SCHEMA' "$p2_syn_root/01_contract/synthesis_output_schema.json"
  emit_file 'COMMON_INPUT_MANIFEST' "$p2_syn_manifest"
  /usr/bin/jq -r '.records[] | [.artifact_id,.absolute_path] | @tsv' "$p2_syn_validation" |
  while IFS=$'\t' read -r artifact_id artifact_path; do emit_file "COMMON_${artifact_id}" "$artifact_path"; done
  /usr/bin/find "$p2_syn_skill" -type f ! -type l -print0 | /usr/bin/sort -z |
  while IFS= read -r -d '' skill_path; do
    skill_rel=${skill_path#"$p2_syn_skill"/}
    emit_file "ROLE_SKILL_${skill_rel}" "$skill_path"
  done
  emit_file 'SEALED_MEMO_LEDGER' "$p2_syn_seals"
  emit_file 'SEALED_MEMO_HASHES' "$p2_syn_root/03_output/memo_hashes.sha256"
  for memo_path in "$p2_syn_root"/03_output/memos/*.md; do
    emit_file "SEALED_MEMO_$(/usr/bin/basename "$memo_path" .md)" "$memo_path"
  done
} > "$p2_syn_output"
