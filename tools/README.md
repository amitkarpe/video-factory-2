# Tools

Small on purpose. Copied from `amitkarpe/video-factory` **commit 5f4bfd26e2b875b6da7c1baa32ae21beaa7bc410** (committed `main`, read with `git show`; Factory 1's working tree was not touched).

| Tool | What | Origin |
|---|---|---|
| `check_video.py` | Final MP4: size, length, sound, every frame scanned for near-blank runs, optional contact sheet. Does **not** check overlap or cut-off text | New. Calibrated on the known-bad 30 s test film |
| `narrate.py` | Kokoro voice, timing and captions for a `script.json` | Kokoro call copied from Factory 1 `narrate_kokoro.py`, simplified |
| `run_report.sh` | Per run: model, cost, tools used, shell commands; flags a paid model, cost above 0, or a tool off the list | New |
| `opencode-standalone` | Runs OpenCode with a private server so `TMPDIR` and env reach the worker | New |
| `../style/swiss-grid/` | Light 2D style (grey, navy, gold) and a scene template | Factory 1 `5f4bfd2` |
| `../package.json` | HyperFrames 0.9.20, GSAP 3.15.0, playwright-core 1.64.1, pinned | Factory 1 `5f4bfd2` |

Not copied: old films, Issues, the "Opus for film workers" rule, anything uncommitted.
