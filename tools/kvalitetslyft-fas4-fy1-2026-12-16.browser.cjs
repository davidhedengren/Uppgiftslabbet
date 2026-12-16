#!/usr/bin/env node
'use strict';
/*
 * Kvalitetslyftet fas 4 (2026-12-16): visar de 94 spelbara Fy1-korten med ny återkoppling i Kunskapsgymmets riktiga
 * flervalsvy, med master-banken från Uppgiftslabbet. För varje kort markeras alla felaktiga alternativ,
 * eleven trycker Kontrollera och öppnar facit. Kontrollen:
 *   - varje markerat fel alternativ visar sin egen kommentar (samma text som i banken, inte generisk),
 *   - det rätta alternativet visar sin kommentar,
 *   - facit visas, och inga sidfel uppstår.
 * Dessutom väljs varje alternativ för sig (överlämningen KVALITETSLYFT_ATERKOPPLING_UTAN_AI.md): före
 * rättningen syns ingen kommentar, och efter rättningen syns bara kommentarer för valda och rätta alternativ.
 * Även poängen kontrolleras för varje enskilt val.
 * Med SKARMBILDER=<mapp> sparas en skärmbild per kort på mobil (390 × 844) och dator (1280 × 900). Den visar det
 * sista enskilda felvalet tillsammans med det rätta svarets kommentar (facit är då stängt).
 *
 *   KG=../kunskapsgymmet DEPS=<mapp med katex/package och nerdamer/package> \
 *   node tools/kvalitetslyft-fas4-fy1-2026-12-16.browser.cjs
 *
 * Andra banker (fas 4 i Ma1 och följande): KURS=ma1 BANKFIL=uppgifterma1.js KORT=2.653,2.656,… (kortlistan finns i
 * bankens regressionstest, till exempel tools/kvalitetslyft-fas4-ma1-2026-12-16.test.js).
 */
const fs = require('fs');
const path = require('path');
const assert = require('node:assert/strict');
const { chromium } = require('playwright');

const ROT = path.resolve(__dirname, '..');
const KG = path.resolve(process.env.KG || path.join(ROT, '..', 'kunskapsgymmet'));
const DEPS = path.resolve(process.env.DEPS || '');
const UT = process.env.SKARMBILDER ? path.resolve(process.env.SKARMBILDER) : null;
const KURS = process.env.KURS || 'fy1';
const BANKFIL = process.env.BANKFIL || 'uppgifter.js';
const BANK = path.join(ROT, BANKFIL);
const KORT = process.env.KORT ? process.env.KORT.split(',') : ['8.5c', '8.37c', '8.46b', '8.54a', '8.54d', '8.93d', '8.95c', '8.96b', '8.96c', '8.98d', '8.99c',
  '8.126a', '8.126b', '8.126c', '8.162c', '8.164c', '8.8d', '8.76b', '8.76c', '8.82c',
  '9.21c', '9.33a', '9.33b', '9.33c', '9.36b', '9.36c', '9.40a', '9.40c', '9.59b', '9.64a', '9.65c', '9.67b', '9.67c',
  /* Andra omgången (kärnfysik). 8.2a och 9.55a visas inte som delkort i Kunskapsgymmet och provas inte här. */
  '9.10a', '9.76b', '9.110a', '9.111a', '9.119a', '9.49b', '9.111c', '9.69c', '9.73c', '9.8a', '9.26b', 'KG-FY1-BP-04b',
  '9.72c', '9.47a', '9.47b', '9.47c', '9.47d', '9.1c', '9.11c', '9.43a', '9.79c', '9.80c', '9.83c', '9.2c', '9.7a', '9.7b',
  '9.7c', '9.283', '9.15c', '9.89b', '9.91c', '9.95c', '9.16c', '9.24c', '9.3c', '9.12c', '9.28c', '9.56b', '9.56c', '9.92c',
  /* Tredje omgången (övriga generiska kommentarer). */
  '8.21a', '8.23a', '8.24a', '8.57a', '8.74a', '8.159b', '8.67c', '8.144b', '8.150c', '8.151a', '8.151b', '8.814',
  '7.11', '7.125', '7.126', '7.128', '2.345', '4.469', '4.1052', '5.725', '9.548'];
const GENERISK = /^(Pröva sambandet för de givna villkoren|(Se|Jämför med) förklaringen i facit|Det är tvärtom|Rätt|Detta stämmer|Kontrollera laddningarnas tecken|Följ potentialskillnaden och använd de givna värdena)\.?$/;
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
      const full = fil === BANKFIL ? BANK : path.join(KG, fil);
      if (fs.existsSync(full)) return r.fulfill({ path: full, contentType: typer[path.extname(full)] || 'application/octet-stream' });
      return r.fulfill({ status: 404, body: '' });
    }
    return r.abort();
  });
  await page.addInitScript(() => localStorage.setItem('kunskapsgymmet-beta-info', '2'));
  await page.goto('http://kg.lokal/');
  await page.waitForFunction(() => typeof selectCourse === 'function' && typeof nerdamer === 'function', null, { timeout: 60000 });
  await page.evaluate(async (kurs) => {
    session = null; syncOwner = null; arLarare = false; cheer = () => {};
    finishAttempt = (r) => { state.answered = true; window.resultat = r; };
    await selectCourse(kurs, { record: false, render: false });
  }, KURS);
  return { page, fel };
}

