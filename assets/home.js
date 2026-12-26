(() => {
  'use strict';
  const ko = document.documentElement.lang === 'ko';
  const fig = document.querySelector('.drawing');
  for (const btn of document.querySelectorAll('.map-controls button')) {
    btn.addEventListener('click', () => {
      fig.dataset.kind = btn.dataset.kind;
      for (const el of fig.querySelectorAll('button'))
        el.setAttribute('aria-pressed', String(el === btn));
      const count = btn.dataset.kind === 'points' ? '5,650' : '59';
      fig.querySelector('.map-caption').textContent = ko
        ? '형식 해석 ' + count + '회'
        : count + ' format reads';
    });
  }
  const filters = document.querySelectorAll('.filters button');
  const rows = document.querySelectorAll('.index li');
  for (const btn of filters) {
    btn.addEventListener('click', () => {
      const filter = btn.dataset.filter;
      for (const el of filters) el.setAttribute('aria-pressed', String(el === btn));
      let count = 0;
      for (const row of rows) {
        row.hidden = !['all', row.dataset.state, row.dataset.runtime].includes(filter);
        if (!row.hidden) count++;
      }
      document.querySelector('#shown').textContent = String(count).padStart(2, '0');
    });
  }
  const language = document.querySelector('.lang');
  language.addEventListener('click', () => {
    if (['#tools', '#notes'].includes(location.hash)) language.hash = location.hash;
  });
})();
