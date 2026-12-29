// Opens each animation page in headless Chromium, runs every scenario and renders every step,
// and fails on tracer or page errors. Pages are checked several at a time (JOBS=n, 4 by default).
// Usage: node tools/check_animations.js [project-folder ...]      (without arguments: every project)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const every = () => fs.readdirSync(root).filter(d => /^\d{4}-/.test(d))
  .flatMap(d => fs.readdirSync(path.join(root, d)).filter(v => /^v\d-/.test(v)).map(v => path.join(root, d, v)));

(async () => {
  const dirs = process.argv.length > 2 ? process.argv.slice(2).map(d => path.resolve(d)) : every();
  const browser = await chromium.launch();
  let failed = 0, steps = 0, next = 0;
  async function check(page, errors, dir) {
    errors.length = 0;
    await page.goto('file://' + path.join(dir, 'animation/index.html'));
    const res = await page.evaluate(() => {
      document.querySelector('[data-tab="walk"]').click();
      return (window.__scenarios || []).map(run => {
        const fr = run();
        for (let i = 0; i < fr.length; i++) document.getElementById('next').click();
        const err = fr.find(f => f.say.startsWith('Tracer error'));
        return { n: fr.length, err: err ? err.say : '' };
      });
    });
    const bad = res.filter(r => r.n < 4 || r.err);
    const cx = await page.evaluate(() => [PROBLEM.time, PROBLEM.space, PROBLEM.tc, PROBLEM.sc].join(' '));
    const code = await page.evaluate(() => document.querySelectorAll('#cppcode .kw').length);
    steps += res.reduce((s, r) => s + r.n, 0);
    if (res.length && !bad.length && !errors.length && !cx.includes('?') && code) return;
    failed++;
    console.log(`FAIL ${path.relative(root, dir)} scenarios=${res.length} steps=${res.map(r => r.n).join('/')} cx=[${cx}] ${errors.join(' | ')} ${bad.map(b => b.err).join(' | ')}`);
  }
  async function worker() {
    const page = await browser.newPage(), errors = [];
    page.on('pageerror', e => errors.push(e.message));
    page.on('console', m => m.type() === 'error' && errors.push(m.text()));
    while (next < dirs.length) {
      const dir = dirs[next++];
      try { await check(page, errors, dir); } catch (e) { failed++; console.log(`FAIL ${path.relative(root, dir)} ${e.message}`); }
    }
  }
  await Promise.all(Array.from({ length: +process.env.JOBS || 4 }, worker));
  await browser.close();
  console.log(`${dirs.length - failed} of ${dirs.length} animations played without errors, ${steps} steps`);
  process.exit(failed ? 1 : 0);
})();
