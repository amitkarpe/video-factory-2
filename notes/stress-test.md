# Press stress test (Goal 2 scope change, Issue 4)

Started 20:03 SGT, 30 Nov 2026. Target: 5 films from 5 repos by about 22:45 SGT. Free OpenCode models only. Films stay private.
One row per film, filled by the manager from `runs/<slug>/RUN.md`. Times SGT.

| # | Repo | Tracked files / digest | Time | Runs (OK) | Limit events (model, time, reset) | Cost | Check faults | Block that failed |
|---|---|---|---|---|---|---|---|---|
| 1 | a private AWS repository (run folder removed) | 234 / about 58 KB | 20:05 to 20:23 (18 min) | 5 of 5 OK | none | 0 | private profile names and a repeated closing phrase on every line; duplicate lines; scene 5 repeated scene 4 | digest (private names), script |
| 2 | `amitkarpe/ai-provider-capacity` (private) | 21 / about 58 KB | about 20:24 to 20:57 (33 min, two stutter rounds) | 4 of 4 OK | none (`beam-free` ok at 20:51) | 0 | stutter ("each day each day"); personal subscription details on screen (private film only) | script (stutter) |
| 3 | `kcloud1/PenTest` (public) | 248 / about 58 KB | about 20:40 to 20:54 (14 min) | 3 of 3 OK | `beam-free` 429 at 20:50:29, reset about 08:29 1 Dec; `hy4-flash-free` took over | 0 | stutter ("for engineers" x3); padded last scene; duplicate lines; one claim ("514 findings, 1 exploitable") not re-checked | script (padding), digest (a lab password example left out whole) |
| 4 | `amitkarpe/defense-factory` (private) | 768 / about 58 KB (13 files read, 49 left out) | 20:57 to 21:13 (16 min) | 3 of 3 OK | `beam-free` tried first on every run, `hy4-flash-free` finished all 3 | 0 | a person's name in the voice; before/after lines with no fact; filler tails; scene 6 repeats earlier scenes (kept) | script; two test fixtures left out by the secret scan |
| 5 | `amitkarpe/gui-factory` (private) | 254 / about 58 KB (14 files read, 69 left out) | 21:13 to 21:23 (10 min) | 3 of 3 OK | same as film 4 | 0 | chart had a wrong number (Delight 4, fact says 4.5) and mixed units; the same rule said 3 times; filler tails stay after the fix round (kept) | chart (the one time the model chose it) |

Earlier in Goal 2 (not part of the five): `repo-starter` and `sarvam-mcp`, see `notes/press-run-record.md`.

## Guards added for this test

- Digest redaction (`press/redact.py`): account IDs, IPs, emails and internal hostnames are replaced before any model reads the text. The spec check refuses them on screen and in the voice.
- A file with a secret-like line is left out of the digest whole (file:line listed, never the value).

## Rules for Press

Written after film 5. Numbers: 18 worker runs, every one cost 0 (`tools/run_report.sh`: clean) and ended OK. But all 5 films needed at least one manager fix round; the first script was never good enough alone.

1. **Cap the digest at 60 KB and clip the lists.** A 768-file repo became 13 files and 58 KB; it worked. Big repos are fine if the cap counts the whole output.
2. **Redact before reading, and refuse on output.** Free models copy private names, IPs, account IDs and profile names straight onto the screen. Redact in the digest (guard 1) and let `press/validate.py` refuse them (also a person's name).
3. **Check padding and stutter by script, not by eye.** Free models fill the 300-word floor with repeated phrases, the same line ending, duplicate lines and filler tails ("fully", "strictly"). The validator now catches the first three; filler tails come back even after a fix round, so keep a manager read.
4. **Fallback order works; treat a `beam-free` 429 as temporary.** After 20:50 SGT `beam-free` was tried first and `hy4-flash-free` finished every run (0 cost). `deepseek` and `mimo` were out until about 08:30 SGT 1 Dec. Keep the ladder: beam, hy4, deepseek, mimo; stop and report if all fail; never go paid.
5. **Safe blocks for free models: bigtext, cards, flow, beforeafter. Chart needs a manager check.** The model chose chart once (film 5) and put a wrong number and mixed units in it. Charts need numbers copied from a fact with one unit, so check them by hand or leave chart out of the free-model path.

Not measured: audio, taste, and a frame re-read of film 2 after its last rebuild.
