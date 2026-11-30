# Press stress test (Goal 2 scope change, Issue 4)

Started 20:03 SGT, 30 Nov 2026. Target: 5 films from 5 repos by about 22:45 SGT. Free OpenCode models only. Films stay private.
One row per film, filled by the manager from `runs/<slug>/RUN.md`. Times SGT.

| # | Repo | Tracked files / digest | Time | Runs (OK) | Limit events (model, time, reset) | Cost | Check faults | Block that failed |
|---|---|---|---|---|---|---|---|---|
| 1 | `amitkarpe/aws-factory` (private) | 234 / | | | | | | |
| 2 | `amitkarpe/ai-provider-capacity` (private) | 21 / | | | | | | |
| 3 | `kcloud1/PenTest` (public) | 248 / | | | | | | |
| 4 | `amitkarpe/defense-factory` (private) | 768 / | | | | | | |
| 5 | `amitkarpe/gui-factory` (private) | 254 / | | | | | | |

Earlier in Goal 2 (not part of the five): `repo-starter` and `sarvam-mcp`, see `notes/press-run-record.md`.

## Guards added for this test

- Digest redaction (`press/redact.py`): account IDs, IPs, emails and internal hostnames are replaced before any model reads the text. The spec check refuses them on screen and in the voice.
- A file with a secret-like line is left out of the digest whole (file:line listed, never the value).

## Rules for Press

(written at the end)
