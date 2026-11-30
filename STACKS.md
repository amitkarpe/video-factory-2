# Stacks

Status: DRAFT. Proof is in [`docs/M1-PROOF.md`](docs/M1-PROOF.md). The agent never accepts it.

| Capability | Choice | State | Limits |
|---|---|---|---|
| Workers | OpenCode 2.4.1, free `opencode/...-free` models, `--model` every run, `--standalone` | Trial | Free models may stop; cost must read 0 |
| Manager | Claude Sonnet 5.5 (plans, checks, records) | Adopt | No Claude workers |
| Video | HyperFrames 0.9.20, GSAP 3.15.0, playwright-core 1.64.1 (pinned) | Trial | From Factory 1 commit 5f4bfd2; light 2D `style/swiss-grid` |
| Voice | Kokoro v1.0 (ONNX, local, af_heart) | Trial | Model files outside Git |
| Final check | `tools/check_video.py` (ffmpeg) | Trial | Blank frames, length, size, sound only |
| Hosting, cloud, CI | N/A | N/A | Local Mac only |
