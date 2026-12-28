#!/usr/bin/env node
// Render the current standalone HTML files. Does not overwrite manual HTML edits.
// Usage: node render.cjs [--build]
const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');
const { execFileSync } = require('child_process');

const here = __dirname;
const out = path.resolve(here, '..', 'output');
if (process.argv.includes('--build')) {
  execFileSync('python3', [path.join(here, 'build.py')], { stdio: 'inherit' });
}
let playwright;
for (const name of ['playwright', 'playwright-core', '/node_modules/playwright-core']) {
  try { playwright = require(name); break; } catch (e) {}
}
if (!playwright) throw new Error('Install playwright or playwright-core to render.');

(async () => {
  fs.mkdirSync(out, { recursive: true });
  const spec = JSON.parse(fs.readFileSync(path.join(here, 'design-spec.json'), 'utf8'));
  const candidates = [process.env.CHROME_PATH, '/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser'].filter(Boolean);
  const executablePath = candidates.find(p => fs.existsSync(p));
  const browser = await playwright.chromium.launch({
    headless: true,
    ...(executablePath ? { executablePath } : {}),
    args: ['--no-sandbox', '--disable-gpu']
  });
  try {
    const page = await browser.newPage({
      viewport: { width: spec.canvas.width, height: spec.canvas.height },
      deviceScaleFactor: 1
    });
    const report = [];
    for (const s of spec.slides) {
      await page.goto(pathToFileURL(path.join(here, s.id + '.html')).href);
      await page.evaluate(async () => { await document.fonts.ready; });
      const checks = await page.evaluate(() => {
        const issues = [];
        const slide = document.querySelector('.slide');
        const fonts = [...document.fonts].map(f => ({ family: f.family, weight: f.weight, status: f.status }));
        if (!document.fonts.check('800 40px Vazirmatn', 'فروشگاه')) issues.push('Vazirmatn not loaded');
        const els = [...document.querySelectorAll('header, .series, .brand, .label, h1, .ln, .art, .body, footer, .counter, .note, .cta-kicker')];
        const boxes = {};
        for (const el of els) {
          const r = el.getBoundingClientRect();
          const key = el.tagName.toLowerCase() + (el.className ? '.' + String(el.className).replaceAll(' ', '.') : '');
          boxes[key + ':' + (el.textContent || '').trim().slice(0, 45)] = [r.x, r.y, r.width, r.height].map(v => Math.round(v));
          if (r.left < 60 || r.right > 1020 || r.top < 30 || r.bottom > 1320) issues.push('Outside safe margin: ' + key);
          if (el.classList.contains('ln')) {
            const range = document.createRange();
            range.selectNodeContents(el);
            const t = range.getBoundingClientRect();
            const parent = el.closest('.body') || el.closest('h1');
            const p = parent.getBoundingClientRect();
            if (t.left < p.left - 1 || t.right > p.right + 1 || t.left < 60 || t.right > 1020)
              issues.push('Text overflow: ' + el.textContent + ' ' + JSON.stringify([t.left,t.right,p.left,p.right]));
          }
        }
        const main = [...slide.querySelectorAll(':scope > header, :scope > .label, :scope > h1, :scope > .art, :scope > .body, :scope > footer')];
        for (let i = 0; i < main.length; i++) for (let j = i + 1; j < main.length; j++) {
          const a = main[i].getBoundingClientRect(), b = main[j].getBoundingClientRect();
          const overlapX = Math.min(a.right,b.right)-Math.max(a.left,b.left);
          const overlapY = Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top);
          if (overlapX > 1 && overlapY > 1) issues.push('Overlap: ' + main[i].tagName + '.' + main[i].className + ' / ' + main[j].tagName + '.' + main[j].className + ' = ' + Math.round(overlapY));
        }
        return { issues, fonts, boxes, direction: getComputedStyle(slide).direction };
      });
      await page.screenshot({ path: path.join(out, s.output), type: 'png', clip: { x: 0, y: 0, width: spec.canvas.width, height: spec.canvas.height } });
      report.push({ slide: s.id, ...checks });
    }
    fs.copyFileSync(path.join(out, spec.cover.sameAs), path.join(out, spec.cover.file));
    if (process.env.QTARAZ_QA_REPORT) fs.writeFileSync(process.env.QTARAZ_QA_REPORT, JSON.stringify({ browser: browser.version(), report }, null, 2));
    for (const r of report) console.log(r.slide, JSON.stringify(r.issues));
  } finally {
    await browser.close();
  }
})().catch(e => { console.error(e); process.exit(1); });
