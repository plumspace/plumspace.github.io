// These tests run against local files. No web server or account is needed.
import { chromium, firefox, webkit } from 'playwright';
import assert from 'node:assert/strict';
import { readFile, writeFile } from 'node:fs/promises';
import { AxeBuilder } from '@axe-core/playwright';
import '../assets/metrics.js';

const root = new URL('../', import.meta.url);
const engines = process.argv.includes('--quick') ? [chromium] : [chromium, firefox, webkit];
const audit = process.argv.includes('--audit');
const issues = [];
const screens = [
  [320, 760],
  [390, 850],
  [760, 950],
  [880, 820],
  [1024, 780],
  [1370, 930],
];
const summary = {};
function inspect(page, code) {
  page.on('pageerror', (e) => issues.push([code, e.message]));
  page.on('console', (m) => {
    if (m.type() === 'error') issues.push([code, m.text().slice(0, 160)]);
  });
  page.on('request', (req) => {
    if (/^https?:/.test(req.url())) issues.push([code, 'Unexpected network request']);
  });
  page.setDefaultTimeout(6000);
}
async function checkWidth(page, id, widths = screens) {
  for (const [width, height] of widths) {
    await page.setViewportSize({ width, height });
    await page.evaluate(() => document.fonts.ready);
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    if (overflow > 1) issues.push([id, width, 'horizontal overflow', overflow]);
  }
}
async function auditPage(page, id) {
  const out = await new AxeBuilder({ page })
    .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'])
    .analyze();
  for (const f of out.violations)
    issues.push([
      id,
      f.id,
      f.nodes.map((n) => n.target.join(' ')).slice(0, 4),
      f.nodes[0].failureSummary?.slice(-145),
    ]);
}
async function download(page, button) {
  const waiting = page.waitForEvent('download');
  await page.click(button);
  const item = await waiting;
  assert.equal(await item.failure(), null);
  return readFile(await item.path(), 'utf8');
}

