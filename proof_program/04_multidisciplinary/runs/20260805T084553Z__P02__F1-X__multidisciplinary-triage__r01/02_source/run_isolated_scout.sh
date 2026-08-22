#!/bin/zsh
set -eu

if [[ $# -ne 4 ]]; then
  print -u2 'usage: run_isolated_scout.sh RUN_ROOT SCOUT_ID COMMON_MANIFEST INPUT_VALIDATION'
  exit 64
fi

p2_run_root=$1
p2_scout_id=$2
p2_common_manifest=$3
p2_input_validation=$4
p2_codex_bin=/Applications/ChatGPT.app/Contents/Resources/codex
p2_log_dir="$p2_run_root/06_logs/scouts/$p2_scout_id"
/bin/mkdir -p "$p2_log_dir"
p2_temp_root=$(/usr/bin/mktemp -d "/private/tmp/collatz-p2-${p2_scout_id}-sealed.XXXXXX")
p2_agent_home="$p2_temp_root/codex-home"
p2_agent_cwd="$p2_temp_root/empty-cwd"
p2_prompt="$p2_temp_root/injected-prompt.bin"
/bin/mkdir -p "$p2_agent_home" "$p2_agent_cwd"

p2_base_args=(
  --disable memories --disable multi_agent --disable multi_agent_v2
  --disable apps --disable plugins --disable skill_search --disable hooks
  --disable shell_snapshot --disable browser_use --disable computer_use
  --disable collaboration_modes --disable enable_fanout --disable multi_agent_mode
  -c 'web_search="disabled"' -c 'tools.view_image=false' -c 'mcp_servers={}'
)

p2_preflight_json=$(
  cd "$p2_agent_cwd"
  /usr/bin/sandbox-exec -p '(version 1)(allow default)(deny network*)' \
    /usr/bin/env -u CODEX_THREAD_ID -u CODEX_INTERNAL_ORIGINATOR_OVERRIDE -u CODEX_CI \
    CODEX_HOME="$p2_agent_home" "$p2_codex_bin" "${p2_base_args[@]}" debug prompt-input 'SEALED_P2_SCOUT_PREFLIGHT'
)

p2_skill_paths=()
while IFS= read -r p2_skill_path; do
  [[ -n "$p2_skill_path" ]] && p2_skill_paths+=("$p2_skill_path")
done < <(
  print -r -- "$p2_preflight_json" |
    /usr/bin/jq -r '.[] | select(.role=="developer") | .content[]? | select(.type=="input_text") | .text | select(startswith("<skills_instructions>"))' |
    /usr/bin/perl -ne 'while (/\(file: ([^)]+\/SKILL\.md)\)/g) { print "$1\n" }' |
    LC_ALL=C /usr/bin/sort -u
)

p2_skills_cfg='skills.config=['
p2_separator=''
for p2_skill_path in "${p2_skill_paths[@]}"; do
  case "$p2_skill_path" in *$'\n'*|*$'\r'*|*'"'*|*'\\'*) exit 98;; esac
  p2_skills_cfg+="${p2_separator}{path=\"${p2_skill_path}\",enabled=false}"
  p2_separator=,
done
p2_skills_cfg+=']'

p2_verified_prompt=$(
  cd "$p2_agent_cwd"
  /usr/bin/sandbox-exec -p '(version 1)(allow default)(deny network*)' \
    /usr/bin/env -u CODEX_THREAD_ID -u CODEX_INTERNAL_ORIGINATOR_OVERRIDE -u CODEX_CI \
    CODEX_HOME="$p2_agent_home" "$p2_codex_bin" "${p2_base_args[@]}" -c "$p2_skills_cfg" debug prompt-input 'SEALED_P2_SCOUT_VERIFY'
)
print -r -- "$p2_verified_prompt" | /usr/bin/jq -e '[.[] | select(.role=="developer") | .content[]? | select(.type=="input_text") | .text | select(startswith("<skills_instructions>"))] | length == 0' >/dev/null

p2_platform_forbidden_hits=$(print -r -- "$p2_verified_prompt" | /usr/bin/grep -E -c '20260805T084552Z__P01__F1-X__mechanism-triage__r01|03_discovery/runs/20260805T084552Z' || true)
if [[ "$p2_platform_forbidden_hits" -ne 0 ]]; then
  print -u2 'platform prompt contains forbidden P1 run identifier/path'
  exit 97
fi

/usr/bin/install -m 600 [LOCAL_USER_HOME]/.codex/auth.json "$p2_agent_home/auth.json"
"$p2_run_root/02_source/build_scout_prompt.sh" \
  "$p2_run_root/01_contract/scout_role_prompt.md" \
  "$p2_run_root/01_contract/scout_schemas/${p2_scout_id}.json" \
  "$p2_run_root/01_contract/scout_cards/${p2_scout_id}.md" \
  "$p2_common_manifest" "$p2_input_validation" \
  [LOCAL_USER_HOME]/.codex/skills/collatz-multidisciplinary "$p2_prompt"

p2_injected_p1_hits=$(/usr/bin/grep -E -c '20260805T084552Z__P01__F1-X__mechanism-triage__r01|03_discovery/runs/20260805T084552Z' "$p2_prompt" || true)
p2_injected_peer_hits=0
for p2_peer_id in S01 S02 S03 S04 S05 S06; do
  if [[ "$p2_peer_id" != "$p2_scout_id" ]]; then
    p2_peer_hits=$(/usr/bin/grep -c "SCOUT-${p2_peer_id}" "$p2_prompt" || true)
    p2_injected_peer_hits=$((p2_injected_peer_hits + p2_peer_hits))
  fi
done
if [[ "$p2_injected_p1_hits" -ne 0 || "$p2_injected_peer_hits" -ne 0 ]]; then
  print -u2 'injected scout prompt contains forbidden P1 or peer-card identifier'
  exit 96
fi

/usr/bin/jq -n \
  --arg scout_id "$p2_scout_id" \
  --argjson disabled_skill_count "${#p2_skill_paths[@]}" \
  --arg skills_config_sha256 "$(print -rn -- "$p2_skills_cfg" | /usr/bin/shasum -a 256 | /usr/bin/awk '{print $1}')" \
  --arg preflight_prompt_sha256 "$(print -rn -- "$p2_preflight_json" | /usr/bin/shasum -a 256 | /usr/bin/awk '{print $1}')" \
  --arg verified_prompt_sha256 "$(print -rn -- "$p2_verified_prompt" | /usr/bin/shasum -a 256 | /usr/bin/awk '{print $1}')" \
  --argjson platform_forbidden_hits "$p2_platform_forbidden_hits" \
  --argjson injected_p1_hits "$p2_injected_p1_hits" \
  --argjson injected_peer_card_hits "$p2_injected_peer_hits" \
  '{schema_version:"collatz-p2-scout-preflight/v1",scout_id:$scout_id,network_during_preflight:"denied-by-Seatbelt",disabled_model_visible_skills:$disabled_skill_count,skills_config_sha256:$skills_config_sha256,preflight_prompt_sha256:$preflight_prompt_sha256,verified_prompt_sha256:$verified_prompt_sha256,remaining_skill_instruction_blocks:0,platform_forbidden_hits:$platform_forbidden_hits,injected_p1_hits:$injected_p1_hits,injected_peer_card_hits:$injected_peer_card_hits,platform_instruction_tcb:"fixed Codex system/developer instructions; no sibling research artifact",status:"PASS"}' \
  > "$p2_log_dir/prompt_preflight.json"

p2_prompt_size=$(/usr/bin/stat -f '%z' "$p2_prompt")
p2_prompt_sha=$(/usr/bin/shasum -a 256 "$p2_prompt" | /usr/bin/awk '{print $1}')
p2_started=$(/bin/date -u '+%Y-%m-%dT%H:%M:%SZ')
set +e
/usr/bin/env -u CODEX_THREAD_ID -u CODEX_INTERNAL_ORIGINATOR_OVERRIDE -u CODEX_CI \
  CODEX_HOME="$p2_agent_home" "$p2_codex_bin" -a never "${p2_base_args[@]}" \
  -c "$p2_skills_cfg" \
  -c 'shell_environment_policy.inherit="none"' \
  -c 'shell_environment_policy.ignore_default_excludes=false' \
  -c 'default_permissions="zeroread"' \
  -c 'permissions.zeroread.description="No model-controlled filesystem access"' \
  -c 'permissions.zeroread.filesystem={":root"="deny"}' \
  -m gpt-5.6-sol -c 'model_reasoning_effort="high"' \
  exec --ephemeral --ignore-user-config --ignore-rules --skip-git-repo-check \
  --json -C "$p2_agent_cwd" \
  --output-schema "$p2_run_root/01_contract/scout_schemas/${p2_scout_id}.json" \
  -o "$p2_temp_root/response.json" - < "$p2_prompt" \
  > "$p2_temp_root/events.jsonl" 2> "$p2_temp_root/stderr.log"
p2_exit=$?
set -e
p2_finished=$(/bin/date -u '+%Y-%m-%dT%H:%M:%SZ')

if [[ -f "$p2_temp_root/response.json" ]]; then
  /bin/mv "$p2_temp_root/response.json" "$p2_run_root/02_source/raw_scout_responses/${p2_scout_id}.json"
elif [[ "$p2_exit" -eq 0 ]]; then
  p2_exit=66
fi
/bin/mv "$p2_temp_root/events.jsonl" "$p2_log_dir/events.jsonl"
/bin/mv "$p2_temp_root/stderr.log" "$p2_log_dir/stderr.log"

p2_completed_external=$(/usr/bin/jq -s '[.[] | select(.type=="item.completed") | .item | select(.type!="agent_message")] | length' "$p2_log_dir/events.jsonl")
if [[ "$p2_completed_external" -ne 0 && "$p2_exit" -eq 0 ]]; then
  p2_exit=67
fi
/usr/bin/jq -n \
  --arg scout_id "$p2_scout_id" --arg started "$p2_started" --arg finished "$p2_finished" \
  --argjson exit_code "$p2_exit" --arg prompt_sha256 "$p2_prompt_sha" \
  --argjson prompt_size_bytes "$p2_prompt_size" --argjson completed_external_action_items "$p2_completed_external" \
  '{schema_version:"collatz-role-execution/v1",role:"P2-scout",scout_id:$scout_id,started_at_utc:$started,finished_at_utc:$finished,exit_code:$exit_code,prompt_sha256:$prompt_sha256,prompt_size_bytes:$prompt_size_bytes,model:"gpt-5.6-sol",reasoning_effort:"high",completed_external_action_items:$completed_external_action_items,isolation:"zero-read; ephemeral; external research surfaces disabled"}' \
  > "$p2_log_dir/execution.json"

set +e
/usr/bin/find "$p2_temp_root" -depth -delete
set -e
exit "$p2_exit"
