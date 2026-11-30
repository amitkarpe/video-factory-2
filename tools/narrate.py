#!/usr/bin/env python3
"""Free local narration: one Kokoro take per script line, joined into one track, with timing and captions.

  uv run --python 3.12 --with kokoro-onnx --with soundfile --with numpy python tools/narrate.py <film-dir>

<film-dir>/script.json: {"voice": {"name": "af_heart", "speed": 1.0}, "lead_in": 1.0, "gap": 0.5, "tail": 2.0,
                         "lines": [{"id": "s01", "say": "Spoken text", "caption": "Optional caption (default: say)"}]}
Writes in <film-dir>: audio/<id>.wav, assets/narration.wav (48 kHz mono 16-bit), timing.json, captions.srt.
Kokoro call copied from amitkarpe/video-factory 5f4bfd2 films/defense-factory/release-v0130/src/narrate_kokoro.py.
Model files are not in Git: $KOKORO_DIR (default ~/.AGENTS-temp/video-factory/kokoro) holds kokoro-v1.0.onnx and voices-v1.0.bin.
No network, no cost. Both factories use the same voice (af_heart, speed 1.0) in the Goal 1 comparison.
"""
import json, os, pathlib, sys
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

SR = 48000
film = pathlib.Path(sys.argv[1]).resolve(); script = json.loads((film / "script.json").read_text())
V = script.get("voice", {"name": "af_heart", "speed": 1.0})
M = pathlib.Path(os.environ.get("KOKORO_DIR", pathlib.Path.home() / ".AGENTS-temp/video-factory/kokoro"))
k = Kokoro(str(M / "kokoro-v1.0.onnx"), str(M / "voices-v1.0.bin"))
(film / "audio").mkdir(exist_ok=True); (film / "assets").mkdir(exist_ok=True)


def ts(x):
    h, r = divmod(x, 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",")


t, parts, timing, srt = script.get("lead_in", 1.0), [], [], []
for i, line in enumerate(script["lines"], 1):
    x, sr = k.create(line["say"], voice=V["name"], speed=V.get("speed", 1.0), lang="en-us")
    sf.write(film / "audio" / f"{line['id']}.wav", x, sr, subtype="PCM_16")
    x = np.interp(np.arange(int(len(x) * SR / sr)) * sr / SR, np.arange(len(x)), x) if sr != SR else x
    dur = len(x) / SR
    parts.append((t, x)); timing.append({"id": line["id"], "start": round(t, 3), "dur": round(dur, 3)})
    srt.append(f"{i}\n{ts(t)} --> {ts(t + dur)}\n{line.get('caption', line['say'])}\n")
    t += dur + script.get("gap", 0.5)
total = t - script.get("gap", 0.5) + script.get("tail", 2.0)
track = np.zeros(int(total * SR))
for at, x in parts: track[int(at * SR): int(at * SR) + len(x)] = x
sf.write(film / "assets" / "narration.wav", track, SR, subtype="PCM_16")
(film / "timing.json").write_text(json.dumps({"total": round(total, 3), "lines": timing}, indent=2) + "\n")
(film / "captions.srt").write_text("\n".join(srt))
print(f"{len(timing)} lines, total {total:.1f} s -> {film}/assets/narration.wav, timing.json, captions.srt")
