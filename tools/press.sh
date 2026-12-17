#!/usr/bin/env bash
# Press: one repository in, one film out. Free OpenCode models only.
# Usage (from this repo's checkout): tools/press.sh <repo-dir> <slug>
# Output: runs/<slug>/film.mp4 (git-ignored), facts.md, spec.json, trace.md, RUN.md (run record).
# Steps: digest -> facts (+quote check) -> spec (+limits check) -> voice -> page -> checks
#        (hyperframes, layout, video) with up to 2 fix rounds -> render -> mux -> cost report.
# Short or concept film: PRESS_SHORT=1 BRIEFS=press/briefs-concept MIN_S=70 MAX_S=110 tools/press.sh <dir> <slug>
# Long training film (4 to 5 min): PRESS_LONG=1 BRIEFS=press/briefs-long OUTLINE=<outline.md> MIN_S=220 MAX_S=360 tools/press.sh <dir> <slug>
# Needs: OPENCODE_BIN (default tools/opencode-standalone), uv, node_modules (hyperframes, gsap, playwright-core), ffmpeg.
set -uo pipefail
REPO="${1:?usage: tools/press.sh <repo-dir> <slug>}"; SLUG="${2:?slug}"
TOP="$(cd "$(dirname "$0")/.." && pwd)"; cd "$TOP"
RUN="runs/$SLUG"; mkdir -p "$RUN"
export OPENCODE_BIN="${OPENCODE_BIN:-$TOP/tools/opencode-standalone}"
WORKER="${WORKER:-$HOME/git/manager/kit/opencode/worker.sh}"
LADDER="${LADDER:-opencode/beam-free,opencode/hy4-flash-free,opencode/deepseek-v4.1-flash-free,opencode/mimo-v2.6-flash-free}"
PROJ="${PROJ:-video-factory-2}"
EVROOT="$HOME/.AGENTS-temp/$PROJ/opencode"
TMPB="$HOME/.AGENTS-temp/$PROJ/briefs"; mkdir -p "$TMPB"
REC="$RUN/RUN.md"; EVLIST="$RUN/.runs.txt"; touch "$EVLIST"
now() { TZ=Asia/Singapore date '+%H:%M:%S'; }
T0=$(date +%s); log() { echo "[$(now) SGT +$(( $(date +%s) - T0 ))s] $*" | tee -a "$RUN/press.log"; }
die() { log "STOP: $*"; exit 1; }

# worker <role> <brief-file>: run one worker, record its evidence folder, models tried, and status.
worker() {
  local role="$1" brief="$2" before after ev
  before="$(ls -t "$EVROOT/$role" 2>/dev/null | head -1)"
  "$WORKER" run "$role" "$brief" --model "$LADDER" --title "press $SLUG $role" >> "$RUN/press.log" 2>&1 < /dev/null
  local rc=$?
  after="$(ls -t "$EVROOT/$role" 2>/dev/null | head -1)"; ev="$EVROOT/$role/$after"
  [ -n "$after" ] && [ "$after" != "$before" ] && echo "$role|$ev|$(tr '\n' ' ' < "$ev/status" 2>/dev/null)" >> "$EVLIST"
  [ $rc -eq 0 ] || log "worker $role failed rc=$rc (see $ev)"
  # cost gate: stop at once on a cost above 0 or an unknown cost
  if [ -n "$after" ] && [ "$after" != "$before" ]; then
    tools/run_report.sh "$ev/events.jsonl" "$TOP" >> "$RUN/press.log" 2>&1 < /dev/null || die "worker $role reported a cost above 0 or an unknown cost (see $ev)"
  else
    die "worker $role left no new evidence folder, cannot prove cost 0"
  fi
  return $rc
}
brief() { sed "s#{RUN}#$RUN#g" "${BRIEFS:-press/briefs}/$1.md" > "$TMPB/$SLUG-$1.md"; { [ "$1" = script ] || [ "$1" = facts ]; } && [ -n "${OUTLINE:-}" ] && { echo; sed "s#{RUN}#$RUN#g" "$OUTLINE"; } >> "$TMPB/$SLUG-$1.md"; echo "$TMPB/$SLUG-$1.md"; }

log "START press $SLUG from $REPO"

# 1. Digest (secret scan must be clean)
python3 tools/repo_digest.py "$REPO" "$RUN/digest.md" 2>&1 | tee -a "$RUN/press.log"
[ "${PIPESTATUS[0]}" -eq 0 ] || die "digest failed or secret scan not clean"

# 2. Facts, with one retry that quotes the checker's problems (skipped when a clean fact sheet exists: resume)
B="$(brief facts)"
if [ -f "$RUN/facts.md" ] && python3 tools/check_facts.py "$RUN/facts.md" "$RUN/digest.md" > /dev/null 2>&1; then
  log "facts.md exists and passes the quote check: reusing it"
else
  worker script-voice "$B" || die "facts worker failed"
fi
if ! OUT="$(python3 tools/check_facts.py "$RUN/facts.md" "$RUN/digest.md" 2>&1)"; then
  log "facts check failed, one retry: $OUT"
  { cat "$B"; printf '\n\nFIX ROUND: your fact sheet failed the check. Fix ONLY these problems (replace the quote with another line copied word for word, or drop the fact), then run the checker again:\n%s\n' "$OUT"; } > "$B.fix"
  worker script-voice "$B.fix" || die "facts retry failed"
  OUT="$(python3 tools/check_facts.py "$RUN/facts.md" "$RUN/digest.md" 2>&1)" || die "facts still not clean: $OUT"
