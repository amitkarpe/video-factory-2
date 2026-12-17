"""Frozen Press scene blocks. Each function returns (scene_html, gsap_lines).

Usage:
    html, gsap = blocks.bigtext(1, data, [1.0, 2.0], kicker="Hook")
"""
import html as _html


def _esc(x):
    return _html.escape(str(x), quote=True)


def item_count(block, data):
    if block == "bigtext":
        n = 1
        if data.get("sub"):
            n += 1
        if data.get("tag"):
            n += 1
        return n
    if block == "cards":
        return len(data.get("cards", []))
    if block == "flow":
        n = len(data.get("nodes", []))
        if data.get("back"):
            n += 1
        n += len(data.get("notes", []))
        return n
    if block == "chart":
        n = len(data.get("bars", []))
        if data.get("note"):
            n += 1
        return n
    if block == "code":
        return len(data.get("lines", []))
    if block == "beforeafter":
        return 2
    if block == "screen":
        n = 1 + len(data.get("marks", []))
        if data.get("note"):
            n += 1
        return n
    raise ValueError(block)


def _fmt(t):
    return f"{float(t):.3f}"


def bigtext(scene, data, cues, kicker=""):
    N = scene
    items_html = []
    gsap = []
    head = data.get("head", "")
    items_html.append(
        f'<div id="bt{N}h" class="ttl" style="top:260px;font-size:130px;opacity:0">{_esc(head)}</div>'
    )
    gsap.append(f'fin("#bt{N}h", {_fmt(cues[0])}, .6);')
    ci = 1
    if data.get("sub"):
        items_html.append(
            f'<div id="bt{N}s" class="sub" style="top:640px;font-size:64px;color:var(--goldtext);opacity:0">{_esc(data["sub"])}</div>'
        )
        gsap.append(f'fin("#bt{N}s", {_fmt(cues[ci])}, .6);')
        ci += 1
    if data.get("tag"):
        items_html.append(
            f'<div id="bt{N}t" class="sub" style="top:780px;font-size:52px;opacity:0">{_esc(data["tag"])}</div>'
        )
        gsap.append(f'fin("#bt{N}t", {_fmt(cues[ci])}, .5);')
        ci += 1
    html = (
        f'<div id="sc{N}" class="scene">\n'
        f'  <div class="kick">{_esc(kicker)}</div>\n'
        + "\n".join("  " + h for h in items_html)
        + "\n</div>"
    )
    return html, gsap


def cards(scene, data, cues, kicker=""):
    N = scene
    layout = data.get("layout", "grid")
    cs = data.get("cards", [])
    n = len(cs)
    items_html = []
    gsap = []
    if layout == "grid":
        if n == 2:
            cols, rows = 2, 1
            w = 820
            col_gap = 40
            h = 730
            row_gap = 0
        elif n == 3:
            cols, rows = 3, 1
            w = 520
            col_gap = 60
            h = 730
            row_gap = 0
        else:  # 4
            cols, rows = 2, 2
            w = 820
            col_gap = 40
            h = 340
            row_gap = 50
        xs = []
        # compute x positions per column
        for c in range(cols):
            x = 160 + c * (w + col_gap)
            xs.append(x)
        ys = []
        for r in range(rows):
            y = 150 + r * (h + row_gap)
            ys.append(y)
        for i, c in enumerate(cs):
            col = i % cols
            row = i // cols
            x = xs[col]
            y = ys[row]
            htext = c.get("h", "")
            btext = c.get("b", "")
            b_html = f'<div class="b" style="font-size:44px">{_esc(btext)}</div>' if btext else ""
            items_html.append(
                f'<div id="card{N}_{i}" class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;opacity:0">'
                f'<div class="h" style="font-size:60px">{_esc(htext)}</div>{b_html}</div>'
            )
            gsap.append(f'fin("#card{N}_{i}", {_fmt(cues[i])}, .5, 30);')
    else:  # stack
        total_h = 730
        gaps = (n - 1) * 24
        h = int((total_h - gaps) / n)
        for i, c in enumerate(cs):
            y = 150 + i * (h + 24)
            htext = c.get("h", "")
            btext = c.get("b", "")
            b_html = f'<div class="b" style="font-size:40px">{_esc(btext)}</div>' if btext else ""
            items_html.append(
                f'<div id="card{N}_{i}" class="card" style="left:160px;top:{y}px;width:1680px;height:{h}px;opacity:0;display:flex;flex-direction:column;justify-content:center">'
                f'<div class="h" style="font-size:52px">{_esc(htext)}</div>{b_html}</div>'
            )
            gsap.append(f'fin("#card{N}_{i}", {_fmt(cues[i])}, .5, 30);')
    html = (
        f'<div id="sc{N}" class="scene">\n'
        f'  <div class="kick">{_esc(kicker)}</div>\n'
        + "\n".join("  " + h for h in items_html)
        + "\n</div>"
    )
    return html, gsap


