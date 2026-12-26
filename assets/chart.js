(() => {
  'use strict';
  const { fmt, pct, t, units } = Plum;
  const ns = 'http://www.w3.org/2000/svg';
  function add(parent, tag, attrs = {}, value) {
    const el = document.createElementNS(ns, tag);
    for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, String(v));
    if (value != null) el.textContent = String(value);
    parent.append(el);
    return el;
  }

  function plot(metrics, compact = false) {
    const { base, patch, unit, change } = metrics;
    const width = compact ? 385 : 740;
    const x0 = compact ? 24 : 38,
      x1 = width - x0;
    const height = compact ? 302 : 315;
    const s = document.createElementNS(ns, 'svg');
    s.setAttribute('viewBox', '0 0 ' + width + ' ' + height);
    s.setAttribute('width', width);
    s.setAttribute('height', height);
    s.setAttribute('role', 'img');
    s.setAttribute('font-family', 'Arial, sans-serif');
    const label =
      t('Before ', '변경 전 ') +
      fmt(base.med, unit) +
      ' ' +
      unit +
      t(', after ', ', 변경 후 ') +
      fmt(patch.med, unit) +
      ' ' +
      unit +
      ', ' +
      pct(change);
    s.setAttribute('aria-label', label);
    add(s, 'title', {}, label);
    add(s, 'rect', { width, height, fill: '#f6f4f9' });
    const largest = Math.max(base.max, patch.max);
    const count = compact ? 3 : 5;
    const exp = 10 ** Math.floor(Math.log10(largest / count));
    const tick = (Math.ceil((largest / count / exp) * 2) * exp) / 2;
    const xmax = count * tick;
    const x = (value) => x0 + ((x1 - x0) * value) / xmax;
    const line = (x1, y1, x2, y2, stroke, w = 1) =>
      add(s, 'line', { x1, y1, x2, y2, stroke, 'stroke-width': w });
    const text = (x, y, value, options = {}) =>
      add(s, 'text', { x, y, fill: '#46404c', 'font-size': compact ? 14 : 16, ...options }, value);
    for (let i = 0; i <= count; i++) {
      const loc = x(i * tick);
      line(loc, 53, loc, height - 48, '#dcd7e3');
      const n = (i * tick) / units[unit];
      const tickLabel = !i
        ? '0'
        : (n >= 10000 || n < 0.001 ? n.toExponential(2) : +n.toPrecision(4)).toString();
      text(loc, height - 21, tickLabel + (i === count ? ' ' + unit : ''), {
        'text-anchor': !i ? 'start' : i === count ? 'end' : 'middle',
        'font-size': compact ? 12 : 14,
      });
    }
    for (const [row, series] of [base, patch].entries()) {
      const y = 96 + row * (compact ? 116 : 122);
      const color = row === 0 ? '#534e5c' : '#5720ad';
      const title = row === 0 ? t('Before', '변경 전') : t('After', '변경 후');
      text(x0, y - 62, title, { fill: color, 'font-weight': 600 });
      text(x1, y - 62, fmt(series.med, unit) + ' ' + unit, {
        'text-anchor': 'end',
        fill: color,
        'font-weight': 600,
      });
      line(x0, y, x1, y, '#d2cadc');
      const positions = series.sorted.map(x);
      if (positions.length <= 100) {
        // Stack adjacent observations vertically, preserving their exact time on the x axis.
        const lanes = new Array(11).fill(-Infinity);
        for (const loc of positions) {
          let lane = lanes.findIndex((last) => loc - last >= 7.4);
          if (lane < 0) lane = lanes.indexOf(Math.min(...lanes));
          lanes[lane] = loc;
          const dy = lane === 0 ? 0 : Math.ceil(lane / 2) * (lane % 2 ? 1 : -1) * 7;
          add(s, 'circle', { cx: loc, cy: y + dy, r: 3.55, fill: color, 'fill-opacity': 0.76 });
        }
      } else {
        const bins = new Array(compact ? 70 : 140).fill(0);
        const w = (x1 - x0) / bins.length;
        for (const loc of positions) bins[Math.min(bins.length - 1, Math.floor((loc - x0) / w))]++;
        const peak = Math.max(...bins);
        bins.forEach((val, i) => {
          if (!val) return;
          const h = Math.max(1, (val / peak) * 35);
          add(s, 'rect', {
            x: x0 + i * w,
            y: y - h,
            width: w - 0.5,
            height: h * 2,
            fill: color,
            'fill-opacity': 0.7,
          });
        });
      }
      const med = x(series.med);
      line(med, y - 41, med, y + 41, '#fff', 5);
      line(med, y - 41, med, y + 41, color, 2.3);
      add(s, 'path', { d: 'M' + (med - 5) + ' ' + (y - 44) + 'h10l-5 7Z', fill: color });
    }
    return s;
  }

  function download(body, name, type) {
    const url = URL.createObjectURL(new Blob([body], { type }));
    const a = document.createElement('a');
    a.href = url;
    a.download = name;
    document.body.append(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 30000);
  }

  const compact = matchMedia('(max-width: 640px)');
  let active;
  function redraw() {
    if (active) document.querySelector('#plot').replaceChildren(plot(active, compact.matches));
  }
  compact.addEventListener('change', redraw);
  const set = (key, value) => (document.getElementById(key).textContent = value);
  function render(metrics) {
    active = metrics;
    const { base, patch, unit, change, wins, paired, ties } = active;
    set('delta', pct(change));
    set('headline', t('Median time', '시간 중앙값'));
    set('medians', fmt(base.med, unit) + ' → ' + fmt(patch.med, unit) + ' ' + unit);
    const faster =
      wins === base.n
        ? t(
            'After was faster in all ' + base.n + ' pairs.',
            base.n + '쌍 모두에서 시간이 줄었습니다.',
          )
        : t(
            'After was faster in ' + wins + ' of ' + base.n + ' pairs.',
            base.n + '쌍 중 ' + wins + '쌍에서 시간이 줄었습니다.',
          );
    set(
      'pair-note',
      paired
        ? faster + (ties ? t(' ' + ties + ' tied.', ' ' + ties + '쌍은 같았습니다.') : '')
        : t('Independent samples. No pairing assumed.', '두 집단을 독립적으로 비교했습니다.'),
    );
    set(
      'plot-info',
      (Math.max(base.n, patch.n) > 100
        ? t(
            'More than 100 samples per series are grouped by time.',
            '표본이 100개를 넘는 계열은 시간대별로 모아 표시합니다.',
          )
        : t('Each dot is one timing.', '점 하나가 측정값 하나입니다.')) +
        ' ' +
        t('The vertical line marks the median.', '세로선은 중앙값입니다.'),
    );
    for (const [key, item] of Object.entries({ base, patch })) {
      set(key + '-n', item.n);
      for (const k of ['med', 'mad', 'min', 'max']) set(key + '-' + k, fmt(item[k], unit));
    }
    set('unit', unit);
    document.querySelector('#results').hidden = false;
    redraw();
  }
  const svg = document.querySelector('#save-svg');
  svg.addEventListener('click', () => {
    if (!active) return;
    download(
      new XMLSerializer().serializeToString(plot(active)),
      'plum-bench.svg',
      'image/svg+xml;charset=utf-8',
    );
  });
  const copy = document.querySelector('#copy-md');
  const fallback = document.querySelector('#manual-copy');
  copy.addEventListener('click', async () => {
    if (!active) return;
    const md = Plum.markdown(active);
    try {
      await navigator.clipboard.writeText(md);
      set('notice', t('Markdown copied.', '마크다운 표를 복사했습니다.'));
    } catch {
      fallback.value = md;
      fallback.hidden = false;
      fallback.focus();
      fallback.select();
      set(
        'notice',
        t('Copy the selected Markdown below.', '아래 선택한 마크다운을 복사해 주세요.'),
      );
    }
  });
  function clear() {
    active = null;
    for (const k of ['delta', 'medians', 'pair-note']) set(k, '');
    for (const td of document.querySelectorAll('#results td')) td.textContent = '';
    document.querySelector('#results').hidden = true;
    document.querySelector('#plot').replaceChildren();
    fallback.hidden = true;
    fallback.value = '';
    set('notice', '');
  }
  Object.assign(Plum, { render, download, clear });
})();
