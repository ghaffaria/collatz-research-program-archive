#!/bin/zsh
set -eu
if [[ $# -ne 1 ]]; then print -u2 'usage: probe_environment.sh OUTPUT_JSON'; exit 64; fi
p2_env_output=$1
p2_env_codex=/Applications/ChatGPT.app/Contents/Resources/codex
/usr/bin/jq -n \
  --arg captured_at_utc "$(/bin/date -u '+%Y-%m-%dT%H:%M:%SZ')" \
  --arg os_product "$(/usr/bin/sw_vers -productName)" --arg os_version "$(/usr/bin/sw_vers -productVersion)" --arg architecture "$(/usr/bin/uname -m)" \
  --arg python "$(python3 --version 2>&1)" --arg jq "$(/usr/bin/jq --version)" \
  --arg codex_path "$p2_env_codex" --arg codex_version "$($p2_env_codex --version)" --arg codex_sha256 "$(/usr/bin/shasum -a 256 "$p2_env_codex"|/usr/bin/awk '{print $1}')" --arg codex_team_identifier "$(/usr/bin/codesign -dv --verbose=4 "$p2_env_codex" 2>&1|/usr/bin/sed -n 's/^TeamIdentifier=//p')" \
  '{schema_version:"collatz-p2-environment-probe/v1",captured_at_utc:$captured_at_utc,os:{product:$os_product,version:$os_version,architecture:$architecture},tools:{python:$python,jq:$jq,codex:{path:$codex_path,version:$codex_version,sha256:$codex_sha256,team_identifier:$codex_team_identifier}},worker_policy:{filesystem:"zero-read (:root deny)",session:"one fresh ephemeral disposable CODEX_HOME per scout/synthesis/audit",max_concurrency:3,network:"disabled; prompt preflight network denied by Seatbelt",external_surfaces:["web disabled","MCP empty","apps/plugins/memories disabled","browser/computer-use disabled","multi-agent features disabled","all discovered ambient skills disabled"]},independence_limits:["shared base model and training corpus","trusted coordinator sees all packets","provider-side context correlation not locally attestable","fixed platform instructions are hash-reviewed TCB"]}' > "$p2_env_output"