def flow(scene, data, cues, kicker=""):
    N = scene
    nodes = data.get("nodes", [])
    notes = data.get("notes", [])
    back = data.get("back")
    n = len(nodes)
    # box widths
    total_w = 1680
    gap = 100
    box_w = int((total_w - gap * (n - 1)) / n)
    box_h = 340
    box_y = 200
    xs = []
    for i in range(n):
        xs.append(160 + i * (box_w + gap))

    items_html = []
    gsap = []
    # nodes + arrows
    for i, nd in enumerate(nodes):
        x = xs[i]
        t = nd.get("t", "")
        s = nd.get("s", "")
        gold = nd.get("gold", False)
        cls = "node gold" if gold else "node"
        s_html = f'<div class="nb" style="font-size:44px">{_esc(s)}</div>' if s else ""
        items_html.append(
            f'<div id="nd{N}_{i}" class="{cls}" style="left:{x}px;top:{box_y}px;width:{box_w}px;height:{box_h}px;opacity:0">'
            f'<div style="font-size:60px">{_esc(t)}</div>{s_html}</div>'
        )
        gsap.append(f'pop("#nd{N}_{i}", {_fmt(cues[i])}, .45);')
        if i < n - 1:
            ax = x + box_w
            ay = box_y + box_h // 2 - 4
            items_html.append(
                f'<div id="ar{N}_{i}" class="arr" style="left:{ax}px;top:{ay}px;width:{gap}px"></div>'
            )
            gsap.append(f'grow("#ar{N}_{i}", {_fmt(cues[i] + 0.1)}, .4);')
    # back
    if back:
        back_idx = n
        bar_top = 586
        items_html.append(
            f'<div id="bk{N}" style="position:absolute;left:160px;top:600px;width:1680px;height:60px;opacity:0">'
            f'<div style="position:absolute;left:0;top:26px;width:1680px;height:8px;background:var(--gold)"></div>'
            f'<div style="position:absolute;left:50%;top:0;transform:translateX(-50%);padding:6px 18px;background:var(--bg);font:900 40px var(--font);color:var(--goldtext);white-space:nowrap">{_esc(back)}</div>'
            f'</div>'
        )
        gsap.append(f'fin("#bk{N}", {_fmt(cues[back_idx])}, .5);')
    # notes
    note_start_idx = n + (1 if back else 0)
    for j, note in enumerate(notes):
        idx = note_start_idx + j
        y = 720 + j * 66
        items_html.append(
            f'<div id="nt{N}_{j}" class="sub" style="left:160px;top:{y}px;font-size:52px;opacity:0">{_esc(note)}</div>'
        )
        gsap.append(f'fin("#nt{N}_{j}", {_fmt(cues[idx])}, .4);')
    html = (
        f'<div id="sc{N}" class="scene">\n'
        f'  <div class="kick">{_esc(kicker)}</div>\n'
        + "\n".join("  " + h for h in items_html)
        + "\n</div>"
    )
    return html, gsap


