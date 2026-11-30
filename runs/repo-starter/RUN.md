# Run record: Press film 1, `amitkarpe/repo-starter` (public)

All times SGT, 30 Nov 2026. Manager: VF2 (Claude Sonnet 5.5). Builders: free OpenCode `opencode/beam-free` only.

## Times

| Step | Time | Note |
|---|---|---|
| Goal 2 clock start | 18:38 | |
| M1 blocks built (2 worker runs) | 18:41 to 18:55 | merged as PR 7 at 19:27 |
| Digest (17 files, 59,875 bytes, secret scan clean) | 19:06 | `tools/repo_digest.py` |
| Fact sheet (18 facts, every quote found word for word) | 19:06 to 19:08 | 1 worker run |
| Script and spec (7 scenes, 36 lines, 323 words) | 19:08 to 19:09 | 1 worker run |
| Manager fact check: 6 lines not backed by a fact | 19:09 | 1 fix run (3 min incl. my review) |
| `tools/press.sh` (voice, page, checks, render, mux) | 19:16 to 19:18 | 1 automatic layout fix run (a flow word did not fit: "Unconfigured" became "Blank") |
| **Film 1 ready** | **19:18** | **about 40 min after the clock start** (the first 14 min were M1, built once) |

## Result

- `runs/repo-starter/film.mp4`: 1920x1080, 137.5 s, 19.0 MB, sound, hard captions. Private, git-ignored.
- Machine checks: `hyperframes check` 0 errors; `layout_check` 0 findings; `check_video.py` nothing flagged; `press/validate.py` OK.
- Manager read the end frame of all 7 scenes (text fits, blocks fill the area, nothing overlaps).
- **OpenCode cost: 0** on all 4 worker runs of this film (`tools/run_report.sh`: clean). Models: `opencode/beam-free` on all runs, no fallback needed.

## Worker runs (one session, role `script-voice`)

| # | Task | Evidence folder (`~/.AGENTS-temp/video-factory-2/opencode/script-voice/`) | Model | Result |
|---|---|---|---|---|
| 1 | facts | 20261130-190653 | beam-free | OK, cost 0 |
| 2 | script | 20261130-190815 | beam-free | OK, cost 0 |
| 3 | fix 6 lines (manager review) | 20261130-190955 | beam-free | OK, cost 0 |
| 4 | layout fix (automatic, from `press.sh`) | 20261130-191226 | beam-free | OK, cost 0 |

## Faults found and how

| # | Fault | Found by | Fix |
|---|---|---|---|
| 1 | "The editor loads all rules..." (the fact says a coding assistant) | manager read | worker fix run |
| 2 | 4 lines with no supporting fact ("clear owner", "in chat or a record", "before writing code", "goals") | manager checked the digest | worker fix run |
| 3 | Flow node word "Unconfigured" wider than its box | `layout_check` inside `press.sh` | automatic worker fix |
| 4 | `press.sh` edited while it ran, so two copies ran at once and mixed files | manager | stopped all, cleaned, ran once; the mixed log is kept in `~/.AGENTS-temp/video-factory-2/versions/` |

## Not measured or not checked

- Audio and pronunciation (nobody listened). Taste and sharpness (only the manager read frames). Claude token use and time.
- The fully automatic path (no manager fact review) is proven on film 2 (M4).
