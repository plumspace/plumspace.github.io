// Regenerate the two downloadable examples from actual interactions.
// Pass a local copy of Plum Steps v1.1.0's plum-steps.mjs as the first argument.
import { chromium } from 'playwright';
import { resolve } from 'node:path';
import { pathToFileURL, fileURLToPath } from 'node:url';
import { writeFile } from 'node:fs/promises';
import assert from 'node:assert/strict';

export async function capture(root, helper) {
  const { createGuide } = await import(pathToFileURL(resolve(helper)).href);
  const browser = await chromium.launch();
  try {
    for (const lang of ['en', 'ko']) {
      const t = (en, ko) => (lang === 'ko' ? ko : en);
      const folder = resolve(root, t('.', 'ko'));
      const page = await browser.newPage({
        viewport: { width: 1280, height: 830 },
        locale: t('en-US', 'ko-KR'),
        reducedMotion: 'reduce',
      });
      await page.route('https://**', (route) => route.abort());
      const guide = createGuide({
        title: t('From a map to a benchmark table', '지도 실험으로 벤치마크 표 만들기'),
        lang,
      });
      const go = async (name) => {
        await page.goto(pathToFileURL(resolve(folder, name)).href);
        await page.evaluate(() => document.fonts.ready);
      };
      const step = async (selector, title, description) => {
        const target = page.locator(selector);
        await target.waitFor();
        await target.scrollIntoViewIfNeeded();
        await page.evaluate(() => document.fonts.ready);
        await guide.step(page, { target, title, description });
      };
      await go('index.html');
      await step(
        'button[data-kind="lines"]',
        t('Find the repeated work', '반복 작업 찾기'),
        t(
          'Every purple dot marks a vertex where the original code read the format. Choose After to see where the new version reads it.',
          '보라색 점은 기존 코드가 형식을 읽은 꼭짓점입니다. 변경 후를 누르면 새 코드가 형식을 읽는 위치를 볼 수 있습니다.',
        ),
      );
      await page.click('button[data-kind="lines"]');
      await step(
        '.lead .primary',
        t('Open the map study', '지도 연구 열기'),
        t(
          'The same map needs only 59 format reads. Open the study to see how that affected the time to rebuild the lines.',
          '같은 지도에서 형식 해석은 59번으로 줄었습니다. 실험 결과를 열어 선을 다시 그리는 시간이 어떻게 달라졌는지 보세요.',
        ),
      );
      await page.click('.lead .primary');
      await page.waitForSelector('#results:not([hidden])');
      assert.equal(await page.textContent('#delta'), '−43.8%');
      await page.locator('.report').evaluate((e) => e.scrollIntoView({ block: 'start' }));
      await step(
        '#case',
        t('Check the control', '대조 조건 살펴보기'),
        t(
          'The median fell by 43.8% for 59 lines. Pick Empty list to see a workload where the same change costs a little more.',
          '선 59개를 처리하는 시간의 중앙값이 43.8% 줄었습니다. 빈 목록을 선택하면 같은 코드가 조금 더 느렸던 조건이 보입니다.',
        ),
      );
      await page.selectOption('#case', 'empty');
      assert.equal(await page.textContent('#delta'), '+2.0%');
      await step(
        '#medians',
        t('Look at the time unit', '시간 단위 확인하기'),
        t(
          'Empty input took 2% longer. These times are in microseconds. A large-looking percentage may describe a tiny difference.',
          '빈 입력은 2% 더 걸렸습니다. 이때 단위는 마이크로초입니다. 비율만 보면 실제 시간 차이를 놓치기 쉽습니다.',
        ),
      );
      await page.selectOption('#case', 'rebuild');
      await page.locator('#save-csv').evaluate((e) => e.scrollIntoView({ block: 'center' }));
      await step(
        '#save-csv',
        t('Save the original pairs', '원본 측정 쌍 저장하기'),
        t(
          'Switch back to the USA map. Save CSV gives you its 24 pairs in milliseconds. The comparison tool also has these values built in.',
          '미국 지도로 돌아와 CSV 저장을 누르면 24쌍이 밀리초 단위로 저장됩니다. 성능 비교 도구에도 같은 예제가 들어 있습니다.',
        ),
      );
      const fileWait = page.waitForEvent('download');
      await page.click('#save-csv');
      const download = await fileWait;
      await go('compare/index.html');
      await page.locator('#timings').evaluate((e) => e.scrollIntoView({ block: 'center' }));
      await step(
        '#upload',
        t('Load a CSV into Plum Bench', 'Plum Bench에서 CSV 열기'),
        t(
          'Choose Open a file to use the saved CSV. You can instead paste your own before and after columns or try the built-in map data.',
          '파일 열기로 저장한 CSV를 선택하세요. 직접 잰 전후 두 열을 붙여 넣거나 실험값 불러오기를 눌러도 됩니다.',
        ),
      );
      await page.setInputFiles('#file-chooser', await download.path());
      await page.waitForFunction(() =>
        document.querySelector('#timings').value.startsWith('base_ms'),
      );
      await step(
        '#compare',
        t('Compare the two versions', '두 버전 비교하기'),
        t(
          'Each row was measured as a matched pair, so leave the checkbox on. For two independent runs, uncheck it before comparing.',
          '이 예제는 조건을 맞춰 한 쌍씩 측정했습니다. 체크를 유지하고 비교하기를 누르세요. 별도로 잰 두 집단이라면 체크를 해제합니다.',
        ),
      );
      await page.click('#compare');
      assert.equal(await page.textContent('#delta'), '−43.8%');
      await page.locator('#results').evaluate((e) => e.scrollIntoView({ block: 'center' }));
      await step(
        '#copy-md',
        t('Take the table to a pull request', 'PR에 쓸 표 복사하기'),
        t(
          'Copy Markdown includes the sample size, median, median absolute deviation and faster pairs. Save chart gives you an SVG. Add the workload, environment and limitations to your report.',
          '마크다운 표에 표본 수와 중앙값, 중앙절대편차, 더 빠른 쌍의 수가 담깁니다. 그래프는 SVG로 저장됩니다. PR에는 입력 조건과 실행 환경, 한계도 함께 적어 주세요.',
        ),
      );
      await writeFile(resolve(folder, 'guide.html'), guide.html().replace(/[ \t]+$/gm, ''));
      await go('guide.html');
      await page.waitForSelector('#pin');
      console.log(lang, await page.textContent('#count'));
      await page.close();
    }
  } finally {
    await browser.close();
  }
}
if (process.argv[1] && fileURLToPath(import.meta.url) === resolve(process.argv[1])) {
  await capture(fileURLToPath(new URL('../', import.meta.url)), process.argv[2]);
}
