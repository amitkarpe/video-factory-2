# Raw files: keep the recipe, not the cooking

Rule adopted by Amit, 4 Dec 2026 (amitkarpe/video-factory#148), for both video factories. Applies to this repo from the NF concept film (Issue 13) on.

| Kind | Examples in Press | Where |
|---|---|---|
| Recipe (small text) | `facts.md`, `spec.json`, `trace.md`, `RUN.md`, briefs, block code, narration text in `spec.json` | Git |
| Costly to redo | a real run on a real system, paid images, narration audio that Amit accepted | one archive on the film's release |
| Cheap to remake | `digest.md`, rendered frames and sheets, audio mixes, review snapshots, `render.mp4` | local only, deleted after release |
| Final | the MP4 (`film.mp4`), poster, captions | release asset (and `~/Downloads/video-factory-2/` for Amit) |

Why: a Press film costs almost nothing to remake from `facts.md` and `spec.json`; the costly part is time on real systems.
Guard: `./ci.sh` fails when any media file is tracked in Git (`.gitignore` also ignores `*.mp4`, `*.wav`, `*.mov`). The 4 Goal 1 screenshots in `brief/screens/` are the only exception.
At every release, re-confirm two things: the Git diff has no media, and the MP4 is on the release. A release is public, so it needs Amit's word first (POLICY stop gate).