def chart(scene, data, cues, kicker=""):
    N = scene
    title = data.get("title", "")
    unit = data.get("unit", "")
    bars = data.get("bars", [])
    note = data.get("note")
    maxv = max((b.get("value", 0) for b in bars), default=1) or 1
    max_idx = max(range(len(bars)), key=lambda i: bars[i].get("value", 0)) if bars else -1
    items_html = []
    gsap = []
    items_html.append(
        f'<div id="cht{N}" class="ttl" style="top:130px;font-size:64px;opacity:0">{_esc(title)}</div>'
    )
    # title appears with first cue
    # bars
    bar_xs = 660
    bar_area_w = 760
    for i, b in enumerate(bars):
        label = b.get("label", "")
        value = b.get("value", 0)
        bw = int(value / maxv * 760) if maxv else 0
        n = len(bars)
        gap = 36
        h = min(110, int((590 - gap * (n - 1)) / n)) if n else 70
        y = 250 + i * (h + gap)
        # color
        if i == max_idx:
            fill = "var(--gold)"
        else:
            fill = "var(--navy)"
        # label
        items_html.append(
            f'<div id="chl{N}_{i}" style="position:absolute;left:160px;top:{y + (h-48)//2}px;width:460px;font:900 48px/1.1 var(--font);opacity:0">{_esc(label)}</div>'
        )
        # bar
        items_html.append(
            f'<div id="chb{N}_{i}" style="position:absolute;left:{bar_xs}px;top:{y}px;width:{bw if bw > 0 else 1}px;height:{h}px;background:{fill};transform-origin:0 50%;transform:scaleX(0);opacity:0"></div>'
        )
        # value text
        vx = bar_xs + (bw if bw > 0 else 0) + 10
        valtext = f"{value}{(' ' + unit) if unit else ''}"
        items_html.append(
            f'<div id="chv{N}_{i}" style="position:absolute;left:{vx}px;top:{y + (h-48)//2}px;font:900 48px/1.1 var(--font);opacity:0">{_esc(valtext)}</div>'
        )
    if note:
        items_html.append(
            f'<div id="chn{N}" class="sub" style="top:850px;font-size:52px;opacity:0">{_esc(note)}</div>'
        )
    # gsap: title at first cue
    cue0 = cues[0] if cues else 0
    gsap.append(f'fin("#cht{N}", {_fmt(cue0)}, .5);')
    # bars cues: first len(bars) cues
    bar_cues = cues[:len(bars)]
    # if fewer cues than bars, pad
    while len(bar_cues) < len(bars):
        last = bar_cues[-1] if bar_cues else cue0
        bar_cues.append(last + 0.5)
    for i in range(len(bars)):
        cq = bar_cues[i]
        gsap.append(f'fin("#chl{N}_{i}", {_fmt(cq)}, .4);')
        gsap.append(f'tl.to("#chb{N}_{i}", {{opacity:1, duration:.2}}, {_fmt(cq)});')
        gsap.append(f'grow("#chb{N}_{i}", {_fmt(cq)}, .45);')
        gsap.append(f'fin("#chv{N}_{i}", {_fmt(cq + 0.1)}, .4);')
    if note:
        note_cue = cues[len(bars)] if len(cues) > len(bars) else (bar_cues[-1] + 0.3)
        gsap.append(f'fin("#chn{N}", {_fmt(note_cue)}, .5);')
    html = (
        f'<div id="sc{N}" class="scene">\n'
        f'  <div class="kick">{_esc(kicker)}</div>\n'
        + "\n".join("  " + h for h in items_html)
        + "\n</div>"
    )
    return html, gsap


def code(scene, data, cues, kicker=""):
    N = scene
    file = data.get("file", "")
    lines = data.get("lines", [])
    hl = set(data.get("hl", []))
    note = data.get("note")
    items_html = []
    gsap = []
    # panel
    n = len(lines)
    line_h = min(96, int(600 / n)) if n else 62
    header_h = 60
    panel_top = 150
    panel_h = header_h + n * line_h + 24
    items_html.append(
        f'<div id="cp{N}" style="position:absolute;left:160px;top:{panel_top}px;width:1680px;height:{panel_h}px;background:var(--navy);opacity:0;overflow:hidden">'
        f'<div style="position:absolute;left:0;top:0;width:1680px;height:{header_h}px;background:#051226;display:flex;align-items:center;padding:0 24px;font:900 40px var(--font);color:#fff">{_esc(file)}</div>'
        f'</div>'
    )
    for i, ln in enumerate(lines):
        y = panel_top + header_h + i * line_h
        # hl background + bar (opacity 0 initially)
        is_hl = (i + 1) in hl
        hl_bg = ""
        hl_bar = ""
        if is_hl:
            hl_bg = f'<div id="hbg{N}_{i}" style="position:absolute;left:160px;top:{y - 4}px;width:1680px;height:{line_h}px;background:rgba(212,160,23,.10);opacity:0"></div>'
            hl_bar = f'<div id="hb{N}_{i}" style="position:absolute;left:160px;top:{y - 4}px;width:6px;height:{line_h}px;background:var(--gold);opacity:0"></div>'
        items_html.append(
            f'{hl_bg}{hl_bar}'
            f'<div id="cl{N}_{i}" style="position:absolute;left:184px;top:{y}px;width:1632px;font-family:Menlo,monospace;font-size:44px;line-height:{line_h}px;white-space:pre;color:#fff;opacity:0">'
            f'<span style="color:var(--soft);margin-right:24px">{i + 1}</span><span>{_esc(ln)}</span></div>'
        )
    if note:
        ny = 830
        items_html.append(
            f'<div id="cnote{N}" class="sub" style="top:{ny}px;font-size:56px;opacity:0">{_esc(note)}</div>'
        )
    # gsap
    cue0 = cues[0] if cues else 0
    gsap.append(f'tl.to("#cp{N}", {{opacity:1, duration:.3}}, {_fmt(cue0)});')
    for i in range(len(lines)):
        ci = i if i < len(cues) else len(cues) - 1
        cq = cues[ci] if cues else cue0
        # if extra items beyond lines not applicable (items=lines)
        gsap.append(f'fin("#cl{N}_{i}", {_fmt(cq)}, .3);')
    last_cue = cues[-1] if cues else cue0
    for i, ln in enumerate(lines):
        if (i + 1) in hl:
            gsap.append(f'tl.to("#hbg{N}_{i}", {{opacity:1, duration:.3}}, {_fmt(last_cue)});')
            gsap.append(f'tl.to("#hb{N}_{i}", {{opacity:1, duration:.3}}, {_fmt(last_cue)});')
    if note:
        gsap.append(f'fin("#cnote{N}", {_fmt(last_cue + 0.2)}, .4);')
    html = (
        f'<div id="sc{N}" class="scene">\n'
        f'  <div class="kick">{_esc(kicker)}</div>\n'
        + "\n".join("  " + h for h in items_html)
        + "\n</div>"
    )
    return html, gsap


