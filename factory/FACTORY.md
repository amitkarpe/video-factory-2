# video-factory-2 factory

Factory-Version: 2026-11-30.1

Project part of the factory. The core is `~/git/manager/kit/FACTORY.md` (fetched at start); read it first.
This repo's `POLICY.md` wins over both files. Keep this file at 80 lines or less.

## Manager

- Manager for this repo: VF2, Claude Sonnet 5.5 in its own T3 Code chat (Claude plans, checks and records only).
- Owner: Amit, through the chief of staff. Stop gates go to the owner as one question.
- Watch and wake: the manager's own (kit §6). Workers report when done; no polling loops.

## Lanes (the manager picks how many; never more than 3 OpenCode workers at once, Issue 1)

| Lane | Goal (Issue) | Builder (role in sessions.tsv) | Worktree | Branch |
|---|---|---|---|---|
| 1 | #1 Goal 1: ARTEX explainer | script-voice | ~/git/worktrees/video-factory-2/script-voice | script-voice |
| 2 | #1 | scenes | ~/git/worktrees/video-factory-2/scenes | scenes |
| 3 | #1 | checker (does not edit the video) | ~/git/worktrees/video-factory-2/checker | checker |

Lanes start in M3, not before. Use fewer if that is enough.

## Roles -> who

| Role | Who (tool, model) |
|---|---|
| manager | VF2: Claude Sonnet 5.5 |
| architect | none |
| builder | OpenCode, `opencode/deepseek-v4.1-flash-free` first (`--model` every run; allowed list in `POLICY.md`) |
| Codex review | `@codex review` on the PR; fallback: one independent reviewer at the full head SHA (kit §3) |
| validator | a separate OpenCode checker worker (free model), then `tools/check_video.py` |

Session ids live in `factory/sessions.tsv`, one row per role. Reuse the session.
**`kit/opencode/worker.sh` defaults to a paid `opencode-go/` model and caps 2 runs at once: always pass `--model`; run `tools/run_report.sh` on every run.**

## Test and merge

- Test command: `./ci.sh` (it must pass at the PR head; post `CI_EXIT=0` and the head SHA on the PR)
- E2E step that proves an Issue done: named in each Issue (M1: `docs/M1-PROOF.md`)
- Merge: `~/git/manager/kit/gate.sh merge <pr> --do` (GO or STOP). A `POLICY.md` change is always STOP there, so the manager merges
  by hand after the exact-head review (Codex, else the independent fallback with the full 40-character SHA). Silence never passes.
  Issue 1 M1 authorizes this repo's manager to merge its own setup PR once the checks pass. The chief's word never creates new permission.
  If a tool refuses an action, record the exact refusal text, then take the permitted path; with none, send the chief one line.
- Status: Issue 1 (no separate status Issue; `GOALS.md` links to it). No PR just to change the state.
- Ledger: `factory/ledger.tsv` (made by `kit/gate.sh record`)

## Stop gates

The core list (PROD, office accounts, real provider keys or Amit's own accounts, anything public, deleting
other people's data). This repo adds, from Issue 1: any OpenCode cost above 0, a paid model, a new account or login, facts that need
attack steps or private data.

## How to ask

Open an Issue in `amitkarpe/manager`, label `factory-question`, title `video-factory-2: <question>`.
Keep working on anything it does not block. For Goal 1 questions, write on Issue 1 (the chief of staff reads it).
