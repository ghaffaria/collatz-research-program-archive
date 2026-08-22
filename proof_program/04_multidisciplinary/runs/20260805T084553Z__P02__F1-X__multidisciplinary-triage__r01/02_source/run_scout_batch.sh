#!/bin/zsh
set -u

if [[ $# -lt 4 || $# -gt 6 ]]; then
  print -u2 'usage: run_scout_batch.sh RUN_ROOT COMMON_MANIFEST INPUT_VALIDATION SCOUT_ID [SCOUT_ID ...]'
  exit 64
fi

p2_batch_root=$1
p2_batch_manifest=$2
p2_batch_validation=$3
shift 3
p2_batch_ids=("$@")
if [[ ${#p2_batch_ids[@]} -gt 3 ]]; then
  print -u2 'at most three scouts per batch'
  exit 65
fi

p2_batch_pids=()
for p2_batch_id in "${p2_batch_ids[@]}"; do
  "$p2_batch_root/02_source/run_isolated_scout.sh" "$p2_batch_root" "$p2_batch_id" "$p2_batch_manifest" "$p2_batch_validation" &
  p2_batch_pids+=($!)
done

p2_batch_status=0
for p2_batch_pid in "${p2_batch_pids[@]}"; do
  wait "$p2_batch_pid"
  p2_child_status=$?
  if [[ "$p2_child_status" -ne 0 ]]; then
    p2_batch_status=$p2_child_status
  fi
done
exit "$p2_batch_status"