def beforeafter(scene, data, cues, kicker=""):
    N = scene
    before = data.get("before", {})
    after = data.get("after", {})
    items_html = []
    gsap = []
    # before panel
    b_lines = before.get("lines", [])
    a_lines = after.get("lines", [])
    # before
    by = 190
    b_html_lines = "".join(
        f'<div style="font-size:48px;margin-bottom:20px">{_esc(ln)}</div>' for ln in b_lines
    )
    items_html.append(
        f'<div id="bab{N}" style="position:absolute;left:160px;top:170px;width:740px;height:630px;background:#fff;opacity:0;padding:20px;box-shadow:var(--shadow);border:4px solid #0a1e3d14">'
        f'<div style="display:inline-block;padding:12px 18px;background:#dfe3ea;font:900 56px var(--font);color:var(--navy);margin-bottom:24px">{_esc(before.get("t",""))}</div>'
        f'<div style="font:300 48px/1.4 var(--font)">{b_html_lines}</div>'
        f'</div>'
    )
    # arrow
    items_html.append(
        f'<div id="baarr{N}" class="arr" style="left:900px;top:475px;width:120px"></div>'
    )
    # after
    a_html_lines = "".join(
        f'<div style="font-size:48px;margin-bottom:20px">{_esc(ln)}</div>' for ln in a_lines
    )
    items_html.append(
        f'<div id="baa{N}" style="position:absolute;left:1020px;top:170px;width:740px;height:630px;background:#fff;opacity:0;padding:20px;box-shadow:var(--shadow);border:4px solid var(--gold)">'
        f'<div style="display:inline-block;padding:12px 18px;background:var(--gold);font:900 56px var(--font);color:var(--navy);margin-bottom:24px">{_esc(after.get("t",""))}</div>'
        f'<div style="font:300 48px/1.4 var(--font)">{a_html_lines}</div>'
        f'</div>'
    )
    cue0 = cues[0] if cues else 0
    cue1 = cues[1] if len(cues) > 1 else cue0 + 0.5
    gsap.append(f'fin("#bab{N}", {_fmt(cue0)}, .5, 30);')
    gsap.append(f'grow("#baarr{N}", {_fmt(cue0 + 0.2)}, .4);')
    gsap.append(f'fin("#baa{N}", {_fmt(cue1)}, .5, 30);')
    html = (
        f'<div id="sc{N}" class="scene">\n'
        f'  <div class="kick">{_esc(kicker)}</div>\n'
        + "\n".join("  " + h for h in items_html)
        + "\n</div>"
    )
    return html, gsap

