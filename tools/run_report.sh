#!/bin/sh
# Check one OpenCode worker run from its evidence. Exit 0 = clean, 1 = a rule was broken.
#   tools/run_report.sh <events.jsonl> <worktree>      (events.jsonl is written by kit/opencode/worker.sh)
# Prints the model, the reported cost, every tool used and every shell command. Flags:
#   - a model that is not one of the four approved free models (POLICY.md)     - a cost above 0
#   - a tool other than read, write, edit, glob, grep, ls (read-only listing), shell
# A shell command can still touch folders outside the worktree: read the command list. That is not locked.
set -u
ev=${1:?events.jsonl}; wt=${2:?worktree}
sid=$(jq -Rr 'fromjson? | .sessionID // empty' "$ev" | head -1)
model=$(cd "$wt" && opencode --standalone session export "$sid" 2>/dev/null | jq -r '[.. | objects | select(has("providerID")) | "\(.providerID)/\(.id)"] | unique | .[]')
cost=$(jq -Rrs '[split("\n")[] | fromjson? | select(.type=="step_finish") | .part.cost] | if length==0 or any(.==null) then "UNKNOWN" else add end' "$ev" 2>/dev/null)
tools=$(jq -Rr 'fromjson? | select(.type=="tool_use") | .part.tool' "$ev" | sort | uniq -c | awk '{printf "%s x%s  ", $2, $1}')
echo "session: $sid"; echo "model:   $(echo "${model:-NOT FOUND}" | paste -sd, -)"; echo "cost:    $cost"; echo "tools:   $tools"
echo "shell commands:"; jq -Rr 'fromjson? | select(.type=="tool_use" and .part.tool=="shell") | "  " + (.part.state.input.command | gsub("\n"; " ") )' "$ev"
bad=0
[ -n "$model" ] || { echo "FLAG: model not found"; bad=1; }
for m in $model; do case "$m" in opencode/deepseek-v4.1-flash-free|opencode/mimo-v2.6-flash-free|opencode/hy4-flash-free|opencode/beam-free) ;; *) echo "FLAG: model is not on the approved list: $m"; bad=1;; esac; done
case "$cost" in 0|0.0|0.0*) [ "$(echo "$cost" | tr -d '0.')" = "" ] || { echo "FLAG: cost above 0 -> STOP and write it on the Issue"; bad=1; };; *) echo "FLAG: cost above 0 or unknown ($cost) -> STOP and write it on the Issue"; bad=1;; esac
for t in $(jq -Rr 'fromjson? | select(.type=="tool_use") | .part.tool' "$ev" | sort -u); do
  case "$t" in read|write|edit|glob|grep|ls|shell) ;; *) echo "FLAG: tool not on the list: $t"; bad=1;; esac; done
[ "$bad" = 0 ] && echo "RESULT: clean" || echo "RESULT: FLAGGED"
exit $bad
