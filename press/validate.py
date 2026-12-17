#!/usr/bin/env python3
"""Check a Press scene spec against press/limits.json. Exit 0 = valid. Prints every problem.

  python3 press/validate.py <spec.json> [--timing timing.json]

spec.json = {"title": str, "voice": {...}, "lead_in": 1.0, "gap": 0.6, "tail": 2.0,
             "lines": [{"id": "s1a", "say": "..."}],
             "scenes": [{"block": "bigtext|cards|flow|chart|code|beforeafter|screen", "kicker": str,
                         "lines": ["s1a", ...], "data": {...}}]}
Free models write this file. They only fill words and numbers; the blocks (layout, motion) are frozen in press/blocks/.
"""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from redact import find as private_find

L = json.loads((pathlib.Path(__file__).parent / "limits.json").read_text())
import os
if os.environ.get("PRESS_SHORT"):  # short film (about 90 s): fewer words and scenes
    L["words_total"], L["scenes"] = [200, 290], [5, 7]
if os.environ.get("PRESS_LONG"):  # long training film (4 to 5 minutes)
    L["words_total"], L["scenes"] = [650, 1000], [14, 20]
bad = []
def err(m): bad.append(m)
def s_ok(v, n, where):
    if not isinstance(v, str) or not v.strip(): err(f"{where}: must be a non-empty string"); return
    if len(v) > n: err(f"{where}: {len(v)} chars, max {n}: {v!r}")

spec = json.loads(pathlib.Path(sys.argv[1]).read_text())
lines = spec.get("lines", []); ids = [l.get("id") for l in lines]
if len(set(ids)) != len(ids) or any(not i for i in ids): err("lines: ids must be unique and non-empty")
words = sum(len(l.get("say", "").split()) for l in lines)
lo, hi = L["words_total"]
if not lo <= words <= hi: err(f"narration has {words} words; need {lo} to {hi} (the voice speaks about 3.2 words per second)")
text = " ".join(l.get("say", "") for l in lines) + " " + json.dumps(spec.get("scenes", []))
for w in L["forbidden_words"]:
    if re.search(r"\b" + re.escape(w) + r"\b", text, re.I): err(f"forbidden word on screen or in voice: {w}")
# padding check: a model that is short of words repeats a closing phrase or a whole sentence
norm_say = [re.sub(r"[^a-z0-9 ]", "", l.get("say", "").lower()).split() for l in lines]
if len({" ".join(w) for w in norm_say}) != len(norm_say): err("two lines say exactly the same thing: use another fact, not a repeat")
for i, w in enumerate(norm_say):  # stutter: a phrase of 1 to 4 words said twice in a row
    m = re.search(r"\b((?:\w+ ){0,3}\w+) \1\b", " ".join(w))
    if m: err(f"line {lines[i].get('id')} repeats a phrase ({m.group(1)!r}): that is padding")
tails = {}
for w in norm_say:
    if len(w) > 3: tails[" ".join(w[-3:])] = tails.get(" ".join(w[-3:]), 0) + 1
for ph, n in tails.items():
    if n > 3: err(f"{n} lines end with the same words ({ph!r}): that is padding. Use another fact instead")