for (const engine of engines) {
  const browser = await engine.launch();
  const code = engine.name();
  const totals = (summary[code] = { variants: 0, guideSteps: 0, languages: 0 });
  try {
    const ctx = await browser.newContext({ acceptDownloads: true, reducedMotion: 'reduce' });
    await ctx.route(/^https?:/, (route) => route.abort());
    const page = await ctx.newPage();
    inspect(page, code);
    for (const language of ['', 'ko/']) {
      totals.languages++;
      const id = code + ' ' + (language ? 'ko' : 'en');
      const open = async (path) => {
        await page.goto(new URL(language + path, root).href);
        await page.evaluate(() => document.fonts.ready);
      };
      await open('index.html');
      await checkWidth(page, id + ' home');
      await page.click('button[data-kind="lines"]');
      assert.match(await page.innerText('.map-caption'), /59/);
      await page.click('button[data-kind="points"]');
      assert.match(await page.innerText('.map-caption'), /5,650/);
      const all = await page.locator('.index a').evaluateAll((nodes) => nodes.map((n) => n.href));
      assert.equal(all.length, 9);
      for (const [key, count] of Object.entries({ merged: 4, javascript: 3, python: 6, all: 9 })) {
        await page.click('[data-filter="' + key + '"]');
        assert.equal(await page.locator('.index li:visible').count(), count);
      }
      for (const url of all) {
        await page.goto(url);
        await page.locator('#results').waitFor();
        await checkWidth(page, id + ' article ' + url.split('/').at(-2), [
          [320, 710],
          [768, 810],
          [1370, 930],
        ]);
        const opts = await page
          .locator('#case option')
          .evaluateAll((nodes) => nodes.map((n) => n.value));
        for (const choice of opts) {
          await page.selectOption('#case', choice);
          assert.notEqual(await page.textContent('#delta'), '');
          const result = await page.evaluate(() => {
            const keys = [
              'base-n',
              'base-med',
              'patch-med',
              'base-mad',
              'patch-mad',
              'unit',
              'medians',
              'delta',
            ];
            return [
              document.querySelector('#case').value,
              ...keys.map((id) => document.getElementById(id).textContent),
            ];
          });
          const [value, n, am, bm, ad, bd, unit, medians, delta] = result;
          assert.equal(value, choice);
          const data = await page.locator('#raw').evaluate((t) => t.content.textContent);
          const records = data
            .trim()
            .split('\n')
            .map((l) => l.split(','))
            .filter((r) => r[0] === choice);
          const a = records.map((r) => +r[2]),
            b = records.map((r) => +r[3]);
          const med = (xs) =>
            xs
              .toSorted((a, b) => a - b)
              .slice(Math.floor((xs.length - 1) / 2), Math.ceil((xs.length + 1) / 2))
              .reduce((sum, v, _, xs) => sum + v / xs.length, 0);
          const mad = (xs) => med(xs.map((x) => Math.abs(x - med(xs))));
          const multiplier = 1 / Plum.units[unit];
          for (const [observed, source] of [
            [am, med(a)],
            [bm, med(b)],
            [ad, mad(a)],
            [bd, mad(b)],
          ]) {
            const absoluteError = Math.abs(Number(observed) - source * multiplier);
            assert.ok(
              absoluteError <= 0.00500001,
              'mismatched measurement ' + observed + ' ' + source,
            );
          }
          assert.equal(+n, records.length);
          assert.equal(medians, am + ' → ' + bm + ' ' + unit);
          assert.equal(delta, Plum.pct(((med(b) - med(a)) / med(a)) * 100));
          totals.variants++;
        }
        const last = opts.at(-1);
        await page.reload();
        await page.evaluate(() => document.fonts.ready);
        assert.equal(await page.inputValue('#case'), last);
        await page.click('a.lang');
        await page.waitForLoadState('load');
        await page.evaluate(() => document.fonts.ready);
        assert.equal(await page.inputValue('#case'), last);
      }
      await open('guide.html');
      for (let i = 1; i <= 8; i++) {
        assert.equal(
          (await page.textContent('#count')).trim(),
          String(i).padStart(2, '0') + ' / 08',
        );
        totals.guideSteps++;
        await page.click('#next');
      }
      await checkWidth(page, id + ' guide', [
        [390, 844],
        [1280, 900],
      ]);
      for (const file of ['compare/index.html', 'compare/plum-bench.html']) {
        await open(file);
        await checkWidth(page, id + file);
        await page.click('#sample-run');
        assert.equal(await page.textContent('#delta'), '−43.8%');
        await checkWidth(page, id + file + ' result');
        const svg = await download(page, '#save-svg');
        const csv = await download(page, '#save-csv');
        assert.match(svg, /xmlns="http:\/\/www.w3.org\/2000\/svg"/);
        assert.match(svg, /7\.93 ms/);
        assert.match(svg, /4\.45 ms/);
        assert.equal(Plum.parse(csv).a.length, 24);
        await page.click('#reset');
        assert.ok(await page.locator('#results').isHidden());
        await page.fill('#timings', '2 3\n4 5');
        await page.click('#compare');
        assert.equal(await page.textContent('#delta'), '+33.3%');
        await page.fill('#timings', '1 3\n2 invalid');
        assert.ok(await page.locator('#results').isHidden());
        await page.click('#compare');
        assert.ok((await page.textContent('#error')).length > 0);
        await page.fill('#timings', '1 3\n2 4');
        await page.selectOption('#scale', 's');
        await page.click('#compare');
        assert.equal(await page.textContent('#unit'), 's');
        await page.setInputFiles('#file-chooser', {
          name: 'test.csv',
          mimeType: 'text/csv',
          buffer: Buffer.from(csv),
        });
        await page.waitForFunction(() =>
          document.querySelector('#timings').value.startsWith('base_ms'),
        );
        await page.click('#compare');
        assert.equal(await page.textContent('#delta'), '−43.8%');
        await page.fill(
          '#timings',
          JSON.stringify({
            results: [{ times: [0.002, 0.008] }, { times: [0.002, 0.003, 0.004] }],
          }),
        );
        await page.click('#compare');
        assert.equal(await page.textContent('#delta'), '−40.0%');
        assert.equal(await page.locator('#paired').isChecked(), false);
        assert.ok(await page.locator('#save-csv').isHidden());
      }
      if (audit && engine === chromium) {
        const axctx = await browser.newContext({ bypassCSP: true });
        const ax = await axctx.newPage();
        for (const path of [
          'index.html',
          'notes/ezdxf-format/index.html',
          'compare/index.html',
          'compare/plum-bench.html',
          'guide.html',
        ]) {
          await ax.goto(new URL(language + path, root).href);
          if (path.startsWith('compare')) await ax.click('#sample-run');
          await auditPage(ax, id + ' ' + path);
        }
        await axctx.close();
      }
    }
    console.log(code, totals);
    await ctx.close();
  } finally {
    await browser.close();
  }
}
console.log(
  JSON.stringify({ summary, problems: issues.length, first: issues.slice(0, 20) }, null, 2),
);
if (issues.length) process.exitCode = 1;
