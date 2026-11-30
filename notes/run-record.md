# Run record: Goal 1, Factory 2 (VF2), "How ARTEX works"

All times are SGT, 30 Nov 2026. Written by the VF2 manager (Claude Sonnet 5.5). Status: first video and fixed video made; the blind vote (M5) has not happened.

## Times

| Event | Time |
|---|---|
| Clock start (first worker started) | 14:57:38 |
| First MP4 (`film/first.mp4`) | 15:22 (about 24 min after start) |
| Independent check of the first MP4 finished | 15:29 |
| Fix round | 15:32 to 15:36 (4 min; the limit is 30) |
| Fixed MP4 (`film/fixed.mp4`) | 15:36 (about 39 min after start; the limit was 90 + 30) |

## Result

- Both files: 1920x1080, 30 fps, 126.6 s, AAC sound, hard captions from `film/captions.srt`. Voice: Kokoro af_heart, speed 1.0.
- Machine checks pass on both (`tools/check_video.py`: nothing flagged; `hyperframes check`: 0 errors, 7 warnings about short caption times).
- Difference between first and fixed: scene 7 shows the second real screen, labelled "Our lab's view". Nothing else.
- Files are private and in this checkout only (`*.mp4` and `*.wav` are git-ignored). Sources are in Git (`film/`).

## Who did what

| Role | Model | Runs | Failed |
|---|---|---|---|
| script-voice | `opencode/beam-free` (started on deepseek, then mimo, both hit the free limit) | 4 | 2 (free limit) |
| scenes | `opencode/beam-free` (first try on deepseek and mimo) | 8 | 1 failed (free limit), 1 killed by the manager to change model |
| checker | `opencode/beam-free` | 2 | 0 |

- Reported OpenCode cost: **0** on 12 of the 14 runs (`tools/run_report.sh`: RESULT clean). The other 2 runs (both refused by the free limit at 15:01) had no cost field.
- Claude use: **not measured**. The manager (Sonnet 5.5) planned, wrote about 15 briefs, read frames and recorded. It wrote no film file. No Claude subagents or workers.
- Models used: `opencode/beam-free` for all finished work. `opencode/deepseek-v4.1-flash-free` and `opencode/mimo-v2.6-flash-free` stopped about 15:00 with a free usage limit (HTTP 429, retry after about 17.5 hours). `opencode/hy4-flash-free` was not needed.

## Failed tries and faults (honest list)

| # | What went wrong | Found by | Fix |
|---|---|---|---|
| 1 | Free limit on two models at about 15:00 | worker.sh failure | switched to `beam-free`, noted on Issue 1 |
| 2 | First narration only 93.8 s (voice speaks about 3.2 words/s) | manager | revision brief; final 126.6 s |
| 3 | Script had repeats and an unsupported phrase ("running alone"); checker run 1 passed it | manager (checker too soft) | manager review fixes through script-voice; checker run 2 was stricter |
| 4 | The two approved screens showed tool and model names | manager | cropped to the parts without names |
| 5 | Silent draft 1: text far too small, 60 percent of the frame empty, scene 3 lines crossed boxes, labels overlapped | manager reading frames | scenes run 2 with exact sizes and positions |
| 6 | Run 2 scene 3: arrow heads huge, notes over boxes, arrows into empty space; scene 4 text over cards | manager | scenes run 3 |
| 7 | Run 3 scene 4 rows drawn on top of each other (CSS `position:absolute`) | manager | scenes run 4 |
| 8 | Second approved screen copied but never shown | checker run 2 | fix round: shown in scene 7 |
| 9 | Scene 7 label ended 4 px below the safe line | manager, with the checker's layout script | scenes run 6 |

Faults left (not fixed): four text boxes are 4 to 20 px shorter than their text (not visible); six short captions are on screen less than the HyperFrames reading floor because they follow the voice; scene 6 leaves the lower third light; the bottom line of the second screen crop is slightly clipped.

## Not measured or not checked

- Audio quality and pronunciation: nobody listened (no agent can).
- Sharpness and taste: only a manager read the frames; the checker cannot see pictures.
- Claude token use and Claude time.
- Whether the `check_video.py` blank-frame scan has false negatives on very short fades (it scans 30 frames per second).

## Findings about the factory

- `worker.sh` runs at most 2 jobs at once, so 3 lanes were not possible at the same time.
- The free models share one account limit. When two hit it, only `beam-free` was left.
- `beam-free` writes working HTML and CSS but misjudges layout. It needed exact pixel positions in the brief. A checker that measures with a browser script found real problems that a text-only review did not.
