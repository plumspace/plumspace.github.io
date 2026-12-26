(() => {
  'use strict';
  const el = (id) => document.getElementById(id);
  const { t, clear, parse, render, analyze, download, csv, maxChars } = Plum;
  const timings = el('timings'),
    scale = el('scale'),
    paired = el('paired');
  let current,
    pending = 0;
  const example = el('sample').content.textContent.trim();
  const status = (msg) => (el('error').textContent = msg);
  function resetOutput() {
    pending++;
    current = null;
    clear();
    el('origin').hidden = true;
    el('waiting').hidden = false;
    el('save-csv').hidden = false;
    status('');
    timings.removeAttribute('aria-invalid');
  }
  function prefill() {
    resetOutput();
    const json = timings.value.trimStart().startsWith('{');
    const explicit = /^(?:base|before)_ms[,;\t\s]+(?:after|patch)_ms\s*(?:\r|\n)/i.test(
      timings.value.trimStart(),
    );
    if (json || explicit) scale.value = json ? 's' : 'ms';
    scale.disabled = json || explicit;
    if (json) paired.checked = false;
    paired.disabled = json;
  }
  function run() {
    resetOutput();
    try {
      const data = parse(timings.value, scale.value);
      const { a, b, origin } = data;
      const metrics = analyze(a, b, data.paired && paired.checked);
      const fromSample = timings.value.trim() === example && scale.value === 'ms';
      if (fromSample || origin === 'hyperfine') {
        el('origin').textContent = fromSample
          ? t('Map experiment · ezdxf #1584', '지도 실험 · ezdxf #1584')
          : t(
              'hyperfine · first command vs. second · seconds',
              'hyperfine · 첫 번째 명령과 두 번째 명령 · 초 단위',
            );
        el('origin').hidden = false;
      }
      if (origin === 'csv-ms') {
        scale.value = 'ms';
        scale.disabled = true;
      }
      el('save-csv').hidden = !metrics.paired;
      current = data;
      el('waiting').hidden = true;
      render(metrics);
      if (matchMedia('(max-width: 850px)').matches) {
        el('output').focus({ preventScroll: true });
        el('output').scrollIntoView({ block: 'start' });
      }
    } catch (error) {
      status(error.message);
      if (matchMedia('(max-width: 850px)').matches)
        el('error').scrollIntoView({ block: 'nearest' });
      timings.setAttribute('aria-invalid', 'true');
      timings.focus({ preventScroll: true });
    }
  }
  function load(text) {
    timings.value = text;
    scale.value = 'ms';
    paired.checked = true;
    prefill();
  }
  function replaceExample() {
    return (
      !timings.value.trim() ||
      timings.value.trim() === example ||
      confirm(
        t(
          'Replace your input with the map measurements?',
          '현재 입력한 값을 지도 실험값으로 바꿀까요?',
        ),
      )
    );
  }
  el('sample-load').addEventListener('click', () => {
    if (!replaceExample()) return;
    load(example);
    timings.focus({ preventScroll: true });
  });
  el('sample-run').addEventListener('click', () => {
    if (!replaceExample()) return;
    load(example);
    run();
  });
  el('reset').addEventListener('click', () => {
    load('');
    timings.focus({ preventScroll: true });
  });
  el('upload').addEventListener('click', () => el('file-chooser').click());
  el('file-chooser').addEventListener('change', async (e) => {
    const f = e.target.files[0];
    e.target.value = '';
    if (!f) return;
    const key = ++pending;
    if (f.size > maxChars) {
      status(t('Choose a file up to 1.5 MB.', '1.5MB 이하의 파일을 선택하세요.'));
      return;
    }
    try {
      const text = await f.text();
      if (key !== pending) return;
      load(text);
      timings.focus({ preventScroll: true });
    } catch {
      if (key === pending) status(t('Could not read this file.', '파일을 읽지 못했습니다.'));
    }
  });
  el('compare').addEventListener('click', run);
  timings.addEventListener('input', prefill);
  timings.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) {
      e.preventDefault();
      run();
    }
  });
  scale.addEventListener('change', resetOutput);
  paired.addEventListener('change', resetOutput);
  el('save-csv').addEventListener('click', () => {
    if (current && paired.checked && current.paired)
      download(csv(current.a, current.b), 'plum-bench.csv', 'text/csv;charset=utf-8');
  });
  window.addEventListener('pageshow', (e) => {
    if (!e.persisted) prefill();
  });
})();
