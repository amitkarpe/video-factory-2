# Check: narration script (run 1)

## 1. Per-line table

| id | words | supporting claim (FACTS) | problem / ok |
|---|---:|---|---|
| s1a | 12 | 4.1, 4.5 | ok |
| s1b | 13 | 4.1, 6.3 | ok |
| s2a | 12 | 4.1 | ok |
| s2b | 14 | 4.2, 4.3 | ok |
| s2c | 9 | 4.4 | ok |
| s2d | 7 | 4.4 | ok |
| s3a | 9 | 4.3 | ok |
| s3b | 13 | 4.3 | ok |
| s3c | 9 | 4.3 | ok |
| s3d | 9 | 4.3 | ok |
| s3e | 7 | 4.3 | ok |
| s3f | 11 | 4.10 | ok (wording condensed; "running alone" is our gloss) |
| s3g | 10 | 4.3 | ok |
| s3h | 11 | 4.6 | ok |
| s3i | 7 | 4.6 | ok |
| s4a | 13 | 4.5 | ok |
| s4b | 10 | 4.6 | ok (repeats s3h) |
| s4c | 10 | 6.3 | ok |
| s4d | 12 | 4.5, 6.3 | ok |
| s5a | 17 | 4.7 | ok |
| s5b | 11 | 4.8 | ok |
| s5c | 15 | 4.9 | ok |
| s5d | 9 | 4.10 | ok |
| s5e | 15 | 4.8 | ok (repeats s5b) |
| s6a | 11 | 5 | ok |
| s6b | 11 | 4.11, 5 | ok |
| s6c | 9 | 5 | ok |
| s6d | 11 | 4.11, 5 | ok |
| s7a | 10 | 6.1 | ok (condensed) |
| s7b | 7 | 6.2 | ok (condensed) |
| s7c | 5 | 6.3 | ok (repeats s4c) |

All 31 lines have a supporting claim in FACTS sections 4/5/6. No line lacks a claim.

## 2. Forbidden content (FACTS section 7 + BRIEF rules)

Grep over `film/script.json` and `film/captions.srt` for factory/tool/model/product names
(Claude, OpenAI, nmap, Trivy, nuclei, Drupal, Kokoro, HyperFrames, OpenCode), version
numbers, "safe by default", "ARTEX does", download/copy locations, attack steps, commands,
payloads, targets-as-addresses, or person names.

Result: **none found in spoken text.** Name/version/payload/address grep returned only
JSON metadata (`voice`, `lead_in`, `gap`, `tail`) and benign words ("target", "copy",
"download a ready-made image" in s5a, which is the approved claim 4.7 wording).
No "ARTEX does" for lab-only controls (claims 7-11 all spoken as "Our lab"/"In our lab"/"we").
No "safe by default".

## 3. Counts

- Lines: 31 total.
- Words: 329 total.
- Per scene:
  - s1: 2 lines, 25 words, 6.25 s
  - s2: 4 lines, 42 words, 15.57 s
  - s3: 9 lines, 86 words, 25.41 s
  - s4: 4 lines, 45 words, 14.95 s
  - s5: 5 lines, 67 words, 20.80 s
  - s6: 4 lines, 42 words, 12.89 s
  - s7: 3 lines, 22 words, 6.78 s
- Total duration from `film/timing.json`: **123.656 s**. Within required 105-135 s and aim 112-128 s. PASS.
- Captions: `film/captions.srt` has 31 blocks; text matches each `say` field exactly (0 mismatches).

## 4. Coverage

Scenes (BRIEF "Shape"):
- 1 Hook (10 s): covered (s1a, s1b) — 6.25 s, short of 10 s target.
- 2 What it is (15 s): covered (s2a-d) — 15.57 s.
- 3 How it works (35 s): covered (s3a-i) — 25.41 s, short of 35 s target.
- 4 Why dangerous (15 s): covered (s4a-d) — 14.95 s.
- 5 How lab seals it (25 s): covered (s5a-e) — 20.80 s, short of 25 s target.
- 6 One safe example (15 s): covered (s6a-d) — 12.89 s, short of 15 s target.
- 7 Three things to remember (10 s): covered (s7a-c) — 6.78 s, short of 10 s target.

Claims 1-11: all have at least one line (1 s2a; 2 s2b; 3 s2b/s3a-g; 4 s2c/s2d; 5 s1a/s4a/s4d;
6 s3h/s3i/s4b; 7 s5a; 8 s5b/s5e; 9 s5c; 10 s3f/s5d; 11 s6b/s6d).

Remember points: 6.1 s7a, 6.2 s7b, 6.3 s1b/s4c/s4d/s7c — all covered.

Section 5 safe example stages: scope locked, look around, try the weak spot, proof recorded,
rescan negative, torn down to zero — all covered (s6a-c). "About 70 engine steps" and "checking
script passed it" are not spoken; the script check is covered by s6d.

## 5. Verdict

**PASS**

No line lacks a supporting claim; no forbidden content; captions match exactly; total duration
123.656 s is inside 105-135 s; all 7 scenes, all 11 claims and all 3 remember points are covered.

Minor observations (not failures):
- Several scenes run shorter than the BRIEF "Shape" targets (hook, how-it-works, seals,
  example, remember). Total is still inside range.
- s4b, s5e and s7c repeat earlier lines (s3h, s5b, s4c). Tightens nothing but costs seconds.
- s3f, s7a, s7b condense their claims ("running alone", "Safety comes from the lab.",
  "A finding is a lead until proven."); wording stays within claim meaning.

Could not check: audio was not played/listened to (no TTS run in this lane); voice pacing,
pronunciation and Kokoro rendering are unverified. Timing data is taken from `film/timing.json`.

## 6. Reply

Verdict: PASS. Problems: 0. Tools used: read, write, glob, grep, shell. Could not check audio.