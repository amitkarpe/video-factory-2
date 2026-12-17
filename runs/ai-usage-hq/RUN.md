# Run record: ai-usage-hq

Started 2026-11-30 22:56:16 SGT; finished 22:57:39 SGT; elapsed 1 min.

| Role | Evidence | Models tried and result |
|---|---|---|

- Machine checks: hyperframes 0 errors, layout 0 findings, 1 video check clean.
- OpenCode cost: 0 on every run (tools/run_report.sh: clean)
- Output: runs/ai-usage-hq/film.mp4 (private, git-ignored)

## HQ run with Kiro workers (Issue 4, chief of staff job of 22:41 SGT, 30 Nov 2026)

Film: `ai-usage-hq` from `amitkarpe/ai-provider-capacity` (private). Started 22:43, film ready 22:57 SGT (14 min), then frame and audio review. Manager: VF2. Workers: Kiro only (no OpenCode, no subagents, one worker at a time).

| # | Task | Kiro model | Result |
|---|---|---|---|
| 1 | writer: facts + spec + trace (first start failed: brief outside the workspace, no work done) | claude-opus-5.5 | wrote all 3 files in 4 min; its shell was blocked, so the manager ran the checkers |
| 2 | checker: independent read-only review | claude-sonnet-5.5 | 21 faults (scope words, a wrong base for percents, a 109 limit placed against the wrong chart, repeats, a rule from another plan); all accepted |
| 3 | writer revision round 1 | claude-opus-5.5 | fixed all 21; one limit hit (chart label 16 characters) |

Checks: `check_facts` OK (24 facts), `validate` OK (8 scenes, 23 lines, 372 words), hyperframes 0 errors, layout 0 findings, `check_video` clean, 137.4 s.
Manager: every chart and card number checked against the digest text (7,819, 6,120, 815, $60, 20%, 50%, 50 a minute, 109, 100 to 200, 38%): all match. 24 frames read (3 per scene): text fits, nothing overlaps, last scene is one step, no private details. Audio: transcribed with local faster-whisper (base.en) and compared with the script: every line matches ("quota" was heard as "quarter", so the pronunciation of that word is not proven). Mean volume -23 dB, peak -1 dB, no silence over 2.5 s. Nobody listened by ear.
Faults left (minor): chart values have no thousands separator (7819); the captions touch the bottom of tall cards (frozen block layout); the lower part of chart and code scenes is empty (frozen block layout).
Kiro credits: not measured (the CLI shows no usage in non-interactive mode).
