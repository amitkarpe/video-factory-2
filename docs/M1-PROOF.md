# M1 proof (30 Nov 2026, about 13:30 to 13:45 SGT)

Evidence files are outside Git: `~/.AGENTS-temp/video-factory-2/`. Each run was checked with `tools/run_report.sh`.

## 1. Worker limits (`opencode.json`, OpenCode 2.4.1)

| Check | Result |
|---|---|
| Worker loads the file from its own worktree (`opencode debug config`) | Yes |
| Tool-list ask (3 tries, free model) | Image, video, web, subagent, Code Mode, timer and skill-loading tools gone from the model's list. `opencode_worktree_remove` is still listed |
| Tiny file task in a worktree (`proof-writer2`) | Tools used: read, write, shell only. Files changed: only the two asked-for files. Model `opencode/deepseek-v4.1-flash-free`. Cost **0** |
| Worktree removal | Listed but denied at call time by an edit deny on `~/git/worktrees/*`: it returns "Permission denied: edit", while writes inside the worker's own worktree still work |
| Temp folder (`proof-tmp`) | `TMPDIR` reached the worker with `tools/opencode-standalone`, but macOS `mktemp` ignores it |

Cost was 0 on every run. Two earlier tries changed the config (a dead `policies` key and the old Downloads file left image and worktree tools listed); the third, minimal config passed.

## 2. What is not locked (honest)

- **Shell commands are not locked to the worktree.** A worker's shell can write outside it (a bare `mktemp` did). Mitigation: read the command list from `tools/run_report.sh` after every run.
- The model's own tool list is not proof; the tools it used are.
- `kit/opencode/worker.sh` caps 2 runs at once (Issue 1 says 3) and defaults to a paid model. Always pass `--model`.

## 3. Check script (`tools/check_video.py`)

| Film | Result |
|---|---|
| Known-bad 30 s test film (`opencode-video-test/film.mp4`) | **All 5** blank stretches found (at 4.93, 9.93, 14.93, 19.93, 24.93 s; 0.33 to 0.37 s each) |
| Fresh render of the same sources with the pinned toolchain | The same 5 |
| Clean control (30 s) | Nothing flagged |
| Control with one blank injected at 10.00 s | 1 blank found |

It scans all 30 frames each second, so it covers every scene change. **It does not check overlap or cut-off text.** A reviewer who can see frames uses `--sheet`.

## 4. Other

- `npx --no-install hyperframes check` and `render` ran in this repo with the pinned versions.
- Kokoro made narration, timing and captions. I did not listen to the audio.
- `./ci.sh` passes.
