import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import '../assets/metrics.js';

const { parse, analyze, csv, pct, fmt, markdown } = globalThis.Plum;
const read = (file) => readFileSync(new URL('../data/' + file, import.meta.url), 'utf8');
const close = (x, y) => assert.ok(Math.abs(x - y) < 1e-9, x + ' differs from ' + y);

test('medians use the full columns, not median ratios', () => {
  const result = analyze([1, 10, 100], [2, 5, 150]);
  assert.equal(result.change, -50);
  assert.equal(result.base.mad, 9);
  assert.equal(result.patch.mad, 3);
  assert.equal(result.wins, 1);
  assert.equal(result.ties, 0);
  assert.equal(result.ratio, 2);
});
test('ties, even samples, and independent observations', () => {
  const a = [4, 2, 4, 3],
    b = [1, 2, 3, 3];
  const result = analyze(a, b);
  assert.equal(result.base.med, 3.5);
  assert.equal(result.patch.med, 2.5);
  assert.equal(result.patch.mad, 0.5);
  assert.equal(result.ties, 2);
  assert.equal(result.wins, 2);
  assert.throws(() => analyze(a, b.slice(0, 2)));
  assert.equal(analyze(a, b.slice(0, 2), false).wins, null);
  assert.deepEqual(a, [4, 2, 4, 3]);
});
test('CSV and spreadsheet paste, units, byte order mark and blank lines', () => {
  const expected = { a: [1, 3], b: [2, 4], paired: true, origin: 'text' };
  assert.deepEqual(parse('\uFEFFbefore,after\r\n1,2\r\n\r\n"3", "4"'), expected);
  assert.deepEqual(parse('1\t2\n  3   4'), expected);
  assert.deepEqual(parse('1000;2000\n3000;4000', 'µs'), expected);
  assert.deepEqual(parse('1e6,2e6\n3e6,4e6', 'ns'), expected);
  assert.deepEqual(parse('0.001 0.002\n.003 .004', 's'), expected);
  assert.deepEqual(parse(csv(expected.a, expected.b), 's'), { ...expected, origin: 'csv-ms' });
});
test('reject silently dropped data, code, NaNs and unsupported formats', () => {
  for (const text of [
    '',
    '1 2',
    '1 2\n3',
    '1,2\n3,',
    '1,2\n3,4,5',
    '1,0\n2,3',
    'a,b\n1,2\n3,4',
    '1,2\n3,Infinity',
    '-1,2\n3,4',
    '1e999,2\n3,4',
    '1,2\n3,=A1',
    'base_ms,patch\n1,2\n3,4',
    '{',
    '{}',
    '{"results":[{},{}]}',
    '1,2\n'.repeat(20001),
    ' '.repeat(1500001),
  ])
    assert.throws(() => parse(text));
  assert.throws(() => parse('1 2\n2 3', 'year'));
});
test('hyperfine takes seconds and excludes identifying command labels', () => {
  const data = parse(
    JSON.stringify({
      results: [
        { command: 'never show this', times: [0.1, 0.2, 0.3] },
        { command: 'never show that', times: [0.05, 0.15] },
      ],
    }),
    'µs',
  );
  assert.deepEqual(data, { a: [100, 200, 300], b: [50, 150], paired: false, origin: 'hyperfine' });
  const text = markdown(analyze(data.a, data.b, data.paired));
  assert.match(text, /independently/);
  assert.doesNotMatch(text, /pairs|never show/);
});
test('rounding preserves time direction for small differences', () => {
  assert.equal(pct(0), '0%');
  assert.match(pct(0.002), /^\+/);
  assert.match(pct(-0.002), /^−/);
  assert.equal(fmt(0.00445, 'µs'), '4.45');
});
test('every published workload round-trips, headline cases match the reports', () => {
  let count = 0,
    total = 0;
  const facts = {
    10788: ['chromium-svg_fit', 0.73, 0.17],
    819: ['py311-list', 1.36, 0.58],
    11074: ['chi_gif', 0.36, 0.28],
    1584: ['rebuild', 7.93, 4.45],
    1552: ['geo', 31.16, 9.94],
    3242: ['routes-normal-route1km', 11.54, 5.79],
    2780: ['cycloidal_seven_layers', 85.56, 59.93],
    4482: ['emoji', 12.97, 10.91],
    4574: ['314-0-widths', 4.68, 0.43],
  };
  for (const { pr } of JSON.parse(read('sources.json'))) {
    const id = pr.split('/').at(-1);
    const cases = new Map();
    const lines = read(id + '.csv')
      .trim()
      .split(/\r?\n/);
    for (const row of lines.slice(1)) {
      const [key, pair, a, b] = row.split(',');
      if (!cases.has(key)) cases.set(key, [[], []]);
      const cols = cases.get(key);
      cols[0].push(+a);
      cols[1].push(+b);
      assert.equal(cols[0].length, +pair);
      total++;
    }
    for (const [key, [a, b]] of cases) {
      count++;
      const metrics = analyze(a, b);
      assert.deepEqual(parse(csv(a, b)), { a, b, paired: true, origin: 'csv-ms' });
      const [primary, x, y] = facts[id];
      if (key === primary) {
        close(+metrics.base.med.toFixed(2), x);
        close(+metrics.patch.med.toFixed(2), y);
      }
    }
    assert.ok(cases.has(facts[id][0]));
  }
  assert.equal(count, 170);
  assert.equal(total, 5560);
});
