#!/usr/bin/env node
'use strict';
/*
 * Enskilda fristående delkort i Fy1 (2026-12-16, tools/bygg-fy1-fristaende-del-2026-12-16.py och
 * granskning/2026-12-16/kg-fristaende-del.patch i Kunskapsgymmets index.html). Körs när båda ändringarna är
 * inlagda; före dess stoppar den på första kortet (”i kedja”). För varje flaggad del (spelDelar[].kgFristaende):
 *   - kortet ingår inte i någon kedja och visar inte inledningens data (9.56c: inte 20 GBq och 09:00),
 *   - de andra delarna bildar fortfarande kedjan, utan den flaggade delen,
 *   - inga sidfel på mobil (390 × 844) och dator (1280 × 900).
 *
 *   KG=../kunskapsgymmet DEPS=<mapp med katex/package och nerdamer/package> \
 *   node tools/fristaende-del-2026-12-16.browser.cjs
 */
const fs = require('fs');
const path = require('path');
const assert = require('node:assert/strict');
const { chromium } = require('playwright');

const ROT = path.resolve(__dirname, '..');
const KG = path.resolve(process.env.KG || path.join(ROT, '..', 'kunskapsgymmet'));
const DEPS = path.resolve(process.env.DEPS || '');
const UT = process.env.SKARMBILDER ? path.resolve(process.env.SKARMBILDER) : null;
const typer = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.png': 'image/png', '.svg': 'image/svg+xml', '.json': 'application/json', '.woff2': 'font/woff2' };

async function sida(browser, viewport) {
  const mobil = viewport.width < 600;
  const page = await browser.newPage({ viewport, isMobile: mobil, hasTouch: mobil, deviceScaleFactor: 2 });
  const fel = [];
  page.on('pageerror', (e) => fel.push(e.message));
  await page.route('**/*', (r) => {
    const u = new URL(r.request().url());
    if (u.hostname.endsWith('supabase.co')) return r.abort();
    if (u.hostname === 'fonts.googleapis.com' || u.hostname === 'fonts.gstatic.com') return r.fulfill({ body: '' });
    const m = u.hostname === 'cdn.jsdelivr.net' && u.pathname.match(/^\/npm\/(katex|nerdamer)@[^/]+\/(.+)$/);
    if (m) return r.fulfill({ path: path.join(DEPS, m[1], 'package', m[2]) });
    if (u.hostname === 'kg.lokal') {
      const fil = u.pathname === '/' ? 'index.html' : decodeURIComponent(u.pathname.slice(1));
      const full = fil === 'uppgifter.js' ? path.join(ROT, 'uppgifter.js') : path.join(KG, fil);
      if (fs.existsSync(full)) return r.fulfill({ path: full, contentType: typer[path.extname(full)] || 'application/octet-stream' });
      return r.fulfill({ status: 404, body: '' });
    }
    return r.abort();
  });
  await page.addInitScript(() => localStorage.setItem('kunskapsgymmet-beta-info', '2'));
  await page.goto('http://kg.lokal/');
  await page.waitForFunction(() => typeof selectCourse === 'function' && typeof nerdamer === 'function', null, { timeout: 60000 });
  await page.evaluate(async () => {
    session = null; syncOwner = null; arLarare = false; cheer = () => {};
    finishAttempt = (r) => { state.answered = true; window.resultat = r; };
    await selectCourse('fy1', { record: false, render: false });
  });
  return { page, fel };
}

async function visa(page, kid) {
  return page.evaluate((kid) => {
    const q = state.data.bank.find((x) => x.id === kid.replace(/[a-z]$/, ''));
    const c = expandGameTask(q).find((x) => x.id === kid);
    if (!c) return { fel: ['kortet saknas'] };
    const syskon = kedjaSyskon(c).length;
    const vald = kedjaStarta(c);
    Object.assign(state, { currentTask: vald, answered: false, solutionShown: false, partResults: [], partIndex: 0, aktivRuta: 0, altValda: new Set(), samladKomplettering: false, hintVisible: false });
    renderTraining();
    // Synlig text på sidan (innerText tar inte med dolda element som facit före svar).
    const fraga = document.body.innerText.replace(/\s+/g, ' ');
    return { syskon, kedja: !!state.kedja, samma: vald.id === kid, fraga };
  }, kid);
}

(async () => {
  const browser = await chromium.launch();
  const LISTA = '8.8d 8.32b 8.54d 8.60c 8.69c 8.93d 8.95c 8.105d 8.139c 8.162c 8.164c 8.168b 9.1c 9.15c 9.26b 9.49b 9.56c 9.67b 9.72c 9.91c 9.92c 9.111c KG-FY1-BP-04b'.split(' ');
  try {
    for (const [namn, vy] of [['mobil', { width: 390, height: 844 }], ['dator', { width: 1280, height: 900 }]]) {
      const { page, fel } = await sida(browser, vy);
      for (const kid of LISTA) {
        const r = await visa(page, kid);
        assert.deepEqual(r.fel, undefined, `${kid}: ${r.fel}`);
        assert.equal(r.syskon, 0, `${kid}: i kedja`);
        const info = await page.evaluate((kid) => {
          const q = state.data.bank.find((x) => x.id === kid.replace(/[a-z]$/, ''));
          const intro = q.spelIntro.replace(/<svg[\s\S]*?<\/svg>/g,'').replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').trim().slice(0,45);
          const kort = expandGameTask(q); const forsta = kort.find(x=>x.id!==kid);
          const kedja = kedjaSyskon(forsta).map(x=>x.id);
          return { intro, kedja, forsta: forsta.id, n: kort.length, harSvg: !!document.querySelector('#app svg, main svg') };
        }, kid);
        if (kid==='9.56c') { assert.ok(!r.fraga.includes('20 GBq') && !r.fraga.includes('09:00'), '9.56c data'); info.intro='@@@'; }
        assert.ok(!r.fraga.includes(info.intro), `${namn} ${kid}: visar inledningen ”${info.intro}”`);
        assert.ok(!info.kedja.includes(kid), `${kid}: med i syskonens kedja`);
        if (info.n >= 3) assert.equal(info.kedja.length, info.n - 1, `${kid}: kedjan ${info.kedja}`);
        else assert.equal(info.kedja.length, 0);
        if (namn === 'mobil') console.log(kid, '| kedja kvar:', info.kedja.join(',') || '(ingen)');
        if (UT && ['8.139c','9.56c','8.93d','9.26b'].includes(kid)) {
          fs.mkdirSync(UT, { recursive: true });
          await page.waitForTimeout(150);
          await page.screenshot({ path: path.join(UT, `${namn}-${kid}.png`), fullPage: true });
        }
      }
      assert.deepEqual(fel, [], `${namn}: sidfel`);
      await page.close();
    }
    console.log('ok');
  } finally { await browser.close(); }
})().catch((e) => { console.error(e.message); process.exit(1); });
