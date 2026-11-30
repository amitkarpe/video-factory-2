#!/usr/bin/env node
// Numeric layout check of a HyperFrames film (no script before this one checked overlap or cut-off text).
//   node tools/layout_check.mjs <film-dir>      (needs <film-dir>/index.html, scenes.json or timing.json; Chrome installed)
// For every second and for each scene start +1 s and +3 s it sets the paused GSAP timeline, then reports:
//   OUT-OF-BOUNDS  a visible element outside x 130..1900, y 40..920 (captions, rail, grid, progress are exempt)
//   OVERFLOW       text running out of its box (scroll size bigger than box by more than 2 px wide or 16 px high)
//   TEXT-OVERLAP   two visible text elements whose rectangles overlap by more than 4 px, neither inside the other
// Exit 1 on any finding. Scenes are the elements whose id matches sc<N>.
import { chromium } from 'playwright-core';
import fs from 'node:fs';
import path from 'node:path';

const dir = path.resolve(process.argv[2] || 'film');
const timing = fs.existsSync(path.join(dir, 'timing.json')) ? JSON.parse(fs.readFileSync(path.join(dir, 'timing.json'), 'utf8')) : null;
const scenes = fs.existsSync(path.join(dir, 'scenes.json')) ? JSON.parse(fs.readFileSync(path.join(dir, 'scenes.json'), 'utf8')) : [];
const total = timing ? timing.total : 126;
const times = new Set();
for (let t = 0; t <= Math.floor(total); t++) times.add(t);
for (const s of scenes) { times.add(+(s.start + 1).toFixed(2)); times.add(+(s.start + 3).toFixed(2)); }

const b = await chromium.launch({ channel: 'chrome' });
const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
await p.goto('file://' + path.join(dir, 'index.html'));
await p.waitForTimeout(600);

const found = [];
let samples = 0;
for (const t of [...times].sort((x, y) => x - y)) {
  await p.evaluate((tt) => { window.__timelines.main.pause(); window.__timelines.main.time(tt); }, t);
  await p.waitForTimeout(40);
  const data = await p.evaluate(() => {
    const out = [];
    const vis = (el) => { for (let a = el; a && a !== document.body; a = a.parentElement) { const c = getComputedStyle(a); if (c.display === 'none' || c.visibility === 'hidden' || parseFloat(c.opacity) <= 0.5) return false; } return true; };
    for (const root of document.querySelectorAll('[id^="sc"]')) {
      if (!/^sc\d+$/.test(root.id)) continue;
      for (const el of root.querySelectorAll('*')) {
        if (!vis(el)) continue;
        const r = el.getBoundingClientRect();
        if (r.width === 0 && r.height === 0) continue;
        const own = [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim().length > 0);
        out.push({ sc: root.id, id: el.id || el.className || el.tagName, x: r.x, y: r.y, w: r.width, h: r.height, own,
          sw: el.scrollWidth, cw: el.clientWidth, sh: el.scrollHeight, ch: el.clientHeight, arrow: String(el.className).includes('arr'),
          text: (el.textContent || '').trim().slice(0, 40) });
      }
    }
    return out;
  });
  samples += data.length;
  for (const e of data) {
    if (e.x < 130 || e.x + e.w > 1900 || e.y < 40 || e.y + e.h > 920) found.push(`t=${t} OUT-OF-BOUNDS ${e.sc} ${e.id} rect=(${Math.round(e.x)},${Math.round(e.y)},${Math.round(e.w)},${Math.round(e.h)}) "${e.text}"`);
    if (!e.arrow && (e.sw > e.cw + 2 || e.sh > e.ch + 16) && e.cw > 0) found.push(`t=${t} OVERFLOW ${e.sc} ${e.id} scroll=${e.sw}x${e.sh} box=${e.cw}x${e.ch} "${e.text}"`);
  }
  const texts = data.filter((e) => e.own);
  for (let i = 0; i < texts.length; i++) for (let j = i + 1; j < texts.length; j++) {
    const a = texts[i], c = texts[j];
    const ix = Math.min(a.x + a.w, c.x + c.w) - Math.max(a.x, c.x), iy = Math.min(a.y + a.h, c.y + c.h) - Math.max(a.y, c.y);
    if (ix > 4 && iy > 4) found.push(`t=${t} TEXT-OVERLAP ${a.sc} "${a.text}" & "${c.text}" (${Math.round(ix)}x${Math.round(iy)} px)`);
  }
}
await b.close();
const uniq = [...new Set(found.map((f) => f.replace(/^t=[\d.]+ /, '')))];
console.log(`layout check: ${times.size} times, ${samples} element samples, ${found.length} findings, ${uniq.length} unique`);
for (const u of uniq.slice(0, 40)) console.log('  ' + u);
process.exit(found.length ? 1 : 0);
