# Check: finished video (run 2)

## 1. Machine checks

`python3 tools/check_video.py film/film.mp4 --min-s 105 --max-s 135`
- file: 1920x1080, 126.6 s, 19.4 MB, audio: yes
- scanned 3797 frames (30/s); content per frame: median 0.349, min 0.0650
- NOT CHECKED: overlap, cut-off text, caption/voice match, facts, look. Needs a reviewer who can see the frames.
- RESULT: nothing flagged by the machine checks

`npx --no-install hyperframes check film`
- Lint: 0 errors, 0 warnings
- Runtime: 0 errors, 0 warnings
- Layout: 0 errors, 0 warnings, 2 info (kick text overlap during crossfades: t=91.773 and t=107.058)
- Motion: 0 errors, 0 warnings
- Contrast: 27/27 text checks pass WCAG AA
- Craft: 0 errors, 7 warnings (film_silent x1; line_unread x6)
- Audio: 0 errors, 0 warnings, 1 info (audio_none)
- Check passed

`ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,duration -of default=nw=1 film/film.mp4`
- video: h264, 1920x1080, 30/1, 126.566667 s
- audio: aac, 126.594646 s

## 2. On-screen text vs facts

| scene | text | claim | result |
|---|---|---|---|
| 1 | An AI that hacks on its own. | 4.1 | ok |
| 1 | The FBI warned about it. | 4.5 | ok |
| 1 | How it works. How we keep it in a box. | 4.3, 6.3 | ok |
| 2 | AI penetration testing, on its own | 4.1 | ok |
| 2 | Open source | 4.2 | ok |
| 2 | One outside AI brain | 4.3 | ok |
| 2 | ARTEX (name) | 4.1 | ok (subject, not a lab control) |
| 3 | Goal + scope / Planner / Worker 1-3 / Practice target (our lab's copy) / Outside AI brain | 4.3, 4.10 | ok |
| 3 | Planner decides. / Worker: one small step. / Stops only when the time budget ends. | 4.3, 4.6 | ok |
| 3 | results back, then repeat | 4.3 | ok |
| 4 | Nov 2026: the FBI warned. | 4.5 | ok |
| 4 | Criminals used it in real attacks. | 4.5 | ok |
| 4 | Dual use: the same engine can help defenders or hurt victims. | section 2 | ok |
| 4 | The original project was taken down in Oct 2026. Copies still exist. | 4.4 | ok |
| 5 | Our lab builds it from a frozen copy of the source | 4.7 | ok ("our lab") |
| 5 | Our lab opens the console only on the same machine | 4.8 | ok ("our lab") |
| 5 | Our lab lets the engine reach only the brain; the target has no internet | 4.9 | ok ("our lab") |
| 5 | Our lab runs one named practice target per run | 4.10 | ok ("our lab") |
| 6 | Scope locked / Look around / Try the weak spot / Proof recorded / Rescan of the fix: negative / Torn down to zero | 5 | ok |
| 6 | Our lab's view (label) | 8 | ok |
| 6 | A script checks it, then a human checks the evidence. | 4.11 | ok |
| 7 | 1. ARTEX is the engine. The safety comes from the lab around it. | 6.1 | ok |
| 7 | 2. A finding is a lead until it is proven. The fix is done only when a rescan says negative. | 6.2, 4.11 | ok |
| 7 | 3. Because criminals used it, we keep it sealed: our own target, no internet, full evidence. | 6.3 | ok |

No on-screen text lacks a supporting claim. No "ARTEX does" for lab controls (claims 7-11 spoken as "Our lab"/"we").

## 3. Forbidden words scan

Commands:
```
grep -n -i -E 'Claude|OpenAI|Anthropic|OpenCode|Kokoro|HyperFrames|GSAP|nmap|Trivy|nuclei|Drupal|Docker|GitHub|model|version|safe by default|v[0-9]+\.' film/index.template.html film/captions.srt film/script.json
```
Result: only two matches, both code, not viewer-visible:
- film/index.template.html:7 `<script src="assets/gsap.min.js"></script>`
- film/index.template.html:155 `const tl = gsap.timeline(...)`
No forbidden word appears in visible text or captions. (No Docker, GitHub, model, version, "safe by default".)

## 4. Captions vs voice

- Text: `film/captions.srt` (31 entries) matches `film/script.json` `say` field entry-by-entry: **0 mismatches**.
- Timing: each SRT start equals the line `start` in `film/timing.json`: **0 mismatches** (tolerance 0.01 s).
- `narration.wav` duration (ffprobe): 126.594646 s. I cannot listen to it; audio quality, pronunciation and pacing are NOT CHECKED.

## 5. Sync

Animations in `film/index.template.html` use LINE ids. Compared each animation's start time to its line's start (`L(id)`): threshold before by >0.4 s or after by >2 s. **0 items out of range.** (All animations start within 0.4 s before to 2 s after their spoken line.)

## 6. Layout by numbers

Script: `notes/layout_check.mjs` (Node ES module, playwright-core, chromium.launch channel chrome). Times tested: 139 (0..126 plus scene starts +1.0 and +3.0). Element-samples: 1284. Findings: 82 (51 OVERFLOW, 31 OVERLAP, 0 OUT-OF-BOUNDS).

First 20 findings:
```
t=2.00 OVERFLOW s1h scene1 scroll=1680x135 client=1680x127 text="An AI that hacks on its own."
t=3.00 OVERFLOW s1h scene1 scroll=1680x135 client=1680x127 text="An AI that hacks on its own."
t=4.00 OVERFLOW s1h scene1 scroll=1680x135 client=1680x127 text="An AI that hacks on its own."
t=5.00 OVERFLOW s1h scene1 scroll=1680x135 client=1680x127 text="An AI that hacks on its own."
t=6.00 OVERFLOW s1h scene1 scroll=1680x135 client=1680x127 text="An AI that hacks on its own."
t=6.00 OVERFLOW s1b scene1 scroll=1680x89 client=1680x85 text="The FBI warned about it."
t=7.00 OVERFLOW s1h scene1 scroll=1680x135 client=1680x127 text="An AI that hacks on its own."
t=7.00 OVERFLOW s1b scene1 scroll=1680x89 client=1680x85 text="The FBI warned about it."
t=24.00 OVERFLOW s2name scene2 scroll=1680x248 client=1680x233 text="ARTEX"
t=25.00 OVERFLOW s2name scene2 scroll=1680x248 client=1680x233 text="ARTEX"
t=26.00 OVERFLOW s3notes scene3 scroll=440x240 client=440x220 text="Planner decides. Worker: one small step. Stops o..."
t=27.00 OVERFLOW s3notes scene3 scroll=440x240 client=440x220 text="Planner decides. Worker: one small step. Stops o..."
t=27.02 OVERFLOW s3notes scene3 scroll=440x240 client=440x220 text="Planner decides. Worker: one small step. Stops o..."
t=28.00 OVERFLOW s3notes scene3 scroll=440x240 client=440x220 text="Planner decides. Worker: one small step. Stops o..."
t=29.00 OVERFLOW s3notes scene3 scroll=440x240 client=440x220 text="Planner decides. Worker: one small step. Stops o..."
t=29.02 OVERFLOW s3notes scene3 scroll=440x240 client=440x220 text="Planner decides. Worker: one small step. Stops o..."
t=30.00 OVERFLOW s3notes scene3 scroll=440x240 client=440x220 text="Planner decides. Worker: one small step. Stops o..."
t=31.00 OVERFLOW s3notes scene3 scroll=440x240 client=440x220 text="Planner decides. Worker: one small step. Stops o..."
t=32.00 OVERFLOW s3notes scene3 scroll=440x240 client=440x220 text="Planner decides. Worker: one small step. Stops o..."
t=33.00 OVERFLOW s3notes scene3 scroll=440x240 client=440x220 text="Planner decides. Worker: one small step. Stops o..."
```
- Out of bounds (x 130-1900, y 40-920): 0.
- Overflow unique elements: #s1h, #s1b, #s2name, #s3notes (text slightly exceeds box height by 8-15 px).
- Overlaps: 31, all decorative (vertical bar crossing horizontal arrows in scene 3; retH bar over s3loop box; s3notes over its own s3n3). No text-vs-text overlap except s3notes/s3n3 (container over its child). Crossfade kick overlaps at t=91.773 and 107.058 are flagged by hyperframes but fall between my sampled times, so NOT caught by my sampling.

## 7. Scene order and counter

- 7 scenes in order (Hook, What it is, How it works, Why it is dangerous, How our lab seals it, One safe example, Three things to remember). Counter text `1 / 7` .. `7 / 7` all present.
- Images: `film/assets/` has `lab-lead-until-verified.png` and `lab-stages-planner-rereads.png`, both names match `brief/screens/crops/` (no other sources). Only `lab-stages-planner-rereads.png` is referenced in `index.template.html` (s6img, alt "Our lab's view" + s6label "Our lab's view"). `lab-lead-until-verified.png` is copied to assets (build.py) but never shown or labelled.

## 8. What was NOT checked

- Audio quality, pronunciation, pacing of `narration.wav` (not listened).
- Visual look/taste and frame sharpness (cannot view images).
- Crossfade kick overlaps at t=91.773 and 107.058 were caught by hyperframes, not by my layout sampling (those times were not in my sample set).
- `film_silent`/`audio_none` hyperframes infos: HTML has no `<audio>` element; narration is muxed into the MP4. Verified MP4 has an aac audio track (ffprobe).

## 9. Verdict

**PASS WITH GAPS**

Problems (13):
1. film/index.template.html (hyperframes layout info, t=91.773 s): kick text "HOW OUR LAB SEALS IT" overlaps the next scene's kick during crossfade. Fix: give each kick its own zone or add data-layout-allow-overlap on the text.
2. film/index.template.html (hyperframes layout info, t=107.058 s): kick text "ONE SAFE EXAMPLE" overlaps the next scene's kick during crossfade. Fix: same as above.
3. film/index.template.html #cap1 (hyperframes craft, line_unread): "Here is how it works, and how we keep it in a box." on screen 2.56 s, under 3.30 s floor. Fix: hold it 4.40 s.
4. film/index.template.html #s1c (hyperframes craft): "How it works. How we keep it in a box." on screen 2.30 s, under 2.63 s floor. Fix: hold it 3.50 s.
5. film/index.template.html #cap6 (hyperframes craft): "It starts with a goal and a fixed scope." on screen 1.80 s, under 2.40 s floor. Fix: hold it 3.20 s.
6. film/index.template.html #cap10 (hyperframes craft): "Each worker writes back what it saw." on screen 1.73 s, under 1.95 s floor. Fix: hold it 2.60 s.
7. film/index.template.html #cap14 (hyperframes craft): "A task can be paused or resumed." on screen 1.76 s, under 1.95 s floor. Fix: hold it 2.60 s.
8. film/index.template.html #cap24 (hyperframes craft): "Then the whole run is torn down to zero." on screen 1.97 s, under 2.40 s floor. Fix: hold it 3.20 s.
9. film/index.template.html #s1h (layout_check): text overflows box by 8 px (scroll 135 vs client 127). Fix: increase box/line height by ~10 px.
10. film/index.template.html #s1b (layout_check): text overflows box by 4 px (scroll 89 vs client 85). Fix: increase box height by ~6 px.
11. film/index.template.html #s2name (layout_check): text overflows box by 15 px (scroll 248 vs client 233). Fix: increase box height by ~20 px.
12. film/index.template.html #s3notes (layout_check): text overflows box by 20 px (scroll 240 vs client 220). Fix: increase container height by ~25 px.
13. film/assets/ + film/index.template.html: `lab-lead-until-verified.png` is copied but never shown or labelled "Our lab's view". Fix: either use it with an "Our lab's view" label or remove it from assets/build.py.

Gaps (NOT CHECKED, could hide problems): audio quality/pronunciation/pacing of narration.wav; visual look and sharpness; crossfade kick overlaps at t=91.773 and 107.058 (caught by hyperframes, between my layout sample times).