#!/bin/zsh
set -eu

if [[ $# -ne 3 ]]; then
  print -u2 'usage: run_isolated_synthesis.sh RUN_ROOT COMMON_MANIFEST INPUT_VALIDATION'
  exit 64
fi

p2_syn_run=$1
p2_syn_common=$2
p2_syn_input=$3
p2_syn_codex=/Applications/ChatGPT.app/Contents/Resources/codex
p2_syn_temp=$(/usr/bin/mktemp -d /private/tmp/collatz-p2-synthesis-sealed.XXXXXX)
p2_syn_home="$p2_syn_temp/codex-home"
p2_syn_cwd="$p2_syn_temp/empty-cwd"
p2_syn_prompt="$p2_syn_temp/prompt.bin"
/bin/mkdir -p "$p2_syn_home" "$p2_syn_cwd"
p2_syn_base=(
  --disable memories --disable multi_agent --disable multi_agent_v2
  --disable apps --disable plugins --disable skill_search --disable hooks
  --disable shell_snapshot --disable browser_use --disable computer_use
  --disable collaboration_modes --disable enable_fanout --disable multi_agent_mode
  -c 'web_search="disabled"' -c 'tools.view_image=false' -c 'mcp_servers={}'
)

p2_syn_initial=$(cd "$p2_syn_cwd" && /usr/bin/sandbox-exec -p '(version 1)(allow default)(deny network*)' /usr/bin/env -u CODEX_THREAD_ID -u CODEX_INTERNAL_ORIGINATOR_OVERRIDE -u CODEX_CI CODEX_HOME="$p2_syn_home" "$p2_syn_codex" "${p2_syn_base[@]}" debug prompt-input 'SEALED_P2_SYNTHESIS_PREFLIGHT')
p2_syn_skill_paths=()
while IFS= read -r skill_path; do [[ -n "$skill_path" ]] && p2_syn_skill_paths+=("$skill_path"); done < <(print -r -- "$p2_syn_initial" | /usr/bin/jq -r '.[]|select(.role=="developer")|.content[]?|select(.type=="input_text")|.text|select(startswith("<skills_instructions>"))' | /usr/bin/perl -ne 'while (/\(file: ([^)]+\/SKILL\.md)\)/g) { print "$1\n" }' | LC_ALL=C /usr/bin/sort -u)
p2_syn_skills='skills.config=['
p2_syn_sep=''
for skill_path in "${p2_syn_skill_paths[@]}"; do
  case "$skill_path" in *$'\n'*|*$'\r'*|*'"'*|*'\\'*) exit 98;; esac
  p2_syn_skills+="${p2_syn_sep}{path=\"${skill_path}\",enabled=false}"
  p2_syn_sep=,
done
p2_syn_skills+=']'
p2_syn_verified=$(cd "$p2_syn_cwd" && /usr/bin/sandbox-exec -p '(version 1)(allow default)(deny network*)' /usr/bin/env -u CODEX_THREAD_ID -u CODEX_INTERNAL_ORIGINATOR_OVERRIDE -u CODEX_CI CODEX_HOME="$p2_syn_home" "$p2_syn_codex" "${p2_syn_base[@]}" -c "$p2_syn_skills" debug prompt-input 'SEALED_P2_SYNTHESIS_VERIFY')
print -r -- "$p2_syn_verified" | /usr/bin/jq -e '[.[]|select(.role=="developer")|.content[]?|select(.type=="input_text")|.text|select(startswith("<skills_instructions>"))]|length==0' >/dev/null
p2_syn_platform_p1_hits=$(print -r -- "$p2_syn_verified" | /usr/bin/grep -E -c '20260805T084552Z__P01__F1-X__mechanism-triage__r01|03_discovery/runs/20260805T084552Z' || true)
[[ "$p2_syn_platform_p1_hits" -eq 0 ]] || exit 97

/usr/bin/install -m 600 [LOCAL_USER_HOME]/.codex/auth.json "$p2_syn_home/auth.json"
"$p2_syn_run/02_source/build_synthesis_prompt.sh" "$p2_syn_run" "$p2_syn_common" "$p2_syn_input" [LOCAL_USER_HOME]/.codex/skills/collatz-multidisciplinary "$p2_syn_prompt" "$p2_syn_run/03_output/memo_seals.json"
p2_syn_injected_p1_hits=$(/usr/bin/grep -E -c '20260805T084552Z__P01__F1-X__mechanism-triage__r01|03_discovery/runs/20260805T084552Z' "$p2_syn_prompt" || true)
[[ "$p2_syn_injected_p1_hits" -eq 0 ]] || exit 96

/usr/bin/jq -n \
  --argjson disabled_skill_count "${#p2_syn_skill_paths[@]}" \
  --arg initial_prompt_sha256 "$(print -rn -- "$p2_syn_initial" | /usr/bin/shasum -a 256 | /usr/bin/awk '{print $1}')" \
  --arg verified_prompt_sha256 "$(print -rn -- "$p2_syn_verified" | /usr/bin/shasum -a 256 | /usr/bin/awk '{print $1}')" \
  --argjson platform_p1_hits "$p2_syn_platform_p1_hits" --argjson injected_p1_hits "$p2_syn_injected_p1_hits" \
  '{schema_version:"collatz-p2-synthesis-preflight/v1",disabled_model_visible_skills:$disabled_skill_count,remaining_skill_instruction_blocks:0,initial_prompt_sha256:$initial_prompt_sha256,verified_prompt_sha256:$verified_prompt_sha256,network_during_preflight:"denied-by-Seatbelt",platform_p1_hits:$platform_p1_hits,injected_p1_hits:$injected_p1_hits,memo_count:6,memos_presealed:true,audit_visible:false,status:"PASS"}' \
  > "$p2_syn_run/06_logs/synthesis/prompt_preflight.json"

p2_syn_prompt_sha=$(/usr/bin/shasum -a 256 "$p2_syn_prompt" | /usr/bin/awk '{print $1}')
p2_syn_prompt_size=$(/usr/bin/stat -f '%z' "$p2_syn_prompt")
p2_syn_started=$(/bin/date -u '+%Y-%m-%dT%H:%M:%SZ')
set +e
/usr/bin/env -u CODEX_THREAD_ID -u CODEX_INTERNAL_ORIGINATOR_OVERRIDE -u CODEX_CI CODEX_HOME="$p2_syn_home" \
  "$p2_syn_codex" -a never "${p2_syn_base[@]}" -c "$p2_syn_skills" \
  -c 'shell_environment_policy.inherit="none"' -c 'shell_environment_policy.ignore_default_excludes=false' \
  -c 'default_permissions="zeroread"' -c 'permissions.zeroread.description="No model-controlled filesystem access"' -c 'permissions.zeroread.filesystem={":root"="deny"}' \
  -m gpt-5.6-sol -c 'model_reasoning_effort="xhigh"' exec --ephemeral --ignore-user-config --ignore-rules --skip-git-repo-check --json -C "$p2_syn_cwd" \
  --output-schema "$p2_syn_run/01_contract/synthesis_output_schema.json" -o "$p2_syn_temp/response.json" - < "$p2_syn_prompt" \
  > "$p2_syn_temp/events.jsonl" 2> "$p2_syn_temp/stderr.log"
p2_syn_exit=$?
set -e
p2_syn_finished=$(/bin/date -u '+%Y-%m-%dT%H:%M:%SZ')
if [[ -f "$p2_syn_temp/response.json" ]]; then /bin/mv "$p2_syn_temp/response.json" "$p2_syn_run/02_source/synthesis_response.json"; elif [[ "$p2_syn_exit" -eq 0 ]]; then p2_syn_exit=66; fi
/bin/mv "$p2_syn_temp/events.jsonl" "$p2_syn_run/06_logs/synthesis/events.jsonl"
/bin/mv "$p2_syn_temp/stderr.log" "$p2_syn_run/06_logs/synthesis/stderr.log"
p2_syn_external=$(/usr/bin/jq -s '[.[]|select(.type=="item.completed")|.item|select(.type!="agent_message")]|length' "$p2_syn_run/06_logs/synthesis/events.jsonl")
if [[ "$p2_syn_external" -ne 0 && "$p2_syn_exit" -eq 0 ]]; then p2_syn_exit=67; fi
/usr/bin/jq -n --arg started "$p2_syn_started" --arg finished "$p2_syn_finished" --argjson exit_code "$p2_syn_exit" --arg prompt_sha256 "$p2_syn_prompt_sha" --argjson prompt_size_bytes "$p2_syn_prompt_size" --argjson completed_external_action_items "$p2_syn_external" \
  '{schema_version:"collatz-role-execution/v1",role:"P2-non-integrative-synthesis",started_at_utc:$started,finished_at_utc:$finished,exit_code:$exit_code,prompt_sha256:$prompt_sha256,prompt_size_bytes:$prompt_size_bytes,model:"gpt-5.6-sol",reasoning_effort:"xhigh",completed_external_action_items:$completed_external_action_items,isolation:"fresh zero-read context; sealed memos only"}' \
  > "$p2_syn_run/06_logs/synthesis/execution.json"
set +e
/usr/bin/find "$p2_syn_temp" -depth -delete
set -e
exit "$p2_syn_exit"
