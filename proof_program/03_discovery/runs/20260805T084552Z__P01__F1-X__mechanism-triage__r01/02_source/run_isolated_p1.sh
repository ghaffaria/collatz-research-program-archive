#!/bin/zsh
set -eu

if [[ $# -ne 3 ]]; then
  print -u2 'usage: run_isolated_p1.sh RUN_ROOT COMMON_MANIFEST INPUT_VALIDATION'
  exit 64
fi

p1_run_root=$1
p1_common_manifest=$2
p1_input_validation=$3
p1_codex_bin=/Applications/ChatGPT.app/Contents/Resources/codex
p1_temp_root=$(/usr/bin/mktemp -d /private/tmp/collatz-p1-sealed.XXXXXX)
p1_agent_home="$p1_temp_root/codex-home"
p1_agent_cwd="$p1_temp_root/empty-cwd"
p1_prompt="$p1_temp_root/injected-prompt.bin"
/bin/mkdir -p "$p1_agent_home" "$p1_agent_cwd"

p1_base_args=(
  --disable memories --disable multi_agent --disable multi_agent_v2
  --disable apps --disable plugins --disable skill_search --disable hooks
  --disable shell_snapshot --disable browser_use --disable computer_use
  --disable collaboration_modes --disable enable_fanout --disable multi_agent_mode
  -c 'web_search="disabled"' -c 'tools.view_image=false' -c 'mcp_servers={}'
)

p1_preflight_json=$(
  cd "$p1_agent_cwd"
  /usr/bin/sandbox-exec -p '(version 1)(allow default)(deny network*)' \
    /usr/bin/env -u CODEX_THREAD_ID -u CODEX_INTERNAL_ORIGINATOR_OVERRIDE -u CODEX_CI \
    CODEX_HOME="$p1_agent_home" "$p1_codex_bin" "${p1_base_args[@]}" \
    debug prompt-input 'SEALED_ROLE_PREFLIGHT'
)

p1_skill_paths=()
while IFS= read -r p1_skill_path; do
  [[ -n "$p1_skill_path" ]] && p1_skill_paths+=("$p1_skill_path")
done < <(
  print -r -- "$p1_preflight_json" |
    /usr/bin/jq -r '.[] | select(.role=="developer") | .content[]? | select(.type=="input_text") | .text | select(startswith("<skills_instructions>"))' |
    /usr/bin/perl -ne 'while (/\(file: ([^)]+\/SKILL\.md)\)/g) { print "$1\n" }' |
    LC_ALL=C /usr/bin/sort -u
)

p1_skills_cfg='skills.config=['
p1_separator=''
for p1_skill_path in "${p1_skill_paths[@]}"; do
  case "$p1_skill_path" in *$'\n'*|*$'\r'*|*'"'*|*'\\'*) exit 98;; esac
  p1_skills_cfg+="${p1_separator}{path=\"${p1_skill_path}\",enabled=false}"
  p1_separator=,
done
p1_skills_cfg+=']'

p1_verified_prompt=$(
  cd "$p1_agent_cwd"
  /usr/bin/sandbox-exec -p '(version 1)(allow default)(deny network*)' \
    /usr/bin/env -u CODEX_THREAD_ID -u CODEX_INTERNAL_ORIGINATOR_OVERRIDE -u CODEX_CI \
    CODEX_HOME="$p1_agent_home" "$p1_codex_bin" "${p1_base_args[@]}" \
    -c "$p1_skills_cfg" debug prompt-input 'SEALED_ROLE_VERIFY'
)
print -r -- "$p1_verified_prompt" |
  /usr/bin/jq -e '[.[] | select(.role=="developer") | .content[]? | select(.type=="input_text") | .text | select(startswith("<skills_instructions>"))] | length == 0' \
  > /dev/null

p1_preflight_sha=$(print -rn -- "$p1_preflight_json" | /usr/bin/shasum -a 256 | /usr/bin/awk '{print $1}')
p1_verified_sha=$(print -rn -- "$p1_verified_prompt" | /usr/bin/shasum -a 256 | /usr/bin/awk '{print $1}')
p1_forbidden_sibling_hits=$(print -r -- "$p1_verified_prompt" | /usr/bin/grep -E -c '20260805T084553Z__P02__F1-X__multidisciplinary-triage__r01|04_multidisciplinary/runs/20260805T084553Z' || true)
if [[ "$p1_forbidden_sibling_hits" -ne 0 ]]; then
  print -u2 'verified platform prompt contains a forbidden P2 identifier or path'
  exit 97
fi
/usr/bin/jq -n \
  --argjson disabled_skill_count "${#p1_skill_paths[@]}" \
  --argjson forbidden_sibling_hits "$p1_forbidden_sibling_hits" \
  --arg skills_config_sha256 "$(print -rn -- "$p1_skills_cfg" | /usr/bin/shasum -a 256 | /usr/bin/awk '{print $1}')" \
  --arg preflight_prompt_sha256 "$p1_preflight_sha" \
  --arg verified_prompt_sha256 "$p1_verified_sha" \
  '{schema_version:"collatz-isolated-prompt-preflight/v1",network_during_preflight:"denied-by-Seatbelt",disabled_model_visible_skills:$disabled_skill_count,skills_config_sha256:$skills_config_sha256,preflight_prompt_sha256:$preflight_prompt_sha256,verified_prompt_sha256:$verified_prompt_sha256,remaining_skill_instruction_blocks:0,forbidden_sibling_hits:$forbidden_sibling_hits,platform_instruction_tcb:"fixed Codex system/developer instructions; no sibling research artifact",status:"PASS"}' \
  > "$p1_run_root/06_logs/prompt_preflight.json"

/usr/bin/install -m 600 [LOCAL_USER_HOME]/.codex/auth.json "$p1_agent_home/auth.json"

"$p1_run_root/02_source/build_injected_prompt.sh" \
  "$p1_run_root/01_contract/p1_role_prompt.md" \
  "$p1_run_root/01_contract/p1_output_schema.json" \
  "$p1_common_manifest" \
  "$p1_input_validation" \
  [LOCAL_USER_HOME]/.codex/skills/the-mind-of-a-mathematician \
  "$p1_prompt"

p1_prompt_size=$(/usr/bin/stat -f '%z' "$p1_prompt")
p1_prompt_sha=$(/usr/bin/shasum -a 256 "$p1_prompt" | /usr/bin/awk '{print $1}')
p1_started=$(/bin/date -u '+%Y-%m-%dT%H:%M:%SZ')

set +e
/usr/bin/env -u CODEX_THREAD_ID -u CODEX_INTERNAL_ORIGINATOR_OVERRIDE -u CODEX_CI \
  CODEX_HOME="$p1_agent_home" \
  "$p1_codex_bin" -a never \
  "${p1_base_args[@]}" \
  -c "$p1_skills_cfg" \
  -c 'shell_environment_policy.inherit="none"' \
  -c 'shell_environment_policy.ignore_default_excludes=false' \
  -c 'default_permissions="zeroread"' \
  -c 'permissions.zeroread.description="No model-controlled filesystem access"' \
  -c 'permissions.zeroread.filesystem={":root"="deny"}' \
  -m gpt-5.6-sol -c 'model_reasoning_effort="ultra"' \
  exec --ephemeral --ignore-user-config --ignore-rules --skip-git-repo-check \
  --json -C "$p1_agent_cwd" \
  --output-schema "$p1_run_root/01_contract/p1_output_schema.json" \
  -o "$p1_temp_root/p1_response.json" - \
  < "$p1_prompt" \
  > "$p1_temp_root/events.jsonl" \
  2> "$p1_temp_root/stderr.log"
p1_exit=$?
set -e
p1_finished=$(/bin/date -u '+%Y-%m-%dT%H:%M:%SZ')

if [[ -f "$p1_temp_root/p1_response.json" ]]; then
  /bin/mv "$p1_temp_root/p1_response.json" "$p1_run_root/02_source/p1_agent_response.json"
elif [[ "$p1_exit" -eq 0 ]]; then
  p1_exit=66
fi
/bin/mv "$p1_temp_root/events.jsonl" "$p1_run_root/06_logs/p1_agent_events.jsonl"
/bin/mv "$p1_temp_root/stderr.log" "$p1_run_root/06_logs/p1_agent_stderr.log"

/usr/bin/jq -n \
  --arg started "$p1_started" \
  --arg finished "$p1_finished" \
  --argjson exit_code "$p1_exit" \
  --arg prompt_sha256 "$p1_prompt_sha" \
  --argjson prompt_size_bytes "$p1_prompt_size" \
  --arg model 'gpt-5.6-sol' \
  --arg reasoning_effort 'ultra' \
  --arg isolation 'zero-read; ephemeral; external tools disabled' \
  '{schema_version:"collatz-role-execution/v1",started_at_utc:$started,finished_at_utc:$finished,exit_code:$exit_code,prompt_sha256:$prompt_sha256,prompt_size_bytes:$prompt_size_bytes,model:$model,reasoning_effort:$reasoning_effort,isolation:$isolation}' \
  > "$p1_run_root/06_logs/p1_execution.json"

if [[ -f "$p1_agent_home/auth.json" ]]; then
  /usr/bin/stat -f '%z' "$p1_agent_home/auth.json" > /dev/null
fi

set +e
/usr/bin/find "$p1_temp_root" -depth -delete
set -e

exit "$p1_exit"
