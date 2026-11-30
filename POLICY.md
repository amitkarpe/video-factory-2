# Policy

Status: ACTIVE, accepted by Amit, 30 Nov 2026 (about 13:20 to 13:28 SGT, question cards; recorded in [Issue 1](https://github.com/amitkarpe/video-factory-2/issues/1)). **The owner owns this file.**

`POLICY.md` decides authority. `SPEC.md` decides requirements. `INTENT.md` decides why and what. Real controls (platform rules, OpenCode permission rules) always govern; text cannot widen them. If in doubt, take the narrower action.

## Principles

- KISS-FIRST: the smallest working solution. Free tools only.
- Claude plans, checks and records. Free OpenCode workers build the video. No Claude workers or Claude subagents.
- Proof is a real run and a read-back, not a claim. A model's own list of its tools is not proof.

## Allowed with no approval

| Action | Limit |
|---|---|
| Read anything in scope | Read-only |
| Local setup, builds, renders and checks | This repo, its worktrees, `~/.AGENTS-temp/video-factory-2/` |
| Branches, commits, PRs and Issues in this repo | No force push. No bypass of a platform control |
| Merge this repo's own PRs inside Goals 1 and 2 | After the repo checks and the kit review rules pass at the exact head ([`factory/FACTORY.md`](factory/FACTORY.md)). Set by Issue 1, M1; extended to Goal 2 by Amit's approval of Issue 4 (30 Nov 2026, about 18:35 SGT) |
| Run OpenCode workers (up to 3 at once) | Only `opencode/deepseek-v4.1-flash-free`, `opencode/mimo-v2.6-flash-free`, `opencode/hy4-flash-free`, `opencode/beam-free`. Each still listed as free. Pass `--model` every time. **Goal 2 order** (Issue 4): `beam-free`, `hy4-flash-free`, then deepseek or mimo after their limit resets (about 08:30 SGT, 1 Dec 2026) |
| Read a repository for Press (Goal 2) | Only the repository the manager picks, as a bounded text digest with secret files left out and a secret-pattern scan that must be clean. Repo content goes to free OpenCode models only |
| Free local voice | Kokoro on this Mac |

## Needs the owner's word (through the chief of staff)

Any cost above 0. A paid model. A new account or login. Anything public (publish, upload, release, making the repo public). Deleting work this goal did not create. Facts that cannot be checked without attack steps or private data. Retiring or merging a factory.

## Not allowed

| Rule | Enforced by |
|---|---|
| No `opencode-go/` model and no model without `-free` in its name. No silent fallback to another model. If free models stop working, stop | `opencode.json` (`enabled_providers: opencode`), `--model` on every run, `tools/run_report.sh` |
| No image or video generator, web tool, subagent, Code Mode, timer or session or worktree control for workers | `opencode.json` limits, proven in [`docs/M1-PROOF.md`](docs/M1-PROOF.md) |
| No Antigravity or personal Google login. No OpenAI key. No Powermove or v2video | Text only |
| No secrets, keys, tokens, real account IDs, private names or private host details in prompts, films or Git | `.gitignore`; otherwise text only |
| Films and sources stay private. Do not publish or upload a film | Private repo; text only |
| No shell-command lock: a worker's shell can still touch folders outside its worktree | **Not enforced.** Mitigation: TMPDIR set, read the command list in `tools/run_report.sh` |
| No message to Factory 1 and no reading of its chats. No old films, Issues or its "Opus for film workers" rule | Text only |

## How we work

- Stop at once if any OpenCode run reports a cost above 0. Write it on the active Goal's Issue (Issue 1, then Issue 4 for Goal 2). Never switch to a paid model.
- Workers write files in their own worktree and report. They do not push, open PRs or merge. The manager does.
- Questions and milestone notes go on the active Goal's Issue (Issue 4 for Goal 2), short, with the identity header and the time in SGT.
- Escalate one specific decision after all useful in-scope work is done.

## Stop gates

The Issue 1 list: any cost above 0, a paid model, a new account or login, anything public, deleting work this goal did not create, facts that need attack steps or private data. Plus the core list in `AGENTS.md`.
