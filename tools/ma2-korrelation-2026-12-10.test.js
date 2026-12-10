'use strict';
/* Ma2 korrelationskoefficient, påfyllnad 2026-12-10 (agent/MA2_KORRELATION_2026-12-10.md):
   32 kort 4.2262–4.2293 (omgång 42). Kontrollerar metadata, nivåer, facit, flerval, figurer, GeoGebra-bilder och varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const ROT = path.join(__dirname, '..');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(ROT, 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'korrelation_koefficient';
const nya = B.filter((q) => q.tillagd === 'ma2 korrelation 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const GG = ['4.2272', '4.2276', '4.2277', '4.2282', '4.2284', '4.2288', '4.2289', '4.2291', '4.2292', '4.2293'];

test('32 kort 4.2262–4.2293 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '4.' + (2262 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 4, q.id); assert.deepEqual(q.kurs, ['2b', '2c'], q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
  /* GeoGebra (och därmed miniräknare) bara där r räknas fram ur data. */
  assert.deepEqual(nya.filter((q) => q.geogebra).map((q) => q.id), GG);
  assert.deepEqual(nya.filter((q) => q.miniräknare).map((q) => q.id), GG);
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|[Mm]arkera|Endast svar|abc-formeln|interpol|extrapol|residual/;
  for (const q of nya) {
    const synlig = q.t.replace(/<svg[\s\S]*?<\/svg>/g, '') + q.s.replace(/<img[^>]*>/g, '') + q.ledtrad
      + (q.alternativ || []).map((a) => a.txt + ' ' + (a.kommentar || '')).join(' ');
    assert.doesNotMatch(synlig, FORBJUDET, q.id);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.equal((q.s.match(/<div/g) || []).length, (q.s.match(/<\/div>/g) || []).length, q.id + ': balanserade div');
    assert.doesNotMatch(q.s, /<p><\/p>/, q.id);
    assert.match(q.s, /facit-svar/, q.id);
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 20, q.id);
    assert.equal(q.kgInstruktion, undefined, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id);
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
});

test('figurer och GeoGebra-bilder', () => {
  assert.deepEqual(nya.filter((q) => /<svg/.test(q.t)).map((q) => q.id),
    ['4.2262', '4.2263', '4.2264', '4.2268', '4.2270', '4.2271', '4.2273', '4.2279', '4.2283', '4.2285', '4.2286']);
  for (const q of nya.filter((w) => /<svg/.test(w.t))) {
    const svg = q.t.match(/<svg[^>]*viewBox="0 0 ([\d.]+) ([\d.]+)"[\s\S]*?<\/svg>/);
    const [W, H] = [Number(svg[1]), Number(svg[2])];
    assert.match(svg[0], /aria-label="[^"]{20,}"/, q.id);
    for (const m of svg[0].matchAll(/<text x="(-?[\d.]+)" y="(-?[\d.]+)"[^>]*>([^<]*)</g)) {
      const [x, y, s] = [Number(m[1]), Number(m[2]), m[3]];
      const anc = (m[0].match(/text-anchor="(\w+)"/) || [, 'start'])[1];
      const w = 7.5 * s.length, xa = anc === 'end' ? x - w : anc === 'middle' ? x - w / 2 : x;
      assert.ok(xa >= 0 && xa + w <= W && y >= 10 && y <= H - 2, `${q.id}: ”${s}” utanför bilden`);
    }
  }
  const slug = { '4.2272': 'bulle', '4.2276': 'kalas', '4.2277': 'langd', '4.2282': 'bocker', '4.2284': 'fjader' };
  for (const [id, s] of Object.entries(slug)) {
    for (const del of ['data', 'regression', 'ekvation', 'r']) {
      const fil = `bilder/geogebra-kk-${s}-${del}.png`;
      assert.match(Q(id).s, new RegExp(fil.replace(/[.-]/g, '\\$&')), `${id} ${del}`);
      assert.ok(fs.existsSync(path.join(ROT, fil)), fil);
    }
  }
});

test('inga svar och inga frågetexter upprepar ett annat kort i området', () => {
  const omr = B.filter((q) => q.omr === OMR);
  const text = (t) => t.replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, '').trim();
  const nyckel = (v) => JSON.stringify(Array.isArray(v) ? v.map(Number) : Number.isFinite(Number(v)) ? Number(v) : v);
  for (const q of nya) {
    if (q.svarstyp !== 'alternativ') {
      const krock = omr.filter((w) => w.id !== q.id && w.svarstyp !== 'alternativ' && w.rättSvar != null && nyckel(w.rättSvar) === nyckel(q.rättSvar));
      assert.deepEqual(krock.map((w) => w.id), [], q.id);
    }
    assert.deepEqual(omr.filter((w) => w.id !== q.id && text(w.t) === text(q.t)).map((w) => w.id), [], q.id);
  }
});

