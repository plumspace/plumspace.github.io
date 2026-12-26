/* All durations passed into this module use one unit, milliseconds. */
(() => {
  'use strict';

  const limit = 20000;
  const maxChars = 1500000;
  const units = { ns: 0.000001, µs: 0.001, ms: 1, s: 1000 };
  const names = ['ns', 'µs', 'ms', 's'];
  const lang = () => typeof document !== 'undefined' && document.documentElement.lang === 'ko';
  const t = (en, ko) => (lang() ? ko : en);
  const mid = (sorted) => {
    const i = Math.floor(sorted.length / 2);
    return sorted.length % 2 ? sorted[i] : (sorted[i - 1] + sorted[i]) / 2;
  };

  function stats(values) {
    const sorted = values.slice().sort((a, b) => a - b);
    const med = mid(sorted);
    const mad = mid(sorted.map((x) => Math.abs(x - med)).sort((a, b) => a - b));
    return { sorted, med, mad, min: sorted[0], max: sorted.at(-1), n: values.length };
  }

  function check(values) {
    if (!Array.isArray(values) || values.length < 2 || values.length > limit)
      throw new Error(
        t(
          'Use 2 to 20,000 times per version.',
          '버전별 측정값을 2개 이상 20,000개 이하로 넣어 주세요.',
        ),
      );
    if (
      !values.every((v) => typeof v === 'number' && Number.isFinite(v) && v >= 1e-12 && v <= 1e15)
    )
      throw new Error(
        t(
          'Each time must be positive and finite, from 10⁻¹² to 10¹⁵ ms.',
          '시간은 10⁻¹²~10¹⁵ms 범위의 양수여야 합니다.',
        ),
      );
  }

  function analyze(a, b, paired = true) {
    check(a);
    check(b);
    if (paired && a.length !== b.length)
      throw new Error(
        t('Both columns need the same number of pairs.', '전후 열의 측정값 개수를 맞춰 주세요.'),
      );
    const base = stats(a),
      patch = stats(b);
    const scale = Math.max(base.med, patch.med);
    const unit = names[scale < 0.001 ? 0 : scale < 0.1 ? 1 : scale >= 1000 ? 3 : 2];
    return {
      base,
      patch,
      paired,
      unit,
      change: ((patch.med - base.med) / base.med) * 100,
      ratio: base.med / patch.med,
      wins: paired ? b.filter((x, i) => x < a[i]).length : null,
      ties: paired ? b.filter((x, i) => x === a[i]).length : null,
    };
  }

  function fmt(ms, unit) {
    const val = ms / units[unit];
    if (!val) return '0';
    return val < 0.001 || val >= 1e6
      ? val.toExponential(3)
      : val.toFixed(val < 0.01 ? 6 : val < 1 ? 4 : val >= 1000 ? 1 : 2);
  }
  function pct(change) {
    if (change === 0) return '0%';
    const abs = Math.abs(change);
    const sign = change > 0 ? '+' : '−';
    if (abs < 0.05) return sign + '<0.05%';
    if (change < -99.95) return '>99.95% ' + t('less', '단축');
    return sign + (abs >= 100000 ? abs.toExponential(2) : abs.toFixed(1)) + '%';
  }

  function parseNum(token, row) {
    if (!/^[+]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[+-]?\d+)?$/i.test(token.trim())) {
      throw new Error(
        t(
          'Expected a positive number on line ' +
            row +
            '. Use a dot for decimals and omit thousands separators.',
          row + '행에 양수를 입력하세요. 소수점은 점을 쓰고 천 단위 쉼표는 빼 주세요.',
        ),
      );
    }
    return Number(token);
  }

  function parse(text, unit = 'ms') {
    if (!names.includes(unit)) throw new Error(t('Choose a unit.', '단위를 골라 주세요.'));
    if (text.length > maxChars)
      throw new Error(t('Keep the input under 1.5 MB.', '입력은 1.5MB 이하여야 합니다.'));
    text = text.replace(/^\uFEFF/, '').trim();
    if (!text)
      throw new Error(
        t(
          'Paste two columns of timings or choose a file.',
          '전후 측정값 두 열을 붙여 넣거나 파일을 선택하세요.',
        ),
      );
    if (text[0] === '{') {
      let obj;
      try {
        obj = JSON.parse(text);
      } catch {
        throw new Error(t('Check the JSON syntax.', 'JSON 형식을 확인하세요.'));
      }
      if (
        !Array.isArray(obj.results) ||
        obj.results.length !== 2 ||
        !obj.results.every(
          (x) => Array.isArray(x?.times) && x.times.every((v) => typeof v === 'number'),
        )
      ) {
        throw new Error(
          t(
            'Use hyperfine JSON with exactly two results, each with a times array.',
            'times 배열이 있는 결과 두 개가 담긴 hyperfine JSON을 넣어 주세요.',
          ),
        );
      }
      const [a, b] = obj.results.map((r) => r.times.map((v) => v * 1000));
      check(a);
      check(b);
      return { a, b, paired: false, origin: 'hyperfine' };
    }
    const a = [],
      b = [];
    const lines = text.split(/\r\n?|\n/);
    let header = false;
    for (const [i, line] of lines.entries()) {
      if (!line.trim()) continue;
      const tokens = line.trim().split(/[,;\t]/);
      const fields = (tokens.length === 1 ? line.trim().split(/\s+/) : tokens).map((s) =>
        s.trim().replace(/^"([^"]*)"$/, '$1'),
      );
      if (
        !i &&
        fields.length === 2 &&
        /^(before|base|old|baseline|변경 전|전)(?:_ms)?$/i.test(fields[0]) &&
        /^(after|patch|new|candidate|변경 후|후)(?:_ms)?$/i.test(fields[1])
      ) {
        header = fields.every((x) => /_ms$/i.test(x));
        if (!header && fields.some((x) => /_ms$/i.test(x)))
          throw new Error(
            t('Use the same units for both columns.', '두 열의 시간 단위를 맞춰 주세요.'),
          );
        continue;
      }
      if (fields.length !== 2)
        throw new Error(
          t(
            'Line ' + (i + 1) + ' needs two numbers. Separate them with a comma, tab or space.',
            i + 1 + '행에 두 숫자를 쉼표, 탭 또는 공백으로 구분해 주세요.',
          ),
        );
      const factor = header ? 1 : units[unit];
      a.push(parseNum(fields[0], i + 1) * factor);
      b.push(parseNum(fields[1], i + 1) * factor);
    }
    check(a);
    check(b);
    return { a, b, paired: true, origin: header ? 'csv-ms' : 'text' };
  }

  function csv(a, b) {
    return ['base_ms,patch_ms', ...a.map((x, i) => x + ',' + b[i])].join('\n') + '\n';
  }

  function markdown(metrics) {
    const { base, patch, unit, change, paired, wins, ties } = metrics;
    const row = (name, item) =>
      '| ' +
      name +
      ' | ' +
      item.n +
      ' | ' +
      fmt(item.med, unit) +
      ' | ' +
      fmt(item.mad, unit) +
      ' |';
    const lines = [
      t(
        '| Version | Samples | Median (' + unit + ') | MAD (' + unit + ') |',
        '| 버전 | 표본 수 | 중앙값 (' + unit + ') | MAD (' + unit + ') |',
      ),
      '| --- | ---: | ---: | ---: |',
      row(t('Before', '변경 전'), base),
      row(t('After', '변경 후'), patch),
      '',
      t('Median elapsed time changed by ', '걸린 시간 중앙값 변화 ') + pct(change) + '.',
    ];
    if (paired)
      lines.push(
        t(
          'After was faster in ' + wins + ' of ' + base.n + ' pairs (' + ties + ' ties).',
          base.n + '쌍 중 ' + wins + '쌍이 빨라졌고 ' + ties + '쌍이 같았습니다.',
        ),
      );
    else
      lines.push(
        t(
          'The two sets of samples were compared independently.',
          '두 표본 집단을 독립적으로 비교했습니다.',
        ),
      );
    lines.push(t('MAD is the median absolute deviation.', 'MAD는 중앙절대편차입니다.'));
    return lines.join('\n');
  }

  globalThis.Plum = { analyze, fmt, pct, parse, csv, markdown, units, t, maxChars };
})();