for k in private_find(text): err(f"private detail on screen or in voice ({k}): account IDs, IPs, emails and internal hostnames are not allowed")
sc = spec.get("scenes", [])
if not L["scenes"][0] <= len(sc) <= L["scenes"][1]: err(f"scenes: {len(sc)}; need {L['scenes'][0]} to {L['scenes'][1]}")
used = []
for n, s in enumerate(sc, 1):
    w = f"scene {n}"; b = s.get("block"); d = s.get("data", {}); spc = L["blocks"].get(b)
    if spc is None: err(f"{w}: unknown block {b!r}; use {sorted(L['blocks'])}"); continue
    s_ok(s.get("kicker"), L["kicker_max"], f"{w} kicker")
    sl = s.get("lines", [])
    if not sl or any(i not in ids for i in sl): err(f"{w}: lines must be ids from the narration")
    used += sl; mc = spc["max_chars"]
    if b == "bigtext":
        for k in spc["items"]:
            if k in d: s_ok(d[k], mc[k], f"{w} {k}")
        if "head" not in d: err(f"{w}: head is required")
    elif b == "cards":
        if d.get("layout") not in spc["layouts"]: err(f"{w}: layout must be grid or stack")
        cs = d.get("cards", []); a, z = spc["list_len"]
        if not a <= len(cs) <= z: err(f"{w}: {len(cs)} cards; need {a} to {z}")
        for i, c in enumerate(cs, 1):
            s_ok(c.get("h"), spc["stack_max_h"] if d.get("layout") == "stack" else mc["h"], f"{w} card {i} h")
            if c.get("b"): s_ok(c["b"], mc["b"] if d.get("layout") == "stack" else spc["grid_max_b"], f"{w} card {i} b")
    elif b == "flow":
        ns = d.get("nodes", []); a, z = spc["list_len"]
        if not a <= len(ns) <= z: err(f"{w}: {len(ns)} nodes; need {a} to {z}")
        for i, c in enumerate(ns, 1):
            s_ok(c.get("t"), mc["t"], f"{w} node {i} t")
            if any(len(x) > 10 for x in str(c.get("t", "")).split()): err(f"{w} node {i} t: a word is longer than 10 characters (it will not fit the box)")
            if c.get("s"): s_ok(c["s"], mc["s"], f"{w} node {i} s")
        if len(d.get("notes", [])) > spc["notes_max"]: err(f"{w}: at most {spc['notes_max']} notes")
        for i, t in enumerate(d.get("notes", []), 1): s_ok(t, mc["note"], f"{w} note {i}")
        if d.get("back"): s_ok(d["back"], mc["back"], f"{w} back")
    elif b == "chart":
        s_ok(d.get("title"), mc["title"], f"{w} title")
        if d.get("unit"): s_ok(d["unit"], mc["unit"], f"{w} unit")
        bs = d.get("bars", []); a, z = spc["list_len"]
        if not a <= len(bs) <= z: err(f"{w}: {len(bs)} bars; need {a} to {z}")
        for i, c in enumerate(bs, 1):
            s_ok(c.get("label"), mc["label"], f"{w} bar {i} label")
            if not isinstance(c.get("value"), (int, float)) or c["value"] < 0: err(f"{w} bar {i}: value must be a number >= 0")
        if d.get("note"): s_ok(d["note"], mc["note"], f"{w} note")
    elif b == "code":
        s_ok(d.get("file"), mc["file"], f"{w} file")
        ls = d.get("lines", []); a, z = spc["list_len"]
        if not a <= len(ls) <= z: err(f"{w}: {len(ls)} code lines; need {a} to {z}")
        for i, t in enumerate(ls, 1):
            if not isinstance(t, str) or len(t) > mc["line"]: err(f"{w} code line {i}: max {mc['line']} chars")
        for h in d.get("hl", []):
            if not isinstance(h, int) or not 1 <= h <= len(ls): err(f"{w}: hl must be line numbers 1 to {len(ls)}")
        if d.get("note"): s_ok(d["note"], mc["note"], f"{w} note")
    elif b == "beforeafter":
        for side in ("before", "after"):
            p = d.get(side, {}); s_ok(p.get("t"), mc["t"], f"{w} {side} t")
            ps = p.get("lines", [])
            if not 1 <= len(ps) <= spc["lines_max"]: err(f"{w} {side}: 1 to {spc['lines_max']} lines")
            for i, t in enumerate(ps, 1): s_ok(t, mc["line"], f"{w} {side} line {i}")
    elif b == "screen":
        image = d.get("image")
        if not isinstance(image, str) or not re.fullmatch(spc["image_pattern"], image):
            err(f"{w}: image must be a file name ending in .png, .jpg or .jpeg")
        elif not (pathlib.Path(sys.argv[1]).parent / "assets" / image).is_file():
            err(f"{w}: image file not found at assets/{image}")
        marks = d.get("marks", []); a, z = spc["list_len"]
        if not a <= len(marks) <= z: err(f"{w}: {len(marks)} marks; need {a} to {z}")
        for i, m in enumerate(marks, 1):
            s_ok(m.get("label"), mc["label"], f"{w} mark {i} label")
            for k in ("x", "y"):
                v = m.get(k)
                if not isinstance(v, (int, float)) or isinstance(v, bool) or not 0 <= v <= 100:
                    err(f"{w} mark {i}: {k} must be a number from 0 to 100")
        if d.get("note"): s_ok(d["note"], mc["note"], f"{w} note")
if used != ids: err("scenes must use every narration line once, in order (scene lines joined must equal the lines list)")
print("\n".join(["PROBLEM: " + m for m in bad]) if bad else f"OK: spec valid ({len(sc)} scenes, {len(ids)} lines, {words} words)")
sys.exit(1 if bad else 0)
