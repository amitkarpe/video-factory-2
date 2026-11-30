# Press run record (Goal 2, Issue 4)

30 Nov 2026, times SGT. One command: `tools/press.sh <repo-dir> <slug>`. Free OpenCode models only.

| | Film 1 | Film 2 |
|---|---|---|
| Repository | `amitkarpe/repo-starter` (public) | `amitkarpe/sarvam-mcp` (public) |
| Film | 137.5 s, 1920x1080, sound, hard captions | about 2 min, same format |
| Time (start to final film) | about 40 min (14 min of it was building the blocks, M1) | about 20 min (4 min 16 s automatic, rest manager review and fix) |
| Under 60 min | yes | yes |
| Worker runs | 4, all OK | 3 counted (facts, script, fix), all OK |
| Model that finished | `beam-free` | `beam-free` |
| Free-limit fallback | not needed | `deepseek-v4.1-flash-free` hit a 429 usage limit on 2 of 2 runs; the worker moved to `beam-free` by itself |
| OpenCode cost (`tools/run_report.sh`) | 0 on every run | 0 on every run |
| Machine checks | hyperframes 0 errors, layout 0 findings, `check_video` clean | same |
| Facts | 18, every quote found word for word | 19, same |
| Faults found (manager or checks) | 4 (all fixed) | 6 (all fixed) |

## Run numbers (all of Goal 2 so far)

- Worker runs counted here: 7 of 7 ended OK on a free model. Not counted: the M1 block builds (2 runs, OK).
- First choice of the day (`deepseek`, `mimo`) is on its limit until about 08:30 SGT 1 Dec. `beam-free` carried all the work, `hy4-flash-free` was not needed.
- Paid model used: none. Paid tool used: none. Public: nothing.

## What the pipeline does and does not prove

- Proven: repo in, film out in one command; a secret scan before any model sees the digest; every fact has a quote found in the digest; limits and layout checked by numbers, not by the model.
- Not proven: audio and pronunciation (nobody listened); taste (only the manager read the frames); that two files of a repository never disagree (film 2 repeated a contradiction between README and AGENTS.md until the manager caught it).
- The first `press.sh` recorded evidence in the wrong folder. It was fixed in PR 8; film 2's cost was then checked by hand on all 3 runs.

## Known gaps

- `check_video` has no check for the film's loudness or silence.
- A digest cap now counts the whole output (PR 8), so a big repository gives fewer files than before. The finished films' facts were written from the earlier, larger digests.
- Reused facts or specs are tied to a fingerprint only for the spec; a changed digest still needs a rerun of facts.

Run records: `runs/repo-starter/RUN.md`, `runs/sarvam-mcp/RUN.md`.
