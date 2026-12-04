# Run record: nf-offline

Started 2026-12-04 09:50:04 SGT; finished 09:51:04 SGT; elapsed 1 min.

| Role | Evidence | Models tried and result |
|---|---|---|
| script-voice | `~/.AGENTS-temp/video-factory-2/opencode/script-voice/20261204-092742` | OK session=ses_dd3dd1b34ffexZsy7YlPOF5XCe mode=reuse rc=0 model=opencode/hy4-flash-free tried=opencode/hy4-flash-free  |
| script-voice | `~/.AGENTS-temp/video-factory-2/opencode/script-voice/20261204-092938` | OK session=ses_dd3dd1b34ffexZsy7YlPOF5XCe mode=reuse rc=0 model=opencode/hy4-flash-free tried=opencode/hy4-flash-free  |
| script-voice | `~/.AGENTS-temp/video-factory-2/opencode/script-voice/20261204-094218` | OK session=ses_dd3dd1b34ffexZsy7YlPOF5XCe mode=reuse rc=0 model=opencode/hy4-flash-free tried=opencode/hy4-flash-free  |
| script-voice | `~/.AGENTS-temp/video-factory-2/opencode/script-voice/20261204-094541` | OK session=ses_dd3dd1b34ffexZsy7YlPOF5XCe mode=reuse rc=0 model=opencode/hy4-flash-free tried=opencode/hy4-flash-free  |
| script-voice | `~/.AGENTS-temp/video-factory-2/opencode/script-voice/20261204-094704` | OK session=ses_dd3dd1b34ffexZsy7YlPOF5XCe mode=reuse rc=0 model=opencode/hy4-flash-free tried=opencode/hy4-flash-free  |

- Machine checks: hyperframes 0 errors, layout 0 findings, 1 video check clean.
- OpenCode cost: 0 on every run (tools/run_report.sh: clean)
- Output: runs/nf-offline/film.mp4 (private, git-ignored)

## Manager notes (Issue 13, 4 Dec 2026, SGT)

Pause lifted by the chief for #13 only (09:26). Started 09:27, film ready 09:51 (24 min). Sources: 8 text copies of the NF explainer, field guide, vision, UAT checklist, independent proof, results and promotion pages (ARNs, the Ops engineer's name and account IDs, IPs, org names redacted before any model read them). Free OpenCode only: `hy4-flash-free` ran every run (`beam-free` is gone from the model list: first run failed with `provider.no-route`, no cost; ladder set to hy4, deepseek, mimo). Worker runs: facts, script, 3 manager fix rounds (5 runs, all cost 0, `run_report` clean; the failed no-route run left no cost and is kept in evidence).
Manager faults found and fixed: "no route out" said 4 times; scan example in the problem scene; checksums as padding; "from DEV onward"; a quote that did not prove "not proven yet"; filler tails; one caption line in the wrong scene (moved by the manager in `spec.json`, ids only).
Checks: facts 28 OK; `PRESS_SHORT=1 validate.py` OK (6 scenes, 22 lines, 223 words); hyperframes 0 errors; layout 0 findings; video check clean; 87.2 s. All 18 frames read (3 per scene): light mode, text fits, no private details. Audio: transcribed with local faster-whisper and compared to the script; every line matches (the letter A in "workspace A" was not heard by the transcriber, so check it by ear). Mean -23 dB, peak -2 dB, no silence over 2.5 s. Nobody listened by ear.
Not shown: the 5-minute cut, screenshots (frozen blocks have no image block), MultiQC result view.
