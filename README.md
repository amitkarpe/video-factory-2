# video-factory-2

A factory for short teaching videos, built as a personal learning trial. One Claude manager plans, checks and records. Free OpenCode workers build. Goal 1 compares it, blind, with Factory 1 on "How ARTEX works" ([Issue 1](https://github.com/amitkarpe/video-factory-2/issues/1)).

## Start here

| File | Job |
|---|---|
| `AGENTS.md` | Agent entry and read order (Claude reaches it through `CLAUDE.md`) |
| `INTENT.md` | Why and what, accepted by Amit |
| `POLICY.md` | The one authority: allowed, needs the owner's word, not allowed |
| `SPEC.md` | Requirements and the check list |
| `GOALS.md` | The live goal, milestones and progress |
| `factory/FACTORY.md` | Manager, lanes, roles, test and merge |
| `docs/M1-PROOF.md` | Proof that the worker limits and the check script work |
| `tools/README.md` | The tools, and where each came from |
| `opencode.json` | Worker limits (free models only, no generators, web, subagents or session controls) |

Check: `./ci.sh`. The repository is public (Amit, 2 Dec 2026); rendered films (MP4) stay out of Git.

## Licence

Apache-2.0. See [LICENSE](LICENSE).