def screen(scene, data, cues, kicker=""):
    """A real screenshot with numbered callouts (ring + attached label chip)."""
    N = scene
    image = data.get("image", "")
    marks = data.get("marks", [])
    note = data.get("note")
    # picture box: left 160, top 130, 1280 x 720 (ends x 1440, y 850)
    L, T, W, H = 160, 130, 1280, 720
    ring, chip_h = 64, 60
    items_html = [
        f'<div id="mf{N}" style="position:absolute;left:{L}px;top:{T}px;width:{W}px;height:{H}px;'
        f'border:6px solid var(--navy);opacity:0">'
        f'<img src="assets/{_esc(image)}" style="width:100%;height:100%;object-fit:cover;display:block" alt=""></div>'
    ]
    gsap = [f'fin("#mf{N}", {_fmt(cues[0])}, .5);']
    placed = []   # bounding rects of pills already laid out
    dropped = []  # marks whose chip had to be dropped

    def overlap(rect):
        x0, y0, x1, y1 = rect
        for a0, b0, a1, b1 in placed:
            ix = min(x1, a1) - max(x0, a0)
            iy = min(y1, b1) - max(y0, b0)
            if ix > 4 and iy > 4:
                return True
        return False

    for i, m in enumerate(marks):
        px = float(m.get("x", 50))
        py = float(m.get("y", 50))
        label = m.get("label", "")
        # ring centre exactly on (x%, y%), kept inside the picture
        cx = max(L + ring / 2, min(L + W - ring / 2, L + px / 100 * W))
        cy = max(T + ring / 2, min(T + H - ring / 2, T + py / 100 * H))
        rx, ry = cx - ring / 2, cy - ring / 2
        ew = min(560, max(120, len(label) * 24 + 40))

        def build(side):
            # chip touches the ring on the chosen side; no vertical shift
            if side == "right":
                chip_x = cx + ring / 2
                dx = -20
            else:
                chip_x = cx - ring / 2 - ew
                dx = 20
            chip_x = max(L, min(L + W - ew, chip_x))
            own = chip_x < rx + ring - 4 and chip_x + ew > rx + 4
            chip_y = cy - chip_h / 2
            rect = (min(rx, chip_x), min(ry, chip_y),
                    max(rx + ring, chip_x + ew), max(ry + ring, chip_y + chip_h))
            return chip_x, chip_y, dx, rect, own

        side = "right" if px <= 60 else "left"
        chip_x, chip_y, dx, rect, own = build(side)
        if overlap(rect) or own:
            side = "left" if side == "right" else "right"
            chip_x, chip_y, dx, rect, own = build(side)
            if overlap(rect) or own:
                # still overlapping: ring only, no chip
                dropped.append(label)
                chip_on = False
                rect = (rx, ry, rx + ring, ry + ring)
                if overlap(rect):
                    raise ValueError(f"screen: mark {label!r} collides with an earlier mark; move it or remove it")
            else:
                chip_on = True
        else:
            chip_on = True
        placed.append(rect)

        items_html.append(
            f'<div id="mr{N}_{i}" style="position:absolute;left:{int(rx)}px;top:{int(ry)}px;'
            f'width:{ring}px;height:{ring}px;border:6px solid var(--gold);border-radius:50%;'
            f'background:rgba(255,255,255,.25);display:flex;align-items:center;justify-content:center;'
            f'font:900 40px var(--font);color:var(--navy);opacity:0">{i + 1}</div>'
        )
        if chip_on:
            items_html.append(
                f'<div id="ml{N}_{i}" style="position:absolute;left:{int(chip_x)}px;top:{int(chip_y)}px;'
                f'width:{ew}px;height:{chip_h}px;padding:8px 20px;background:var(--navy);color:#fff;'
                f'font:900 44px/44px var(--font);white-space:nowrap;display:flex;align-items:center;'
                f'opacity:0">{_esc(label)}</div>'
            )
        cq = cues[i + 1] if i + 1 < len(cues) else cues[-1]
        gsap.append(f'pop("#mr{N}_{i}", {_fmt(cq)}, .5);')
        if chip_on:
            gsap.append(
                f'tl.fromTo("#ml{N}_{i}", {{opacity:0, x:{dx}}}, '
                f'{{opacity:1, x:0, duration:.3, ease:"power2.out"}}, {_fmt(cq)});'
            )
    if note:
        items_html.append(
            f'<div id="mn{N}" class="sub" style="top:855px;font-size:44px;white-space:nowrap;opacity:0">{_esc(note)}</div>'
        )
        gsap.append(f'fin("#mn{N}", {_fmt(cues[-1])}, .5);')
    html = (
        f'<div id="sc{N}" class="scene">\n'
        f'  <div class="kick">{_esc(kicker)}</div>\n'
        + "\n".join("  " + h for h in items_html)
        + "\n</div>"
    )
    if dropped:
        print("screen: chip dropped (ring only) for: " + ", ".join(dropped))
    return html, gsap
