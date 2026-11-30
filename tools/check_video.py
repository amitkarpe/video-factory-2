#!/usr/bin/env python3
"""Final-MP4 check: file facts plus a blank-frame scan of EVERY frame (30 per second, so every scene change is covered).

  python3 tools/check_video.py film.mp4 [--min-s 105] [--max-s 135] [--silent-ok] [--sheet sheet.jpg]

Needs only python3, ffmpeg and ffprobe. Exit 0 = nothing flagged, 1 = something flagged, 2 = cannot run.
A frame is "nearly blank" when under BLANK of its pixels differ from the frame's most common grey level.
A run of 3+ such frames (0.1 s) is flagged. Calibrated on the known-bad 30 s test film: it finds all five scene changes.

What it does NOT check (needs someone who can look at the frames, use --sheet): overlap, cut-off text,
caption and voice match, facts, how the film looks. A pass here is not a pass on those.
"""
import argparse, json, statistics, subprocess, sys
from collections import Counter

W, H, FPS = 160, 90, 30        # frames are scanned at 160x90 (area-averaged), 30 per second
BLANK, DIFF, RUN = 0.04, 8, 3   # <4% of pixels differ by >8 grey levels, for 3+ frames in a row


def sh(*a):
    return subprocess.run(a, capture_output=True, check=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mp4"); ap.add_argument("--min-s", type=float, default=105); ap.add_argument("--max-s", type=float, default=135)
    ap.add_argument("--silent-ok", action="store_true", help="do not require an audio track")
    ap.add_argument("--sheet", help="also write a contact sheet, one frame per second, for a reviewer who can look")
    a = ap.parse_args()
    try:
        info = json.loads(sh("ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height:format=duration,size",
                             "-of", "json", a.mp4).stdout)
        raw = sh("ffmpeg", "-v", "error", "-i", a.mp4, "-vf", f"fps={FPS},scale={W}:{H}:flags=area,format=gray",
                 "-f", "rawvideo", "-").stdout
    except (OSError, subprocess.CalledProcessError) as e:
        print("cannot run:", getattr(e, "stderr", b"").decode()[-300:] or e); return 2

    bad = []
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), {})
    dur, size = float(info["format"]["duration"]), int(info["format"]["size"])
    has_audio = any(s["codec_type"] == "audio" for s in info["streams"])
    print(f"file: {v.get('width')}x{v.get('height')}, {dur:.1f} s, {size/1e6:.1f} MB, audio: {'yes' if has_audio else 'NO'}")
    if (v.get("width"), v.get("height")) != (1920, 1080): bad.append("size is not 1920x1080")
    if not a.min_s <= dur <= a.max_s: bad.append(f"length {dur:.1f} s is outside {a.min_s:g}-{a.max_s:g} s")
    if not has_audio and not a.silent_ok: bad.append("no audio track")

    n = len(raw) // (W * H); series = []
    for i in range(n):
        h = Counter(raw[i * W * H:(i + 1) * W * H]); mode = h.most_common(1)[0][0]
        series.append(sum(c for g, c in h.items() if abs(g - mode) > DIFF) / (W * H))
    print(f"scanned {n} frames ({FPS}/s); content per frame: median {statistics.median(series):.3f}, min {min(series):.4f}")
    runs, start = [], None
    for i, c in enumerate(series + [1.0]):
        if c < BLANK and start is None: start = i
        elif c >= BLANK and start is not None:
            if i - start >= RUN: runs.append((start / FPS, (i - start) / FPS))
            start = None
    for t, d in runs:
        edge = " (at the very start or end)" if t < 0.5 or t + d > n / FPS - 0.5 else ""
        print(f"BLANK: {t:6.2f} s for {d:.2f} s{edge}")
    if runs: bad.append(f"{len(runs)} nearly blank stretch(es)")
    if a.sheet:
        rows = int(dur // 8) + 1
        sh("ffmpeg", "-v", "error", "-y", "-i", a.mp4, "-vf", f"fps=1,scale=384:216,tile=8x{rows}:padding=4:color=white", "-frames:v", "1", a.sheet)
        print("sheet:", a.sheet)

    print("NOT CHECKED: overlap, cut-off text, caption/voice match, facts, look. Needs a reviewer who can see the frames.")
    print("RESULT:", "FLAGGED: " + "; ".join(bad) if bad else "nothing flagged by the machine checks")
    return 1 if bad else 0


sys.exit(main())
