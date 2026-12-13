const AMDMAX = Math.max(...JSON.parse(require('fs').readFileSync(__dirname + '/site/core.json', 'utf8')).amd.map(a => a.n));   // the newest Amendment Act on the site
const { chromium, devices } = require('playwright');
const core = require('./site/core.json');
const text = require('./site/text.json');
const norm = s => s.toUpperCase().replace(/[-\s]/g, '');
const ARTS = new Set(core.arts.map(a => norm(a[0])));
const GL = new Set(text.g.map(([t]) => t.toLowerCase().replace(/[^a-z0-9]+/g, '-')));
const FEAT = new Set(Object.keys(text.bs.feat).concat(['method']));
function valid(h) {
  const x = decodeURIComponent(h.slice(1)); let m;
  if (['', 'contents', 'schedules', 'themes', 'amendments', 'glossary', 'saved', 'about', 'preamble', 'basic-structure', 'next-amendment'].includes(x)) return true;
  if (/^preamble@\d{4}(-\d\d-\d\d)?$/.test(x)) return !!(core.vf || {}).Preamble;
  if ((m = x.match(/^art-([^.@]+)(?:\.([^@]+))?(?:@(\d{4}(?:-\d\d-\d\d)?))?$/))) return ARTS.has(norm(m[1])) && (!m[3] || !!(core.vf || {})[m[1]]);
  if ((m = x.match(/^sch-([A-Z]+)(?:-b(\d+))?$/))) { const s = text.s[m[1]]; return !!s && (!m[2] || +m[2] < s.b.length); }
  if ((m = x.match(/^part-(.+)$/))) return core.parts.some(p => p.n === m[1]);
  if ((m = x.match(/^theme-(.+)$/))) return core.themes.some(t => t.id === m[1]);
  if ((m = x.match(/^amend-(\d+)$/))) return +m[1] >= 1 && +m[1] <= AMDMAX;
  if ((m = x.match(/^basic-structure-(.+)$/))) return FEAT.has(m[1]) || ['method', 'struck'].includes(m[1]);
  if ((m = x.match(/^g-(.+)$/))) return GL.has(m[1]);
  return false;
}
(async () => {
  const routes = ['', '#contents', '#schedules', '#themes', '#amendments', '#glossary', '#saved', '#about', '#preamble', '#basic-structure', '#basic-structure-method', '#basic-structure-struck', '#next-amendment'];
  core.arts.forEach(a => routes.push('#art-' + a[0]));
  core.parts.forEach(p => routes.push('#part-' + p.n));
  core.sch.forEach(s => routes.push('#sch-' + s.k));
  core.themes.forEach(t => routes.push('#theme-' + t.id));
  [1, 7, 42, 44, 99, 106, AMDMAX].filter((n, i, xs) => xs.indexOf(n) === i).forEach(n => routes.push('#amend-' + n));
  // each article's oldest version, opened from its link (the text as it stood)
  Object.entries(core.vf || {}).forEach(([n, f]) => routes.push((n === 'Preamble' ? '#preamble' : '#art-' + n) + '@' + f[f.length - 1].slice(0, 4)));
  const b = await chromium.launch();
  const envs = [['desktop', { viewport: { width: 1366, height: 860 } }], ['iphone', devices['iPhone 13']], ['android', devices['Pixel 7']], ['small', { viewport: { width: 320, height: 640 }, isMobile: true, hasTouch: true }], ['tablet', devices['iPad (gen 7)']]];
  const report = {};
  // what each kind of page must show (moved here from test.py's own sweep)
  const omitted = new Set(core.arts.filter(a => a[3]).map(a => a[0]));
  const need = r => /^#art-[^@]+$/.test(r) ? ['.ahead h1'].concat(omitted.has(r.slice(5)) ? [] : ['.plain']) : /^#sch-[A-Z]+$/.test(r) ? ['.blocks'] : /^#(part|theme)-/.test(r) ? ['.lt'] : /^#(glossary|amendments|amend-\d+|saved|contents|preamble|next-amendment)$/.test(r) || r === '' ? ['#view .view'] : [];
  // the five devices run side by side, each in its own context
  await Promise.all(envs.map(async ([name, ctx]) => {
    const c = await b.newContext({ ...ctx, colorScheme: name === 'android' ? 'dark' : 'light' });
    const p = await c.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(['pageerror', p.url().split('#')[1], e.message]));
    p.on('console', m => { if (m.type() === 'error') errs.push(['console', p.url().split('#')[1], m.text()]); });
    p.on('requestfailed', r => errs.push(['reqfail', r.url()]));
    await p.goto('http://localhost:8766/preview.html#art-1'); await p.waitForSelector('#text', { timeout: 15000 });
    const over = [], bad = [], hrefs = new Set();
    const list = routes;
    for (const r of list) {
      await p.evaluate(h => { location.hash = h || '#'; }, r); await p.waitForTimeout(r.includes('@') ? 120 : 25);
      const req = need(r);
      const res = await p.evaluate(req => {
        const v = document.querySelector('#view');
        const txt = v.innerText;
        const o = document.documentElement.scrollWidth > document.documentElement.clientWidth + 1;
        const wide = o ? [...document.querySelectorAll('#view *')].filter(e => e.getBoundingClientRect().right > document.documentElement.clientWidth + 1).slice(0, 3).map(e => e.tagName + '.' + e.className) : [];
        const hs = [...document.querySelectorAll('a[href^="#"]')].map(a => a.getAttribute('href')).filter(h => h.length < 2 || !document.getElementById(h.slice(1)));   // a jump to an element on the page is not a route
        const miss = req.filter(q => !document.querySelector(q));
        return { miss, o, wide, junk: /undefined|NaN|\[object|null\b(?! and void)/.test(txt) ? (txt.match(/.{0,40}(undefined|NaN|\[object|null\b).{0,40}/) || [''])[0] : '', empty: txt.trim().length < 40, hs };
      }, req);
      if (res.o) over.push([r, res.wide]);
      if (res.miss.length) bad.push([r, 'missing ' + res.miss.join(', ')]);
      if (res.junk || res.empty) bad.push([r, res.junk, res.empty]);
      res.hs.forEach(h => hrefs.add(h));
    }
    let broken = [];
    if (name === 'desktop') broken = [...hrefs].filter(h => !valid(h));
    report[name] = { routes: list.length, errs: errs.slice(0, 10), nerr: errs.length, over: over.slice(0, 10), nover: over.length, bad: bad.slice(0, 10), broken: broken.slice(0, 20), nhrefs: hrefs.size };
    await c.close();
  }));
  let fail = 0;
  for (const [name] of envs) { const x = report[name]; console.log(name, JSON.stringify(x)); fail += x.nerr + x.nover + x.bad.length + x.broken.length; }
  await b.close();
  process.exitCode = fail ? 1 : 0;
})();
