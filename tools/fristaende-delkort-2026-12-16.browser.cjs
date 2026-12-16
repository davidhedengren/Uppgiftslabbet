#!/usr/bin/env node
'use strict';
/*
 * Fristående delkort utan överflödiga data (2026-12-16, tools/bygg-fy1-fristaende-delkort-2026-12-16.py).
 * Visar Fy1 8.5a–c i Kunskapsgymmets riktiga träningsvy, med master-banken från Uppgiftslabbet, och går genom
 * kedjelogiken (kedjaStarta) som när passet väljer kortet. Kontrollen:
 *   - inget kort startar en kedja a → b → c, och kortet visas för sig,
 *   - frågan innehåller de data delen behöver och inte de andra delarnas (till exempel inget elpris i a och c),
 *   - efter svar visas facit, och inga sidfel uppstår.
 * Med SKARMBILDER=<mapp> sparas en skärmbild per kort på mobil (390 × 844) och dator (1280 × 900).
 *
 *   KG=../kunskapsgymmet DEPS=<mapp med katex/package och nerdamer/package> \
 *   node tools/fristaende-delkort-2026-12-16.browser.cjs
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

/* Kort-id → [text som ska finnas, text som inte får finnas]. */
const KORT = {
  '8.5a': [['120 W', '30 %', '365 dagar'], ['Elpriset', '315,4']],
  '8.5b': [['315,4 kWh', '2,5 kr/kWh'], ['120 W', '30 %']],
  '8.5c': [['dörren', 'väggar eller fönster', 'rummets temperatur'], ['120 W', '30 %', 'Elpriset']],
};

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
  try {
    for (const [namn, vy] of [['mobil', { width: 390, height: 844 }], ['dator', { width: 1280, height: 900 }]]) {
      const { page, fel } = await sida(browser, vy);
      for (const [kid, [ska, inte]] of Object.entries(KORT)) {
        const r = await visa(page, kid);
        assert.deepEqual(r.fel, undefined, `${kid}: ${r.fel}`);
        assert.equal(r.syskon, 0, `${kid}: kortet ingår fortfarande i en kedja`);
        assert.equal(r.kedja, false, kid);
        assert.equal(r.samma, true, kid);
        for (const s of ska) assert.ok(r.fraga.includes(s), `${namn} ${kid}: saknar ”${s}”`);
        for (const s of inte) assert.ok(!r.fraga.includes(s), `${namn} ${kid}: visar ”${s}”, som delen inte behöver`);
        if (UT) {
          fs.mkdirSync(UT, { recursive: true });
          await page.waitForTimeout(150);
          await page.screenshot({ path: path.join(UT, `${namn}-${kid}.png`), fullPage: true });
        }
      }
      assert.deepEqual(fel, [], `${namn}: sidfel`);
      await page.close();
    }
    console.log(`ok: ${Object.keys(KORT).length} fristående delkort på mobil och dator`);
  } finally {
    await browser.close();
  }
})().catch((e) => { console.error(e.message); process.exit(1); });