async function provaKort(page, kid) {
  return page.evaluate((kid) => {
    const hel = state.data.bank.find((x) => x.id === kid);
    const q = hel || state.data.bank.find((x) => x.id === kid.replace(/[a-z]$/, ''));
    const c = hel || expandGameTask(q).find((x) => x.id === kid);
    if (!c) return { fel: ['kortet saknas'] };
    state.kedja = null;
    Object.assign(state, { currentTask: c, answered: false, solutionShown: false, partResults: [], partIndex: 0, aktivRuta: 0, altValda: new Set(), samladKomplettering: false, hintVisible: false });
    renderTraining();
    const lista = altLista(c);
    lista.forEach((a, i) => { if (!a.ratt) vaxlaAlt(i); });
    kollaAlt();
    showSolution();
    const ren = (s) => { const d = document.createElement('div'); d.innerHTML = s; return d.textContent.replace(/\s+/g, ' ').trim(); };
    const ut = { fel: [], kommentarer: [] };
    lista.forEach((a, i) => {
      const el = document.getElementById('altkom-' + i);
      const syns = el && !el.hidden;
      const text = syns ? el.textContent.replace(/\s+/g, ' ').trim() : '';
      if (!syns) ut.fel.push(`kommentaren syns inte: ${a.txt}`);
      else if (text !== ren(a.kommentar) && !el.querySelector('.katex')) ut.fel.push(`fel kommentar visas: ${a.txt}`);
      ut.kommentarer.push({ ratt: !!a.ratt, txt: ren(a.txt), kommentar: ren(a.kommentar) });
    });
    if (!document.querySelector('#solution-holder')?.textContent.trim()) ut.fel.push('facit visas inte');
    return ut;
  }, kid);
}

async function provaEnskilda(page, kid) {
  return page.evaluate((kid) => {
    const hel = state.data.bank.find((x) => x.id === kid);
    const q = hel || state.data.bank.find((x) => x.id === kid.replace(/[a-z]$/, ''));
    const c = hel || expandGameTask(q).find((x) => x.id === kid);
    if (!c) return ['kortet saknas'];
    const fel = [];
    const lista = altLista(c);
    const synliga = () => lista.map((a, i) => i).filter((i) => { const el = document.getElementById('altkom-' + i); return el && !el.hidden; });
    // Rätt först så att enskilda felval fortfarande visas i skärmbilderna.
    const val = lista.map((a, i) => i).sort((i, j) => Number(!!lista[j].ratt) - Number(!!lista[i].ratt));
    val.forEach((valt) => {
      const a = lista[valt];
      state.kedja = null;
      Object.assign(state, { currentTask: c, answered: false, solutionShown: false, partResults: [], partIndex: 0, aktivRuta: 0, altValda: new Set(), samladKomplettering: false, hintVisible: false });
      renderTraining();
      if (synliga().length) fel.push(`kommentar syns före rättningen: ${a.txt}`);
      vaxlaAlt(valt);
      window.resultat = null;
      kollaAlt();
      const antal = lista.filter(b => b.ratt).length;
      if (!Array.isArray(window.resultat) || window.resultat.length !== antal ||
          window.resultat.filter(Boolean).length !== Number(!!a.ratt)) fel.push(`fel poäng för ${a.txt}`);
      const vant = lista.map((b, i) => i).filter((i) => i === valt || lista[i].ratt);
      if (JSON.stringify(synliga()) !== JSON.stringify(vant)) fel.push(`fel kommentarer syns vid valet ”${a.txt}”: ${synliga().join(',')}`);
    });
    return fel;
  }, kid);
}

(async () => {
  const browser = await chromium.launch({executablePath: process.env.CHROMIUM || undefined});
  const vyer = [['mobil', { width: 390, height: 844 }], ['dator', { width: 1280, height: 900 }]];
  try {
    for (const [namn, vy] of vyer) {
      const { page, fel } = await sida(browser, vy);
      for (const kid of KORT) {
        const res = await provaKort(page, kid);
        assert.deepEqual(res.fel, [], `${namn} ${kid}: ${res.fel.join('; ')}`);
        for (const k of res.kommentarer) assert.doesNotMatch(k.kommentar, GENERISK, `${kid}: ${k.txt}`);
        assert.ok(res.kommentarer.some((k) => !k.ratt), kid);
        const enskilda = await provaEnskilda(page, kid);
        assert.deepEqual(enskilda, [], `${namn} ${kid}: ${enskilda.join('; ')}`);
        if (UT) {
          fs.mkdirSync(UT, { recursive: true });
          await page.waitForTimeout(150);
          await page.screenshot({ path: path.join(UT, `${namn}-${kid}.png`), fullPage: true });
        }
      }
      assert.deepEqual(fel, [], `${namn}: sidfel`);
      await page.close();
    }
    console.log(`ok: ${KORT.length} kort på mobil och dator`);
  } finally {
    await browser.close();
  }
})().catch((e) => { console.error(e.message); process.exit(1); });
