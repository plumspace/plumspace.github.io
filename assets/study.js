(() => {
  'use strict';
  const samples = new Map();
  const lines = document.querySelector('#raw').content.textContent.trim().split('\n');
  for (const line of lines.slice(1)) {
    const [key, , before, after] = line.split(',');
    if (!samples.has(key)) samples.set(key, { a: [], b: [] });
    const item = samples.get(key);
    item.a.push(Number(before));
    item.b.push(Number(after));
  }
  const select = document.getElementById('case');
  const read = () => {
    const key = new URL(location.href).searchParams.get('case');
    if (samples.has(key)) select.value = key;
    else select.selectedIndex = 0;
    const { a, b } = samples.get(select.value);
    Plum.clear();
    Plum.render(Plum.analyze(a, b));
    const other = document.querySelector('.lang');
    other.search = location.search;
  };
  select.addEventListener('change', () => {
    const url = new URL(location.href);
    if (select.selectedIndex === 0) url.searchParams.delete('case');
    else url.searchParams.set('case', select.value);
    history.replaceState(null, '', url.href);
    read();
  });
  document.querySelector('#save-csv').addEventListener('click', () => {
    const { a, b } = samples.get(select.value);
    Plum.download(Plum.csv(a, b), select.value + '.csv', 'text/csv;charset=utf-8');
  });
  window.addEventListener('pageshow', read);
  read();
})();
