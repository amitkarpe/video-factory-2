#!/usr/bin/env python3
import json, os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

NOMINAL = [
    {"scene": 1, "start": 0, "end": 12},
    {"scene": 2, "start": 12, "end": 27},
    {"scene": 3, "start": 27, "end": 63},
    {"scene": 4, "start": 63, "end": 79},
    {"scene": 5, "start": 79, "end": 105},
    {"scene": 6, "start": 105, "end": 120},
    {"scene": 7, "start": 120, "end": 130},
]


def load_scenes():
    p = os.path.join(HERE, "scenes.json")
    if os.path.exists(p):
        with open(p) as f:
            data = json.load(f)
        data = sorted(data, key=lambda x: x["scene"])
        return data
    return [dict(x) for x in NOMINAL]


def load_timing():
    p = os.path.join(HERE, "timing.json")
    line = {}
    total = None
    if os.path.exists(p):
        with open(p) as f:
            data = json.load(f)
        total = data.get("total")
        for l in data.get("lines", []):
            line[l["id"]] = l["start"]
    return line, total


def parse_srt_time(t):
    t = t.strip().replace(",", ".")
    parts = t.split(":")
    h, m, s = parts
    return int(h) * 3600 + int(m) * 60 + float(s)


def parse_srt(path):
    caps = []
    if not os.path.exists(path):
        return caps
    with open(path) as f:
        text = f.read()
    blocks = re.split(r"\n\s*\n", text.strip())
    for block in blocks:
        lines = block.strip().splitlines()
        if len(lines) < 3:
            continue
        time_line = None
        for ln in lines:
            if "-->" in ln:
                time_line = ln
                break
        if time_line is None:
            continue
        left, right = time_line.split("-->")
        start = parse_srt_time(left)
        end = parse_srt_time(right)
        idx = lines.index(time_line)
        body = " ".join(l.strip() for l in lines[idx + 1:] if l.strip())
        if body:
            caps.append({"s": start, "e": end, "text": body})
    return caps


def main():
    scenes = load_scenes()
    line, timing_total = load_timing()
    total = 126.6
    if timing_total is not None:
        total = round(float(timing_total), 1)

    assets = os.path.join(HERE, "assets")
    os.makedirs(assets, exist_ok=True)
    gsap_src = os.path.join(ROOT, "node_modules", "gsap", "dist", "gsap.min.js")
    gsap_dst = os.path.join(assets, "gsap.min.js")
    if os.path.exists(gsap_src) and not os.path.exists(gsap_dst):
        shutil.copyfile(gsap_src, gsap_dst)
    for img in ("lab-stages-planner-rereads.png", "lab-lead-until-verified.png"):
        src = os.path.join(ROOT, "brief", "screens", "crops", img)
        dst = os.path.join(assets, img)
        if os.path.exists(src) and not os.path.exists(dst):
            shutil.copyfile(src, dst)

    caps = parse_srt(os.path.join(HERE, "captions.srt"))

    with open(os.path.join(HERE, "index.template.html")) as f:
        html = f.read()

    captions_html = ""
    for i, c in enumerate(caps):
        txt = c["text"].replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        captions_html += '  <div class="caption" id="cap' + str(i) + '" style="opacity:0">' + txt + '</div>\n'

    html = html.replace("__COMPOSITION_ATTR__", 'data-composition-id="main"')
    html = html.replace("__LINE__", json.dumps(line))
    html = html.replace("__TOTAL__", json.dumps(total))
    html = html.replace("__SCENES__", json.dumps(scenes))
    html = html.replace("__CAPTIONS_JSON__", json.dumps(caps))
    html = html.replace("<!--__CAPTIONS__-->", captions_html)

    with open(os.path.join(HERE, "index.html"), "w") as f:
        f.write(html)
    print("built film/index.html: " + str(len(scenes)) + " scenes, total " + str(total) + "s, captions " + str(len(caps)))


if __name__ == "__main__":
    main()
