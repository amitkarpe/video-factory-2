# Run record: Press film 2, `amitkarpe/sarvam-mcp` (public)

All times SGT, 30 Nov 2026. Manager: VF2 (Claude Sonnet 5.5). Builders: free OpenCode only.
Film 2 was first planned on the private `local-hub` repo. That needs private data to reach a model (a stop gate in `factory/FACTORY.md`), so a public repository was used instead.

## Times

| Step | Time | Note |
|---|---|---|
| `tools/press.sh` start (digest, facts, script, voice, page, checks, render) | 19:30:32 | one command, repo in |
| Film ready (automatic path, no manager review) | 19:34:48 | 4 min 16 s; hyperframes 0 errors, layout 0 findings, check_video clean |
| Manager read: 5 faults found | 19:36 | see below |
| Fix worker run, then rebuild with `tools/press.sh` | 19:37 to 19:50 | fix 1 min; rebuild 1 min 29 s |
| **Film 2 final** | **19:50** | **about 20 min after the start, including the manager review** |

## Result

- `runs/sarvam-mcp/film.mp4`: 1920x1080, about 19.4 MB, sound, hard captions, 7 scenes, 36 lines, 300 words. Private, git-ignored.
- Machine checks (final): `hyperframes check` 0 errors; `layout_check` 0 findings; `check_video.py` nothing flagged; `press/validate.py` OK; `check_facts.py` 19 facts, every quote found word for word.
- Manager read the end frame of all 7 scenes: text fits, nothing overlaps.
- **OpenCode cost: 0** on all 3 worker runs (`tools/run_report.sh`, run by hand after the film; the automatic cost check in this first version of `press.sh` looked in the wrong folder and recorded nothing, fixed in PR 8).

## Worker runs (one session, role `script-voice`)

| # | Task | Evidence folder (`~/.AGENTS-temp/video-factory-2/opencode/script-voice/`) | Models tried | Result |
|---|---|---|---|---|
| 1 | facts | 20261130-193032 | deepseek-v4.1-flash-free (429 usage limit) then beam-free | OK, cost 0. Report flagged the read-only `ls` tool; cost and model were clean |
| 2 | script | 20261130-193146 | deepseek (429) then beam-free | OK, cost 0, clean |
| 3 | fix 5 faults (manager review) | 20261130-193717 | beam-free | OK, cost 0, clean |

## Free-limit fallback proof

The ladder was started on purpose with `deepseek-v4.1-flash-free` first. It answered with a usage limit (429) on both runs and the worker moved to `beam-free` by itself, no paid model touched (`tried=` in the status lines above). `mimo-v2.6-flash-free` is also on its limit; both reset about 08:30 SGT 1 Dec. `hy4-flash-free` was not needed.

## Faults found and how

| # | Fault | Found by | Fix |
|---|---|---|---|
| 1 | Two repository files disagreed (AGENTS.md "OAuth only, no API keys"; README "no key up front, saved in `~/.sarvam/credentials`"). The first film repeated both | manager read | fact F10 removed, 3 spec places rewritten to the README story |
| 2 | Chart title and note said "fact sheet" (about the film, not the project) | manager read | rewritten |
| 3 | 7 filler lines ("right now indeed", "very last resort", "first of all carefully") | manager read | rewritten from facts |
| 4 | Same sentence in two scenes (27 tools, two namespaces) | manager read | one removed |
| 5 | `run_report` flagged the read-only `ls` tool | automatic report | `ls` added to the allowed list (PR 8) |
| 6 | The first `press.sh` looked for evidence in the wrong folder (the worktree name), so its worker table and cost check were empty | manager | fixed in PR 8 |

## Not measured or not checked

- Audio and pronunciation (nobody listened). Taste: the film is plain, a few lines still end in "now". Claude token use and time.
- The facts were not re-checked by a second reader; the quote checker proves a quote exists, not that the claim is the best reading.
