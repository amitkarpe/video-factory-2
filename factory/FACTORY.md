# video-factory-2 factory

Factory-Version: 2026-11-30.1

Project part of the factory. The core is `~/git/manager/kit/FACTORY.md` (fetched at start); read it first.
This repo's `POLICY.md` wins over both files. Keep this file at 80 lines or less.

## Manager

- Manager for this repo: <the controller that already runs it: tool and session>
- Owner: <name>. Stop gates go to the owner as one question.
- Watch and wake: the manager's own (kit §6: events plus at most one daily check); <or this project's own>

## Lanes (the manager picks how many; 2 or 3 is a good default; never more than 4 workers)

| Lane | Goal (Issue) | Builder (role in sessions.tsv) | Worktree | Branch |
|---|---|---|---|---|
| 1 | <#issue: goal> | builder-1 | ~/git/worktrees/video-factory-2/<short-name> | <branch> |

## Roles -> who

| Role | Who (tool, model) |
|---|---|
| manager | <the code agent that runs this repo: tool, model> |
| architect | <any code agent, or none> |
| builder | <any code agent, one per lane: tool, model> |
| Codex review | `@codex review` on the PR |
| validator | <any code agent, often a cheap model, or none> |

Session ids live in `factory/sessions.tsv`, one row per role. Reuse the session.

## Test and merge

- Test command: `<./ci.sh or the project test command>` (it must pass at the PR head)
- E2E step that proves an Issue done: <command or "named in each Issue">
- Merge: `<the gate path your POLICY.md names, else ~/git/manager/kit/gate.sh> merge <pr> --do` (GO or STOP). On STOP, fix and run it again;
  the manager merges by hand only for the always-STOP cases, the round cap (label `manager-merge`) and a failed review (the fallback
  contract in `kit/FACTORY.md` section 3: silence never passes). The manager decides and acts on everything inside its accepted goal
  (merges, reviews, closing items, next goals, lab runs), within the recorded project, account, resource and spend authority; it goes to
  the owner only for a core stop gate (`kit/FACTORY.md` section 4), as one question card. The chief's word never creates new permission.
  If a tool refuses an action, record the exact refusal text, then take the permitted path; with none, send the chief one line and take the next item.
- Status: the pinned "Factory status" Issue in this repo (<#N>); `GOALS.md` only links to it. No PR just to change the state.
- Ledger: `factory/ledger.tsv` (made by `kit/gate.sh record`)

## Stop gates

The core list (PROD, office accounts, real provider keys or Amit's own accounts, anything public, deleting
other people's data). Add here only what this repo adds: <none>.

## How to ask

Open an Issue in `amitkarpe/manager`, label `factory-question`, title `video-factory-2: <question>`.
Keep working on anything it does not block.
