#!/bin/zsh
set -eu

if [[ $# -ne 1 ]]; then
  print -u2 'usage: probe_environment.sh OUTPUT_JSON'
  exit 64
fi

p1_env_output=$1
p1_env_codex=/Applications/ChatGPT.app/Contents/Resources/codex
p1_env_sw_product=$(/usr/bin/sw_vers -productName)
p1_env_sw_version=$(/usr/bin/sw_vers -productVersion)
p1_env_arch=$(/usr/bin/uname -m)
p1_env_python=$(python3 --version 2>&1)
p1_env_jq=$(/usr/bin/jq --version)
p1_env_codex_version=$($p1_env_codex --version)
p1_env_codex_sha=$(/usr/bin/shasum -a 256 "$p1_env_codex" | /usr/bin/awk '{print $1}')
p1_env_team=$(/usr/bin/codesign -dv --verbose=4 "$p1_env_codex" 2>&1 | /usr/bin/sed -n 's/^TeamIdentifier=//p')

/usr/bin/jq -n \
  --arg captured_at_utc "$(/bin/date -u '+%Y-%m-%dT%H:%M:%SZ')" \
  --arg os_product "$p1_env_sw_product" \
  --arg os_version "$p1_env_sw_version" \
  --arg architecture "$p1_env_arch" \
  --arg python "$p1_env_python" \
  --arg jq "$p1_env_jq" \
  --arg codex_path "$p1_env_codex" \
  --arg codex_version "$p1_env_codex_version" \
  --arg codex_sha256 "$p1_env_codex_sha" \
  --arg codex_team_identifier "$p1_env_team" \
  '{schema_version:"collatz-p1-environment-probe/v1",captured_at_utc:$captured_at_utc,os:{product:$os_product,version:$os_version,architecture:$architecture},tools:{python:$python,jq:$jq,codex:{path:$codex_path,version:$codex_version,sha256:$codex_sha256,team_identifier:$codex_team_identifier}},worker_policy:{filesystem:"zero-read (:root deny)",session:"fresh ephemeral disposable CODEX_HOME",network:"disabled for worker; denied by Seatbelt during prompt preflight",external_surfaces:["web disabled","MCP empty","apps disabled","plugins disabled","memories disabled","browser disabled","computer-use disabled","multi-agent features disabled","all discovered ambient skills disabled"]}}' \
  > "$p1_env_output"
