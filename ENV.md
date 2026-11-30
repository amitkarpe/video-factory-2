# Environment

Status: READY (30 Nov 2026)

- Host: one Mac, local only. Host facts: `~/.agents/host/HOST.md`. No cloud, no PROD.
- Tools: OpenCode 2.4.1, Node + npm (`npm ci`), ffmpeg and ffprobe, python3, `uv` (for Kokoro), `gh`.
- Free OpenCode models are listed by `opencode models | grep free`. Check before use.
- Kokoro model files: `~/.AGENTS-temp/video-factory/kokoro` (or `$KOKORO_DIR`). Not in Git.
- Workers run in worktrees under `~/git/worktrees/video-factory-2/`. Evidence: `~/.AGENTS-temp/video-factory-2/`.
- Run workers with `tools/opencode-standalone` (private server that keeps the env). Check each run with `tools/run_report.sh`.
- No secrets are needed. Do not add any.
