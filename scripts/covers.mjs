// Render the two link previews with the same drawing and type as the live home.
import { chromium } from 'playwright';
import { fileURLToPath } from 'node:url';

const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: 1200, height: 630 }, bypassCSP: true });
  for (const [lang, dir] of [
    ['en', ''],
    ['ko', 'ko/'],
  ]) {
    await page.goto(new URL('../' + dir + 'index.html', import.meta.url).href);
    await page.evaluate(() => {
      const ko = document.documentElement.lang === 'ko';
      document.querySelector('header nav').textContent = ko
        ? '오픈소스 연구 노트'
        : 'Open-source field notes';
      document.querySelector('.switch').textContent = 'plumspace.github.io';
      document.querySelector('.lead .primary').textContent = '7.93 ms → 4.45 ms';
      document.querySelector('.eyebrow').textContent = 'ezdxf  /  #1584';
      document.querySelector('.deck').textContent = ko
        ? '지도 한 장에 쓰인 좌표 형식 해석을 5,650회에서 59회로 줄였습니다.'
        : 'One map, 59 polylines. A closer look at the cost of reading a vertex format.';
    });
    await page.addStyleTag({
      content:
        '.shell{width:90%}header{height:104px}.brand{font-size:50px}.brand img{width:40px}header nav,.switch{font-size:20px}.feature{padding:42px 0 0;grid-template-columns:44% 53%}.lead h1{font-size:66px;margin:24px 0 14px}:lang(ko) .lead h1{font-size:58px}.lead .primary{border:0;font-size:25px;margin-top:16px}.eyebrow{font-size:18px}.deck,:lang(ko) .deck{font-size:21px}figcaption,#tools,#notes,footer{display:none}',
    });
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({
      path: fileURLToPath(new URL('../assets/cover-' + lang + '.png', import.meta.url)),
    });
  }
} finally {
  await browser.close();
}