const r = (xs, ys) => {
  const n = xs.length, mx = xs.reduce((a, b) => a + b) / n, my = ys.reduce((a, b) => a + b) / n;
  let sxy = 0, sxx = 0, syy = 0;
  xs.forEach((x, i) => { sxy += (x - mx) * (ys[i] - my); sxx += (x - mx) ** 2; syy += (ys[i] - my) ** 2; });
  return sxy / Math.sqrt(sxx * syy);
};
const nara = (a, b, e, id) => assert.ok(Math.abs(a - b) <= e, `${id}: ${a} ≠ ${b}`);
const tabellrad = (q, i) => [...q.t.matchAll(/<tr>([\s\S]*?)<\/tr>/g)][i][1].replace(/<[^>]+>/g, '|').split('|')
  .map((s) => s.trim()).filter((s) => /^-?[\d,]+$/.test(s)).map((s) => Number(s.replace(',', '.')));

test('svaren räknas om från tabellerna i uppgifterna', () => {
  const R = (id) => Q(id).rättSvar;
  const ratt = (id) => Q(id).alternativ.find((v) => v.ratt).txt;
  for (const id of ['4.2272', '4.2276', '4.2277', '4.2282']) {
    const q = Q(id);
    nara(R(id), r(tabellrad(q, 0), tabellrad(q, 1)), 0.0006, id);
  }
  const fj = Q('4.2284'), fx = tabellrad(fj, 0), fy = tabellrad(fj, 1);
  nara(R('4.2284')[0], r(fx, fy), 0.0006, '4.2284');
  nara(R('4.2284')[1], r(fx.filter((x) => x !== 5), fy.filter((_, i) => fx[i] !== 5)), 0.0006, '4.2284');
  const ki = Q('4.2288'), kx = tabellrad(ki, 0);
  nara(R('4.2288')[0], r(kx, tabellrad(ki, 1)), 0.0006, '4.2288'); nara(R('4.2288')[1], r(kx, tabellrad(ki, 2)), 0.0006, '4.2288');
  nara(R('4.2289')[0], r([1, 2, 3, 4, 5], [8, 6, 5, 3, 2]), 0.0006, '4.2289');
  nara(R('4.2289')[1], r([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [8, 6, 5, 3, 2, 14, 12, 11, 9, 8]), 0.0006, '4.2289');
  assert.ok(R('4.2289')[0] < 0 && R('4.2289')[1] > 0);
  const vx = tabellrad(Q('4.2291'), 0), vy = tabellrad(Q('4.2291'), 1);
  nara(R('4.2291')[0], r(vx, vy), 0.0006, '4.2291'); nara(R('4.2291')[1], r(vx.slice(0, 6), vy.slice(0, 6)), 0.0006, '4.2291');
  assert.deepEqual(R('4.2290'), [10, 5]); assert.equal(r([1, 3, 5, 7], [4, 10, 16, 22]), 1);
  assert.deepEqual(R('4.2292'), [11, 1]); nara(r([1, 2, 3, 4, 5], [3, 5, 7, 9, 11]), 1, 1e-12, '4.2292'); nara(r([1, 2, 3, 4, 5], [3, 5, 7, 9, 1]), 0, 1e-12, '4.2292');
  const gx = tabellrad(Q('4.2293'), 0), gy = tabellrad(Q('4.2293'), 1);
  const utan = gx.map((_, i) => r(gx.filter((__, j) => j !== i), gy.filter((__, j) => j !== i)));
  const bast = utan.indexOf(Math.max(...utan));
  assert.deepEqual([gx[bast], Number(utan[bast].toFixed(3))], R('4.2293'));
  assert.equal(R('4.2265'), 1); assert.equal(R('4.2274'), 0.8);
  assert.equal(ratt('4.2266'), '\\(r=-0{,}08\\)'); assert.equal(ratt('4.2268'), 'Diagram B'); assert.equal(ratt('4.2273'), 'Diagram B');
  assert.equal(ratt('4.2286'), 'Diagram A');
  for (const id of ['4.2284', '4.2288', '4.2289', '4.2290', '4.2291', '4.2292', '4.2293']) assert.equal(Q(id).svarsstruktur, 'ordnad', id);
});