fi
log "facts: $OUT"

# 3. Spec (limits check inside the worker; the manager reads the claims separately)
B="$(brief script)"
FP="$(shasum -a 256 "$RUN/facts.md" | cut -d' ' -f1)"
if [ -f "$RUN/spec.json" ] && [ "$(cat "$RUN/.facts.sha" 2>/dev/null)" = "$FP" ] && python3 press/validate.py "$RUN/spec.json" > /dev/null 2>&1; then
  log "spec.json exists, passes validate.py and matches the current facts: reusing it"
else
  worker script-voice "$B" || die "script worker failed"
fi
python3 press/validate.py "$RUN/spec.json" 2>&1 | tee -a "$RUN/press.log"
[ "${PIPESTATUS[0]}" -eq 0 ] || die "spec does not pass press/validate.py"
echo "$FP" > "$RUN/.facts.sha"

# 4. Voice, page, checks, with up to 2 fix rounds on layout or build problems
make_film() {
  python3 - "$RUN" <<'PY' || return 1
import json,sys
r=sys.argv[1]; s=json.load(open(f"{r}/spec.json"))
json.dump({k:s[k] for k in ("voice","lead_in","gap","tail","lines")},open(f"{r}/script.json","w"),indent=1)
PY
  uv run --python 3.12 --with kokoro-onnx --with soundfile --with numpy python tools/narrate.py "$RUN" >> "$RUN/press.log" 2>&1 || return 1
  python3 press/build.py "$RUN" >> "$RUN/press.log" 2>&1 || return 1
  return 0
}
checks_out=""
for round in 0 1 2; do
  make_film || die "voice or page build failed (see $RUN/press.log)"
  HF="$(npx --no-install hyperframes check "$RUN" 2>&1)"; echo "$HF" >> "$RUN/press.log"
  LC="$(node tools/layout_check.mjs "$RUN" 2>&1)"; echo "$LC" | tail -25 >> "$RUN/press.log"
  if echo "$HF" | grep -q ' 0 error' && echo "$LC" | grep -q ' 0 findings'; then checks_out="ok"; break; fi
  [ $round -eq 2 ] && die "checks still failing after 2 fix rounds: $(echo "$LC" | tail -5)"
  log "checks failed (round $round), asking the script worker for a fix"
  printf '# Brief: script, layout fix round %s\nSame rules as before. The page for `%s/spec.json` failed checks. Fix ONLY the spec text or data so the checks pass (shorter texts, fewer items). Do not change the facts. Run `python3 press/validate.py %s/spec.json` until OK. Findings:\n\nhyperframes: %s\n\nlayout: %s\n\nEnd with ONE last line `DONE %s/spec.json`.\n' "$((round+1))" "$RUN" "$RUN" "$(echo "$HF" | grep -i -E 'error|✗' | head -8)" "$(echo "$LC" | head -25)" "$RUN" > "$TMPB/$SLUG-fix$round.md"
  worker script-voice "$TMPB/$SLUG-fix$round.md" || die "fix worker failed"
  python3 press/validate.py "$RUN/spec.json" >> "$RUN/press.log" 2>&1 || die "fixed spec fails validate"
done
log "checks: hyperframes 0 errors, layout 0 findings"

# 5. Render, voice, final checks
npx --no-install hyperframes render "$RUN" -o "$RUN/render.mp4" >> "$RUN/press.log" 2>&1 || die "render failed"
ffmpeg -y -loglevel error -i "$RUN/render.mp4" -i "$RUN/assets/narration.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest "$RUN/film.mp4" || die "mux failed"
VC="$(python3 tools/check_video.py "$RUN/film.mp4" --min-s "${MIN_S:-90}" --max-s "${MAX_S:-150}" --sheet "$RUN/sheet.jpg" 2>&1)"; echo "$VC" | tee -a "$RUN/press.log" | tail -3
echo "$VC" | grep -q 'RESULT: nothing flagged' || die "video check flagged something"

# 6. Cost and run record
{
  echo "# Run record: $SLUG"; echo
  echo "Started $(TZ=Asia/Singapore date -r "$T0" '+%Y-%m-%d %H:%M:%S') SGT; finished $(now) SGT; elapsed $(( ($(date +%s) - T0) / 60 )) min."
  echo; echo "| Role | Evidence | Models tried and result |"; echo "|---|---|---|"
} > "$REC"
COST_OK=1
while IFS='|' read -r role ev status; do
  echo "| $role | \`${ev/#$HOME/~}\` | ${status} |" >> "$REC"
  tools/run_report.sh "$ev/events.jsonl" "$TOP" >> "$RUN/press.log" 2>&1 < /dev/null || COST_OK=0
done < "$EVLIST"
{ echo; echo "- Machine checks: hyperframes 0 errors, layout 0 findings, $(echo "$VC" | grep -c 'RESULT: nothing flagged') video check clean."
  echo "- OpenCode cost: $([ $COST_OK = 1 ] && echo '0 on every run (tools/run_report.sh: clean)' || echo 'NOT clean, see press.log')"
  echo "- Output: $RUN/film.mp4 (private, git-ignored)"; } >> "$REC"
[ $COST_OK = 1 ] || die "a run reported a cost above 0 or an unknown cost"
log "DONE $RUN/film.mp4 in $(( ($(date +%s) - T0) / 60 )) min"
