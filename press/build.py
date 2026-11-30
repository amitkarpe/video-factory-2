#!/usr/bin/env python3
import json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def fail(msg):
    print(msg)
    sys.exit(1)


def validate(spec_path):
    validate_py = os.path.join(HERE, "validate.py")
    r = subprocess.run([sys.executable, validate_py, spec_path])
    if r.returncode != 0:
        fail("validate.py failed; stopping build")


def load_timing(film_dir):
    p = os.path.join(film_dir, "timing.json")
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


def compute_cues(line_ids, timing_map, n_items):
    line_starts = [timing_map[lid] for lid in line_ids]
    last = line_starts[-1] if line_starts else 0.0
    cues = []
    for i in range(n_items):
        if i < len(line_ids):
            cues.append(float(line_starts[i]))
        else:
            extra = i - len(line_ids) + 1
            cues.append(float(last + 0.5 * extra))
    return cues


def fmt(t):
    return f"{float(t):.3f}"


def main():
    if len(sys.argv) < 2:
        fail("usage: python3 press/build.py <film-dir>")
    film_dir = sys.argv[1]
    spec_path = os.path.join(film_dir, "spec.json")
    if not os.path.exists(spec_path):
        fail(f"missing {spec_path}")

    validate(spec_path)

    with open(spec_path) as f:
        spec = json.load(f)

    timing_map, timing_total = load_timing(film_dir)
    total = timing_total if timing_total is not None else 0.0
    total = round(float(total), 3)

    # copy gsap
    assets = os.path.join(film_dir, "assets")
    os.makedirs(assets, exist_ok=True)
    gsap_src = os.path.join(ROOT, "node_modules", "gsap", "dist", "gsap.min.js")
    gsap_dst = os.path.join(assets, "gsap.min.js")
    if os.path.exists(gsap_src) and not os.path.exists(gsap_dst):
        shutil.copyfile(gsap_src, gsap_dst)

    caps = parse_srt(os.path.join(film_dir, "captions.srt"))

    scenes_spec = spec.get("scenes", [])
    # compute scene starts/ends
    scene_infos = []
    for i, s in enumerate(scenes_spec):
        line_ids = s.get("lines", [])
        start = float(timing_map[line_ids[0]])
        if i + 1 < len(scenes_spec):
            next_ids = scenes_spec[i + 1].get("lines", [])
            end = float(timing_map[next_ids[0]])
        else:
            end = float(total)
        scene_infos.append({"scene": i + 1, "start": round(start, 3), "end": round(end, 3)})

    # write scenes.json
    scenes_json_path = os.path.join(film_dir, "scenes.json")
    with open(scenes_json_path, "w") as f:
        json.dump(scene_infos, f, indent=2)
        f.write("\n")

    # import blocks
    sys.path.insert(0, HERE)
    import blocks

    N = len(scenes_spec)
    scene_html_parts = []
    gsap_parts = []
    for i, s in enumerate(scenes_spec):
        n = i + 1
        block = s.get("block")
        data = s.get("data", {})
        kicker = s.get("kicker", "")
        line_ids = s.get("lines", [])
        n_items = blocks.item_count(block, data)
        cues = compute_cues(line_ids, timing_map, n_items)
        html, gsap_lines = getattr(blocks, block)(n, data, cues, kicker=kicker)
        # first scene opacity
        if n == 1:
            html = html.replace(f'<div id="sc1" class="scene">', '<div id="sc1" class="scene" style="opacity:1">', 1)
        scene_html_parts.append(html)
        # gsap assembly
        gsap_parts.append(f"/* scene {n} */")
        start = scene_infos[i]["start"]
        if n > 1:
            gsap_parts.append(f'xfade("#sc{n-1}", "#sc{n}", {fmt(start - 0.5)});')
            gsap_parts.append(f'counter({n}, {fmt(start - 0.3)});')
        for line in gsap_lines:
            gsap_parts.append(line)

    scene_html = "\n\n".join(scene_html_parts)
    gsap_code = "\n".join(gsap_parts)

    # counter spans
    counter_spans = "\n".join(
        f'    <span id="cn{i}" style="opacity:{"1" if i == 1 else "0"}">{i} / {N}</span>' for i in range(1, N + 1)
    )

    captions_html = ""
    for i, c in enumerate(caps):
        txt = c["text"].replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        captions_html += '  <div class="caption" id="cap' + str(i) + '" style="opacity:0">' + txt + '</div>\n'

    template_path = os.path.join(HERE, "index.template.html")
    with open(template_path) as f:
        html = f.read()

    html = html.replace("__COMPOSITION_ATTR__", 'data-composition-id="main"')
    html = html.replace("__LINE__", json.dumps(timing_map).replace('<', '\\u003c'))
    html = html.replace("__TOTAL__", json.dumps(total).replace('<', '\\u003c'))
    html = html.replace("__SCENES__", json.dumps(scene_infos).replace('<', '\\u003c'))
    html = html.replace("__CAPTIONS_JSON__", json.dumps(caps).replace('<', '\\u003c'))
    html = html.replace("<!--__CAPTIONS__-->", captions_html)
    html = html.replace("__SCENE_HTML__", scene_html)
    html = html.replace("__GSAP__", gsap_code)
    html = html.replace("__COUNTER_SPANS__", counter_spans)
    html = html.replace("__N__", str(N))

    out_path = os.path.join(film_dir, "index.html")
    with open(out_path, "w") as f:
        f.write(html)
    print(f"built {film_dir}/index.html: {N} scenes, total {total}s, captions {len(caps)}")


if __name__ == "__main__":
    main()
