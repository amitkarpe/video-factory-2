# Specification

Status: ACTIVE
Context: PERSONAL
Environment: LOCAL (one Mac, no cloud)

## Objective

Goal 1 ([Issue 1](https://github.com/amitkarpe/video-factory-2/issues/1)): make a useful "How ARTEX works" video for juniors and interns with free OpenCode workers, and compare it blind with Factory 1's video made from the same facts. Authority is in `POLICY.md`, not here.

## MUST

- Both factories get the same approved fact sheet, learning goals, real screens and Kokoro voice. Neither sees the other's script, files or video before the vote.
- 90 minutes from start to a first video (setup does not count), then one fix round of up to 30 minutes after a check on the same list. Keep the first and the fixed version.
- Deliver a 1920x1080 MP4 of 105 to 135 s with sound and captions, plus the source files. About 2 minutes, 2D, light. No factory, tool or model name on screen.
- No step-by-step attack instructions. Plain short English.
- Record: start and end times, models, number of runs, reported OpenCode cost, Claude use (or "not measured"), failed tries, wrong facts, visual faults and fixes.
- All OpenCode runs use an allowed free model and report cost 0 (`tools/run_report.sh`).

## Check list (same for both)

| Check | How | Machine? |
|---|---|---|
| Every claim matches the fact sheet | Separate checker, line by line | Reviewer |
| Length, size, sound | `tools/check_video.py` | Yes |
| Captions match the voice | Reviewer compares `captions.srt` with the narration | Reviewer |
| `hyperframes check` has 0 errors | `npx --no-install hyperframes check <film>` | Yes |
| Blank frames | `tools/check_video.py` scans every frame (30 per second, so every scene change) | Yes |
| Overlap and cut-off text | **Not done by any script.** A reviewer who can see frames reads the 1-per-second contact sheet (`--sheet`) | Reviewer |
| What was not checked | The separate checker says so in its report | Reviewer |

## Out of scope

Publishing, a second film, paid tools, merging or retiring a factory. Hard limits are in `POLICY.md`.

## Milestones

M1 Setup (this PR) · M2 Facts and brief (chief of staff) · M3 First video · M4 Check and fix · M5 Compare. Details and owners: `GOALS.md`.

## Verification

- M1: the OpenCode limits and the check script are proven in [`docs/M1-PROOF.md`](docs/M1-PROOF.md).
- Goal 1: Amit has voted on two videos made from the same approved facts; the one-page result lists quality, faults, time, cost and Claude use for both and says what was not measured.

## Acceptance

Issue 1, "Done when". If free models stop working first, the goal stops and records that as the result.
