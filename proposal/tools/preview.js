// Local preview of the deck, per the type's viewer notes: JS off, only deck files and mapped assets served.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const S = process.argv[2], only = process.argv.slice(3);
const P = S + '/deck/project/';
const deck = JSON.parse(fs.readFileSync(P + 'deck.json', 'utf8'));
const A = S + '/assets/';
const blobs = JSON.parse(fs.readFileSync(A + 'blob-map.json', 'utf8'));
fs.mkdirSync(S + '/prev', { recursive: true });
const ids = only.length ? only : deck.order;
const css = `* { margin: 0 } body { font: 32px/1.2 sans-serif } body > section { width: 1920px !important; height: 1080px !important; overflow: hidden !important; box-sizing: border-box !important; position: relative; isolation: isolate }
section[hidden], aside, noscript { display: none !important } h1 { font-size: 96px; font-weight: 600 } h2 { font-size: 64px; font-weight: 600 } h3 { font-size: 44px; font-weight: 600 }
p, li, h1, h2, h3, td, th { overflow-wrap: break-word; text-wrap: pretty } x-shape, x-icon, x-embed { display: block } x-embed { background: #8884 !important }`;
const faces = Object.values(deck.faces).map(f => `@font-face { font-family: "${f.family}"; src: url(${f.src}) }`).join('\n');
const html = `<!doctype html><html><head><meta charset="utf-8"><style>${css}\n${faces}</style><link rel="stylesheet" href="/project/deck.css"></head><body>${ids.map(id => fs.readFileSync(P + 'slides/' + id + '.html', 'utf8')).join('\n')}</body></html>`;
(async () => {
  const b = await chromium.launch({ args: ['--host-resolver-rules=MAP * ^NOTFOUND'] });
  const ctx = await b.newContext({ javaScriptEnabled: false, viewport: { width: 1920, height: 1080 } });
  const p = await ctx.newPage(); let first = true;
  await p.route('**/*', (r) => {
    const u = new URL(r.request().url());
    if (u.pathname === '/' && first) { first = false; return r.fulfill({ body: html, contentType: 'text/html' }); }
    if (u.pathname === '/project/deck.css') return r.fulfill({ body: fs.readFileSync(P + 'deck.css'), contentType: 'text/css' });
    const m = u.pathname.match(/^\/_blob\/([0-9a-f]+)$/);
    if (m && blobs[m[1]]) { const f = A + blobs[m[1]]; const ext = path.extname(f); return r.fulfill({ body: fs.readFileSync(f), contentType: ext === '.svg' ? 'image/svg+xml' : ext === '.png' ? 'image/png' : 'font/woff2' }); }
    return r.abort('aborted');
  });
  await p.goto('http://deck.local/'); await p.waitForTimeout(800);
  await p.evaluate(() => {
    document.querySelectorAll('.fragment').forEach(e => e.classList.add('visible'));
    document.querySelectorAll('body > section').forEach(sec => { let seenFlow = false; for (const c of sec.children) { const cs = getComputedStyle(c); if (cs.position !== 'absolute') { seenFlow = true; break; } c.style.zIndex = '-1'; } });
  });
  const out = [];
  for (const id of ids) {
    const el = await p.$('section#' + id); await el.scrollIntoViewIfNeeded(); await p.waitForTimeout(150);
    const f = S + '/prev/' + id + '.png'; await el.screenshot({ path: f, animations: 'disabled' }); out.push(f);
    // overflow report: any element whose box passes the slide's bottom 952 (except pinned footer) or right 1792
    const bad = await p.evaluate((id) => { const sec = document.getElementById(id); const sb = sec.getBoundingClientRect(); const res = [];
      sec.querySelectorAll('*').forEach(e => { if (e.closest('svg') && e.tagName !== 'svg') return; const r = e.getBoundingClientRect(); if (!r.width) return; const x = r.right - sb.left, y = r.bottom - sb.top;
        const cls = (e.className && e.className.baseVal !== undefined ? e.className.baseVal : e.className) || '';
        if (/foot|src/.test(cls) || e.closest('.foot,.src')) return;
        if (y > 932 || x > 1800 || r.left - sb.left < 100) res.push(e.tagName + '.' + String(cls).slice(0, 20) + ' r' + Math.round(x) + ' b' + Math.round(y) + ' "' + (e.textContent || '').trim().slice(0, 30) + '"'); });
      // text overflow inside boxes
      sec.querySelectorAll('p,h2,h3').forEach(e => { if (e.scrollWidth > e.clientWidth + 2) res.push('WIDE ' + e.tagName + ' "' + e.textContent.trim().slice(0, 30) + '" ' + e.scrollWidth + '>' + e.clientWidth); });
      return res.slice(0, 8); }, id);
    if (bad.length) console.log(id, '\n  ' + bad.join('\n  '));
  }
  await b.close();
  console.log('shots:', out.length);
})();
