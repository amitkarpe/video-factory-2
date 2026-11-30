# Goals

The live page: what is being done now, what is next, what the manager needs from the owner.
It records the goal; it grants no authority (`POLICY.md` does).

## Order

| # | Goal | Issue | State |
|---|---|---|---|
| 1 | Make the ARTEX explainer with free OpenCode workers and compare the two factories | [#1](https://github.com/amitkarpe/video-factory-2/issues/1) | **done** (blind vote 30 Nov 2026: Studio kept, Press "very close") |
| 2 | **Press: repo in, film out.** Frozen scene blocks, free models fill data and words | [#4](https://github.com/amitkarpe/video-factory-2/issues/4) | **active** (approved by Amit, 30 Nov 2026 about 18:35 SGT) |

Accepted: Amit, 30 Nov 2026, about 13:20 to 13:28 SGT, on question cards, every choice the recommended one. The card choices are in Issue 1, "Amit's decisions". No exact quote of Amit is on record.

## Milestones (Issue 1)

| M | What | Owner | Proof | State |
|---|---|---|---|---|
| M1 | Setup: starter files, limits, check script, one PR | VF2 (Sonnet 5.5 manager) | [`docs/M1-PROOF.md`](docs/M1-PROOF.md), merged PR (#2) | done |
| M2 | Facts and brief | Chief of staff | Approved fact sheet and brief on Issue 1. **No video work before this** | done (approved by the chief of staff) |
| M3 | First video, 90 minutes | VF2 + free OpenCode workers | MP4 and sources: `film/first.mp4` at 15:22 SGT (24 min) | done |
| M4 | Check and fix, 30 minutes | VF2 + a separate checker worker | Same check list, honest report: [`notes/run-record.md`](notes/run-record.md); `film/fixed.mp4` at 15:36 SGT | done |
| M5 | Blind vote and one-page result | Chief of staff, Amit | Amit's vote, result page (Issue 1, 18:30 SGT) | done |

## Goal 2 milestones (Issue 4)

| M | What | Proof | State |
|---|---|---|---|
| M1 | Freeze the scene blocks from Goal 1 into reusable templates | Templates in `press/`, `hyperframes check` 0 errors | done: PR 7, 19:27 SGT (6 blocks, builder, validator, layout check) |
| M2 | Repo to facts: read a repository, make a fact sheet and a script | Fact sheet with sources; the manager checks the facts | done 19:09 SGT: `runs/repo-starter/facts.md` (18 facts, quotes machine-checked; manager fixed 6 loose lines) |
| M3 | One command: repo in, film out | One MP4 from a repo the manager picks (`repo-starter`) | done 19:18 SGT: `runs/repo-starter/film.mp4` (137.5 s, cost 0, about 40 min from the clock start); record `runs/repo-starter/RUN.md` |
| M4 | Second repo, plus the free-limit fallback proven | Second MP4 (`sarvam-mcp`, a public repo; `local-hub` is private, a stop gate); run record: [`notes/press-run-record.md`](notes/press-run-record.md) | done 30 Nov 19:50 SGT |
| M5 | Amit watches one film | His word on Issue 4 | not started |

Accept when two films from two different repositories pass the checks, each takes under 60 minutes, OpenCode cost is 0, and the result is in `notes/` and here. Model order: `opencode/beam-free`, `opencode/hy4-flash-free`, then `opencode/deepseek-v4.1-flash-free` or `opencode/mimo-v2.6-flash-free` after their limit resets (about 08:30 SGT, 1 Dec 2026).

## Questions for the owner

- None. Gaps found in M1 are on Issue 1 (the M1 note).

## Progress

- 30 Nov 2026, 13:41 SGT: M1 files written; limits and check script proven (see `docs/M1-PROOF.md`). PR next.
- 30 Nov 2026, 15:36 SGT: first video (15:22) and fixed video (15:36) made, 126.6 s, cost 0 on every reported run. Run record: `notes/run-record.md`. Next: the chief of staff makes the blind labels (M5).
- 30 Nov 2026, 18:35 SGT: Goal 1 done (Amit's blind vote: Studio kept, Press very close). Goal 2 (Press) approved by Amit; started 18:38 SGT.
- 30 Nov 2026, 19:30 SGT: Goal 2 M1 merged (PR 7), M2 and M3 done on `repo-starter` (film 1 ready 19:18, 137.5 s, OpenCode cost 0, all on `beam-free`). `tools/press.sh <repo> <slug>` is the one command. Next: film 2 on `local-hub` in one fresh run, with the free-limit fallback proven (M4).
- 30 Nov 2026, 19:55 SGT: Goal 2 M4 done. Film 2 on `amitkarpe/sarvam-mcp` ready 19:50 (about 20 min), OpenCode cost 0 on all runs, `deepseek` free limit hit and `beam-free` took over by itself. Both films pass the checks and took under 60 min. PR 8 merged (Codex round 3). Next: Amit watches one film (M5).
