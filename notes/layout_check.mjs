import { chromium } from 'playwright-core';
import fs from 'node:fs';

const scenes = JSON.parse(fs.readFileSync('film/scenes.json','utf8'));
const times = new Set();
for (let t = 0; t <= 126; t++) times.add(t);
for (const s of scenes) { times.add(s.start + 1.0); times.add(s.start + 3.0); }
const tlist = [...times].sort((a,b)=>a-b);

const b = await chromium.launch({channel:'chrome'});
const p = await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file://' + process.cwd() + '/film/index.html');
await p.waitForTimeout(500);

const findings = [];
let testedElements = 0;
let testedTimes = 0;

for (const t of tlist) {
  await p.evaluate((tt) => { window.__timelines.main.pause(); window.__timelines.main.time(tt); }, t);
  await p.waitForTimeout(50);
  const data = await p.evaluate(() => {
    const out = [];
    for (let n = 1; n <= 7; n++) {
      const root = document.querySelector('#sc' + n);
      if (!root) continue;
      const nodes = root.querySelectorAll('*');
      for (const el of nodes) {
        const cs = getComputedStyle(el);
        if (cs.display === 'none') continue;
        const op = parseFloat(cs.opacity);
        if (!(op > 0.5)) continue;
        // effective visibility: every ancestor scene must be visible
        let sceneVisible = true;
        let anc = el.parentElement;
        while (anc && anc !== document.body) {
          const acs = getComputedStyle(anc);
          if (acs.display === 'none' || parseFloat(acs.opacity) <= 0.5) { sceneVisible = false; break; }
          anc = anc.parentElement;
        }
        if (!sceneVisible) continue;
        const r = el.getBoundingClientRect();
        if (r.width === 0 && r.height === 0) continue;
        const hasText = (el.textContent || '').trim().length > 0;
        const isBox = el.tagName.toLowerCase() === 'div' || el.tagName.toLowerCase() === 'img' || el.tagName.toLowerCase() === 'section';
        if (!hasText && !isBox) continue;
        // skip nested children that are just text wrappers? keep all
        out.push({
          scene: n,
          tag: el.tagName.toLowerCase(),
          id: el.id || '',
          cls: el.className || '',
          text: (el.textContent || '').trim().slice(0,60),
          x: r.x, y: r.y, w: r.width, h: r.height,
          scrollW: el.scrollWidth, clientW: el.clientWidth,
          scrollH: el.scrollHeight, clientH: el.clientHeight,
        });
      }
    }
    return out;
  });
  testedTimes++;
  testedElements += data.length;

  // (a) out of bounds
  for (const e of data) {
    if (e.cls.includes('caption') ) continue;
    if (e.id === 'rail' || e.id === 'progress' || e.id === 'grid') continue;
    if (e.x < 130 || e.x + e.w > 1900 || e.y < 40 || e.y + e.h > 920) {
      findings.push(`t=${t.toFixed(2)} OUT-OF-BOUNDS ${e.id||e.tag} scene${e.scene} rect=(${Math.round(e.x)},${Math.round(e.y)},${Math.round(e.w)},${Math.round(e.h)}) text="${e.text}"`);
    }
  }
  // (c) overflow (skip decorative arrows whose ::after extends box)
  for (const e of data) {
    if ((e.cls||'').includes('arr')) continue;
    if (e.scrollW > e.clientW + 2 || e.scrollH > e.clientH + 2) {
      findings.push(`t=${t.toFixed(2)} OVERFLOW ${e.id||e.tag} scene${e.scene} scroll=${e.scrollW}x${e.scrollH} client=${e.clientW}x${e.clientH} text="${e.text}"`);
    }
  }
  // (b) overlaps: pairs where neither contains the other
  for (let i = 0; i < data.length; i++) {
    for (let j = i+1; j < data.length; j++) {
      const a = data[i], b2 = data[j];
      // skip if same element? no
      const ix = Math.max(0, Math.min(a.x+a.w, b2.x+b2.w) - Math.max(a.x, b2.x));
      const iy = Math.max(0, Math.min(a.y+a.h, b2.y+b2.h) - Math.max(a.y, b2.y));
      if (ix > 4 && iy > 4) {
        // containment check: a contains b or b contains a
        const aContainsB = a.x <= b2.x && a.y <= b2.y && a.x+a.w >= b2.x+b2.w && a.y+a.h >= b2.y+b2.h;
        const bContainsA = b2.x <= a.x && b2.y <= a.y && b2.x+b2.w >= a.x+a.w && b2.y+b2.h >= a.y+a.h;
        if (!aContainsB && !bContainsA) {
          findings.push(`t=${t.toFixed(2)} OVERLAP ${a.id||a.tag}(sc${a.scene}) & ${b2.id||b2.tag}(sc${b2.scene}) ix=${Math.round(ix)} iy=${Math.round(iy)} textA="${a.text}" textB="${b2.text}"`);
        }
      }
    }
  }
}

await b.close();
console.log('tested times:', testedTimes);
console.log('total element-samples:', testedElements);
const counts = {};
for (const f of findings) { const k = f.split(' ')[1]; counts[k]=(counts[k]||0)+1; }
console.log('finding types:', JSON.stringify(counts));
console.log('total findings:', findings.length);
console.log('--- first 20 findings ---');
for (const f of findings.slice(0,20)) console.log(f);