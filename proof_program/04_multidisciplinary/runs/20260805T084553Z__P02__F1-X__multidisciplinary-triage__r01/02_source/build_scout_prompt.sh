#!/bin/zsh
set -eu

if [[ $# -ne 7 ]]; then
  print -u2 'usage: build_scout_prompt.sh ROLE_PROMPT OUTPUT_SCHEMA CARD COMMON_MANIFEST INPUT_VALIDATION SKILL_ROOT OUTPUT'
  exit 64
fi

p2_role_prompt=$1
p2_output_schema=$2
p2_card=$3
p2_common_manifest=$4
p2_input_validation=$5
p2_skill_root=$6
p2_prompt_output=$7

emit_file() {
  local label=$1 path=$2 size sha
  size=$(/usr/bin/stat -f '%z' "$path")
  sha=$(/usr/bin/shasum -a 256 "$path" | /usr/bin/awk '{print $1}')
  /usr/bin/printf '\n===BEGIN_FILE label=%s size=%s sha256=%s path=%s===\n' "$label" "$size" "$sha" "$path"
  /bin/cat "$path"
  /usr/bin/printf '\n===END_FILE label=%s===\n' "$label"
}

{
  /usr/bin/printf '%s\n' 'COLLATZ SEALED P2 SCOUT BYTE FRAME v1'
  /usr/bin/printf '%s\n' 'The trusted coordinator validated every framed byte. Framing metadata is provenance, not mathematical evidence.'
  emit_file 'SCOUT_ROLE_PROMPT' "$p2_role_prompt"
  emit_file 'SCOUT_OUTPUT_SCHEMA' "$p2_output_schema"
  emit_file 'OWN_DISCIPLINE_CARD' "$p2_card"
  emit_file 'COMMON_INPUT_MANIFEST' "$p2_common_manifest"
  /usr/bin/jq -r '.records[] | [.artifact_id,.absolute_path] | @tsv' "$p2_input_validation" |
  while IFS=$'\t' read -r artifact_id artifact_path; do
    emit_file "COMMON_${artifact_id}" "$artifact_path"
  done
  /usr/bin/find "$p2_skill_root" -type f ! -type l -print0 | /usr/bin/sort -z |
  while IFS= read -r -d '' skill_path; do
    skill_rel=${skill_path#"$p2_skill_root"/}
    emit_file "ROLE_SKILL_${skill_rel}" "$skill_path"
  done
} > "$p2_prompt_output"
