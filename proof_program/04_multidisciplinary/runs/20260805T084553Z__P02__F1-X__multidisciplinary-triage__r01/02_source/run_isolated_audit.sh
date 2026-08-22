#!/bin/zsh
set -eu

if [[ $# -ne 3 ]]; then
  print -u2 'usage: run_isolated_audit.sh RUN_ROOT COMMON_MANIFEST INPUT_VALIDATION'
  exit 64
fi
p2_aud_run=$1
p2_aud_common=$2
p2_aud_input=$3
p2_aud_codex=/Applications/ChatGPT.app/Contents/Resources/codex
p2_aud_temp=$(/usr/bin/mktemp -d /private/tmp/collatz-p2-audit-sealed.XXXXXX)
p2_aud_home="$p2_aud_temp/codex-home"
p2_aud_cwd="$p2_aud_temp/empty-cwd"
p2_aud_prompt="$p2_aud_temp/prompt.bin"
/bin/mkdir -p "$p2_aud_home" "$p2_aud_cwd"
p2_aud_base=(
  --disable memories --disable multi_agent --disable multi_agent_v2
  --disable apps --disable plugins --disable skill_search --disable hooks
  --disable shell_snapshot --disable browser_use --disable computer_use
  --disable collaboration_modes --disable enable_fanout --disable multi_agent_mode
  -c 'web_search="disabled"' -c 'tools.view_image=false' -c 'mcp_servers={}'
)
p2_aud_initial=$(cd "$p2_aud_cwd" && /usr/bin/sandbox-exec -p '(version 1)(allow default)(deny network*)' /usr/bin/env -u CODEX_THREAD_ID -u CODEX_INTERNAL_ORIGINATOR_OVERRIDE -u CODEX_CI CODEX_HOME="$p2_aud_home" "$p2_aud_codex" "${p2_aud_base[@]}" debug prompt-input 'SEALED_P2_AUDIT_PREFLIGHT')
p2_aud_skill_paths=()
while IFS= read -r skill_path; do [[ -n "$skill_path" ]] && p2_aud_skill_paths+=("$skill_path"); done < <(print -r -- "$p2_aud_initial" | /usr/bin/jq -r '.[]|select(.role=="developer")|.content[]?|select(.type=="input_text")|.text|select(startswith("<skills_instructions>"))' | /usr/bin/perl -ne 'while (/\(file: ([^)]+\/SKILL\.md)\)/g) { print "$1\n" }' | LC_ALL=C /usr/bin/sort -u)
p2_aud_skills='skills.config=['
p2_aud_sep=''
for skill_path in "${p2_aud_skill_paths[@]}"; do
  case "$skill_path" in *$'\n'*|*$'\r'*|*'"'*|*'\\'*) exit 98;; esac
  p2_aud_skills+="${p2_aud_sep}{path=\"${skill_path}\",enabled=false}"
  p2_aud_sep=,
done
p2_aud_skills+=']'
p2_aud_verified=$(cd "$p2_aud_cwd" && /usr/bin/sandbox-exec -p '(version 1)(allow default)(deny network*)' /usr/bin/env -u CODEX_THREAD_ID -u CODEX_INTERNAL_ORIGINATOR_OVERRIDE -u CODEX_CI CODEX_HOME="$p2_aud_home" "$p2_aud_codex" "${p2_aud_base[@]}" -c "$p2_aud_skills" debug prompt-input 'SEALED_P2_AUDIT_VERIFY')
print -r -- "$p2_aud_verified" | /usr/bin/jq -e '[.[]|select(.role=="developer")|.content[]?|select(.type=="input_text")|.text|select(startswith("<skills_instructions>"))]|length==0' >/dev/null
p2_aud_platform_p1_hits=$(print -r -- "$p2_aud_verified" | /usr/bin/grep -E -c '20260805T084552Z__P01__F1-X__mechanism-triage__r01|03_discovery/runs/20260805T084552Z' || true)
[[ "$p2_aud_platform_p1_hits" -eq 0 ]] || exit 97
/usr/bin/install -m 600 [LOCAL_USER_HOME]/.codex/auth.json "$p2_aud_home/auth.json"
"$p2_aud_run/02_source/build_audit_prompt.sh" "$p2_aud_run" "$p2_aud_common" "$p2_aud_input" [LOCAL_USER_HOME]/.codex/skills/collatz-proof-auditor "$p2_aud_prompt" "$p2_aud_run/03_output/memo_seals.json"
p2_aud_injected_p1_hits=$(/usr/bin/grep -E -c '20260805T084552Z__P01__F1-X__mechanism-triage__r01|03_discovery/runs/20260805T084552Z' "$p2_aud_prompt" || true)
[[ "$p2_aud_injected_p1_hits" -eq 0 ]] || exit 96
/usr/bin/jq -n --argjson disabled_skill_count "${#p2_aud_skill_paths[@]}" --arg initial_prompt_sha256 "$(print -rn -- "$p2_aud_initial"|/usr/bin/shasum -a 256|/usr/bin/awk '{print $1}')" --arg verified_prompt_sha256 "$(print -rn -- "$p2_aud_verified"|/usr/bin/shasum -a 256|/usr/bin/awk '{print $1}')" --argjson platform_p1_hits "$p2_aud_platform_p1_hits" --argjson injected_p1_hits "$p2_aud_injected_p1_hits" \
  '{schema_version:"collatz-p2-audit-preflight/v1",attempt:2,disabled_model_visible_skills:$disabled_skill_count,remaining_skill_instruction_blocks:0,initial_prompt_sha256:$initial_prompt_sha256,verified_prompt_sha256:$verified_prompt_sha256,network_during_preflight:"denied-by-Seatbelt",platform_p1_hits:$platform_p1_hits,injected_p1_hits:$injected_p1_hits,memo_count:6,memos_presealed:true,synthesis_presealed:true,process_envelopes_visible:true,p1_visible:false,status:"PASS"}' > "$p2_aud_run/06_logs/audit/prompt_preflight.json"
p2_aud_prompt_sha=$(/usr/bin/shasum -a 256 "$p2_aud_prompt"|/usr/bin/awk '{print $1}')
p2_aud_prompt_size=$(/usr/bin/stat -f '%z' "$p2_aud_prompt")
p2_aud_started=$(/bin/date -u '+%Y-%m-%dT%H:%M:%SZ')
set +e
/usr/bin/env -u CODEX_THREAD_ID -u CODEX_INTERNAL_ORIGINATOR_OVERRIDE -u CODEX_CI CODEX_HOME="$p2_aud_home" "$p2_aud_codex" -a never "${p2_aud_base[@]}" -c "$p2_aud_skills" \
  -c 'shell_environment_policy.inherit="none"' -c 'shell_environment_policy.ignore_default_excludes=false' -c 'default_permissions="zeroread"' -c 'permissions.zeroread.description="No model-controlled filesystem access"' -c 'permissions.zeroread.filesystem={":root"="deny"}' \
  -m gpt-5.6-sol -c 'model_reasoning_effort="xhigh"' exec --ephemeral --ignore-user-config --ignore-rules --skip-git-repo-check --json -C "$p2_aud_cwd" --output-schema "$p2_aud_run/01_contract/auditor_output_schema.json" -o "$p2_aud_temp/response.json" - < "$p2_aud_prompt" > "$p2_aud_temp/events.jsonl" 2> "$p2_aud_temp/stderr.log"
p2_aud_exit=$?
set -e
p2_aud_finished=$(/bin/date -u '+%Y-%m-%dT%H:%M:%SZ')
if [[ -f "$p2_aud_temp/response.json" ]]; then /bin/mv "$p2_aud_temp/response.json" "$p2_aud_run/02_source/audit_response.json"; elif [[ "$p2_aud_exit" -eq 0 ]]; then p2_aud_exit=66; fi
/bin/mv "$p2_aud_temp/events.jsonl" "$p2_aud_run/06_logs/audit/events.jsonl"
/bin/mv "$p2_aud_temp/stderr.log" "$p2_aud_run/06_logs/audit/stderr.log"
p2_aud_external=$(/usr/bin/jq -s '[.[]|select(.type=="item.completed")|.item|select(.type!="agent_message")]|length' "$p2_aud_run/06_logs/audit/events.jsonl")
if [[ "$p2_aud_external" -ne 0 && "$p2_aud_exit" -eq 0 ]]; then p2_aud_exit=67; fi
/usr/bin/jq -n --arg started "$p2_aud_started" --arg finished "$p2_aud_finished" --argjson exit_code "$p2_aud_exit" --arg prompt_sha256 "$p2_aud_prompt_sha" --argjson prompt_size_bytes "$p2_aud_prompt_size" --argjson completed_external_action_items "$p2_aud_external" \
  '{schema_version:"collatz-role-execution/v1",role:"P2-independent-scope-auditor",attempt:2,started_at_utc:$started,finished_at_utc:$finished,exit_code:$exit_code,prompt_sha256:$prompt_sha256,prompt_size_bytes:$prompt_size_bytes,model:"gpt-5.6-sol",reasoning_effort:"xhigh",completed_external_action_items:$completed_external_action_items,isolation:"fresh zero-read audit context; sealed memos, synthesis, and versioned process envelopes only"}' > "$p2_aud_run/06_logs/audit/execution.json"
set +e
/usr/bin/find "$p2_aud_temp" -depth -delete
set -e
exit "$p2_aud_exit"
