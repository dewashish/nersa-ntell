const { chromium } = require('playwright');
(async () => {
  const S = process.argv[2];
  const b = await chromium.launch();
  // 1. the shift infographic, both states, from the website's own drawing code
  const c1 = await b.newContext({ viewport: { width: 700, height: 470 }, deviceScaleFactor: 2 });
  const p1 = await c1.newPage();
  p1.on('pageerror', e => console.log('err', e.message));
  await p1.goto('file://' + S + '/site/shift.html');
  for (const [name, p] of [['shift-today', 0], ['shift-next', 1]]) {
    await p1.evaluate((p) => { viz.state.p = p; viz.state.appear = 1; viz.rebuild(); }, p);
    await (await p1.$('#c')).screenshot({ path: S + '/assets/' + name + '.png', omitBackground: true });
  }
  // 2. the hero orb and its field, satellites and copy hidden
  const c2 = await b.newContext({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 2, reducedMotion: 'reduce' });
  const p2 = await c2.newPage();
  await p2.goto('http://localhost:8765/', { waitUntil: 'networkidle' });
  await p2.waitForTimeout(2500);
  await p2.addStyleTag({ content: `.sats, .sat-hit, .sat-tip, .hero__orbit, .hero__hint, .hero__text, .hero__meta, header, .rail, nav, .skip { visibility: hidden !important; }
    html, body, .hero, main, section { background: transparent !important; } .hero::before, .hero::after { display: none !important; }` });
  await p2.waitForTimeout(600);
  await p2.screenshot({ path: S + '/assets/hero-field-full.png', omitBackground: true });
  await b.close();
})();
