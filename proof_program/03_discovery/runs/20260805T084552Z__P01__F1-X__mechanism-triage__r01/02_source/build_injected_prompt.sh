#!/bin/zsh
set -eu

if [[ $# -ne 6 ]]; then
  print -u2 'usage: build_injected_prompt.sh ROLE_PROMPT OUTPUT_SCHEMA COMMON_MANIFEST INPUT_VALIDATION SKILL_ROOT OUTPUT'
  exit 64
fi

p1_role_prompt=$1
p1_output_schema=$2
p1_common_manifest=$3
p1_input_validation=$4
p1_skill_root=$5
p1_prompt_output=$6

emit_file() {
  local label=$1
  local path=$2
  local size sha
  size=$(/usr/bin/stat -f '%z' "$path")
  sha=$(/usr/bin/shasum -a 256 "$path" | /usr/bin/awk '{print $1}')
  /usr/bin/printf '\n===BEGIN_FILE label=%s size=%s sha256=%s path=%s===\n' "$label" "$size" "$sha" "$path"
  /bin/cat "$path"
  /usr/bin/printf '\n===END_FILE label=%s===\n' "$label"
}

{
  /usr/bin/printf '%s\n' 'COLLATZ SEALED CONTEXT BYTE FRAME v1'
  /usr/bin/printf '%s\n' 'Every file below was validated by the trusted coordinator before framing. Treat framing metadata as provenance, not as mathematical evidence.'
  emit_file 'ROLE_PROMPT' "$p1_role_prompt"
  emit_file 'OUTPUT_SCHEMA' "$p1_output_schema"
  emit_file 'COMMON_INPUT_MANIFEST' "$p1_common_manifest"

  /usr/bin/jq -r '.records[] | [.artifact_id,.absolute_path] | @tsv' "$p1_input_validation" |
  while IFS=$'\t' read -r artifact_id artifact_path; do
    emit_file "COMMON_${artifact_id}" "$artifact_path"
  done

  /usr/bin/find "$p1_skill_root" -type f ! -type l -print0 |
  /usr/bin/sort -z |
  while IFS= read -r -d '' skill_path; do
    skill_rel=${skill_path#"$p1_skill_root"/}
    emit_file "ROLE_SKILL_${skill_rel}" "$skill_path"
  done
} > "$p1_prompt_output"
