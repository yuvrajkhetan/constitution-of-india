// Spacing guard: measures the VISIBLE gap (ink to ink: text, cards, borders, images) between neighbouring blocks on each
// page, on desktop and phone, and compares it with audit/spacing_baseline.json. Box gaps (gaps.js) miss padding changes,
// such as a section losing its "follows the page heading" rule when something is put between them; this catches those.
// Fails on any gap that moved by more than 6px, and on any new neighbour pair, until the change is looked at and accepted.
//   node spacing.js            check against the baseline (exit 1 on a difference)
//   node spacing.js --accept   write the current gaps as the new baseline (only after looking at the pages)
const { chromium, devices } = require('playwright');
const fs = require('fs');
const BASE = 'audit/spacing_baseline.json', ACCEPT = process.argv.includes('--accept'), TOL = 6;
const ROUTES = ['#', '#contents', '#part-III', '#art-21', '#art-368', '#sch-TENTH', '#schedules', '#themes', '#theme-rights', '#amendments', '#amend-42', '#next-amendment', '#basic-structure', '#glossary', '#about', '#preamble', '#saved'];
(async () => {
  const b = await chromium.launch(), now = {};
  for (const [dev, o] of [['desktop', { viewport: { width: 1280, height: 900 } }], ['phone', { ...devices['iPhone 13'] }]]) {
    const p = await (await b.newContext(o)).newPage();
    for (const r of ROUTES) {
      await p.goto('http://localhost:8766/preview.html' + r); await p.waitForTimeout(r === '#' ? 3500 : 1800);
      const rows = await p.evaluate(() => {
        const vis = e => { const s = getComputedStyle(e), r = e.getBoundingClientRect(); return r.height > 1 && s.display !== 'none' && s.visibility !== 'hidden' && s.position !== 'absolute' && s.position !== 'fixed'; };
        const inked = e => { const s = getComputedStyle(e); return /^(IMG|SVG|CANVAS|INPUT|BUTTON|svg)$/.test(e.tagName) || (s.backgroundColor !== 'rgba(0, 0, 0, 0)' && s.backgroundColor !== 'transparent') || s.boxShadow !== 'none' || parseFloat(s.borderTopWidth) > 0 || parseFloat(s.borderBottomWidth) > 0; };
        // text cut off by an ancestor that hides overflow (line clamps, closed panels) is not seen: clip to it
        const clipOf = (el, stop) => { let t = -Infinity, bt = Infinity; for (let a = el; a && a !== stop.parentElement; a = a.parentElement) { const s = getComputedStyle(a); if (s.overflow !== 'visible' || s.overflowY !== 'visible') { const r = a.getBoundingClientRect(); t = Math.max(t, r.top); bt = Math.min(bt, r.bottom); } } return [t, bt]; };
        // the top and bottom of what a reader actually sees inside an element
        const ink = e => {
          let top = Infinity, bot = -Infinity;
          const add = rc => { if (rc.height > 0 && rc.width > 0) { top = Math.min(top, rc.top); bot = Math.max(bot, rc.bottom); } };
          if (inked(e)) add(e.getBoundingClientRect());
          const w = document.createTreeWalker(e, NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT); let n, k = 0;
          const shut = x => { for (let a = x.closest('details:not([open])'); a; a = a.parentElement && a.parentElement.closest('details:not([open])')) { const sm = a.querySelector(':scope > summary'); if (a !== x && !(sm && sm.contains(x))) return true; } return false; };
          while ((n = w.nextNode()) && k++ < 4000) {
            if (shut(n.nodeType === 3 ? n.parentElement : n)) continue;
            if (n.nodeType === 3) { if (n.textContent.trim()) { const rg = document.createRange(); rg.selectNodeContents(n); const clip = clipOf(n.parentElement, e); [...rg.getClientRects()].forEach(rc => { const t = Math.max(rc.top, clip[0]), bt = Math.min(rc.bottom, clip[1]); if (bt > t) add({ top: t, bottom: bt, height: bt - t, width: rc.width }); }); } }
            else { const s = getComputedStyle(n); if (s.display === 'none' || s.visibility === 'hidden') continue; if (inked(n)) { const rc = n.getBoundingClientRect(), clip = clipOf(n.parentElement, e), t = Math.max(rc.top, clip[0]), bt = Math.min(rc.bottom, clip[1]); if (bt > t) add({ top: t, bottom: bt, height: bt - t, width: rc.width }); } }
          }
          return [top, bot];
        };
        const name = e => typeof e.className === 'string' && e.className.trim() ? '.' + e.className.trim().split(/\s+/).filter(c => !/^(on|dim|open|b\d)$/.test(c)).slice(0, 2).join('.') : e.tagName.toLowerCase();
        const roots = [...document.querySelectorAll('#view article.art, #view > section, #view > div > section, #view .reader > article')].filter(vis);
        const root = roots[0] || document.querySelector('#view'), out = [];
        const walk = (C, depth, path) => {
          const kids = [...C.children].filter(vis);
          for (let i = 0; i < kids.length; i++) {
            const k = kids[i];
            if (i) { const a = ink(kids[i - 1]), c = ink(k); if (isFinite(a[1]) && isFinite(c[0])) out.push([path + name(kids[i - 1]) + ' > ' + name(k), Math.round(c[0] - a[1])]); }
            if (depth < 2 && (k.tagName === 'SECTION' || k.classList.contains('col'))) walk(k, depth + 1, path + name(k) + ' / ');
          }
        };
        walk(root, 0, '');
        return out;
      });
      const seen = {};
      rows.forEach(([k, g]) => { seen[k] = (seen[k] || 0) + 1; now[`${dev} ${r} ${k} #${seen[k]}`] = g; });
    }
  }
  await b.close();
  if (ACCEPT) { fs.writeFileSync(BASE, JSON.stringify(now, null, 1) + '\n'); console.log(`spacing: baseline written (${Object.keys(now).length} gaps)`); return; }
  const base = fs.existsSync(BASE) ? JSON.parse(fs.readFileSync(BASE)) : {};
  const bad = [];
  for (const [k, g] of Object.entries(now)) {
    if (!(k in base)) bad.push(`new    ${String(g).padStart(4)}px  ${k}`);
    else if (Math.abs(base[k] - g) > TOL) bad.push(`moved  ${String(base[k]).padStart(4)} -> ${g}px  ${k}`);
  }
  for (const k of Object.keys(base)) if (!(k in now)) bad.push(`gone   ${k}`);
  console.log(bad.length ? `spacing: ${bad.length} gap(s) differ from the baseline; look at the pages, then run node spacing.js --accept\n  ` + bad.join('\n  ') : `spacing: ${Object.keys(now).length} gaps match the baseline`);
  process.exit(bad.length ? 1 : 0);
})();
