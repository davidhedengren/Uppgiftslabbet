'use strict';

const assert = require('node:assert/strict');
const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({
    executablePath: process.env.CHROMIUM || '/usr/bin/chromium',
    args: ['--no-sandbox']
  });
  try {
    const page = await browser.newPage();
    await page.route('https://**', route => route.abort());
    await page.goto(process.env.REVIEW_URL || 'http://127.0.0.1:3000');
    await page.addScriptTag({ url: new URL('/uppgifter.js', page.url()).href });
    for (const width of [390, 1280]) {
      await page.setViewportSize({ width, height: 900 });
      const problems = await page.evaluate(() => {
        // En separat provbladsyta använder sidans stilmallar utan inloggningsdialogen.
        const frame = document.createElement('iframe');
        frame.style.cssText = 'width:100%;height:900px;visibility:visible';
        document.body.append(frame);
        const doc = frame.contentDocument;
        for (const style of document.head.querySelectorAll('style')) doc.head.append(style.cloneNode(true));
        doc.body.innerHTML = '<div class="lr-ark"><div class="lr-papper"></div></div>';
        const sheet = doc.querySelector('.lr-papper');
        const errors = [];
        for (const id of ['4.40', '4.50', '4.61', '4.130', '4.131', '4.157']) {
          state.blad = [BANK.find(q => q.id === id)];
          sheet.innerHTML = bladHTML({ facit: true, typ: 'ovning' });
          const body = sheet.querySelector('.pdf-uppgiftstext');
          const figure = body.querySelector('svg');
          if (!figure?.hasAttribute('viewBox') || !figure.getBoundingClientRect().width ||
              body.scrollWidth > body.clientWidth + 2) errors.push(id);
        }
        frame.remove();
        return errors;
      });
      assert.deepEqual(problems, [], 'Figurer ska rymmas i textkolumnen vid ' + width + ' px.');
    }
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
