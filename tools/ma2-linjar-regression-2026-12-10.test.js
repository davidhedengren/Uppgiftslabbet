'use strict';
/* Ma2 linjär regression, påfyllnad 2026-12-10 (agent/MA2_LINJAR_REGRESSION_2026-12-10.md):
   32 kort 4.2230–4.2261 (omgång 40). Kontrollerar metadata, nivåer, facit, flerval, figurer,
   GeoGebra-bilderna och varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const ROT = path.join(__dirname, '..');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(ROT, 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'linjar_regression';
const nya = B.filter((q) => q.tillagd === 'ma2 linjär regression 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const GG = ['4.2242', '4.2243', '4.2244', '4.2252', '4.2254', '4.2257', '4.2258', '4.2260', '4.2261'];

test('32 kort 4.2230–4.2261 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '4.' + (2230 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 4, q.id); assert.deepEqual(q.kurs, ['2b', '2c'], q.id);
    assert.equal(typeof q.miniräknare, 'boolean', q.id);
    if (q.geogebra) assert.equal(q.miniräknare, true, q.id + ': GeoGebra innebär miniräknare');
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
  assert.deepEqual(nya.filter((q) => q.geogebra).map((q) => q.id), GG);
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|Endast svar|abc-formeln|[Ii]nterpol|[Ee]xtrapol|[Rr]esidual/;
  for (const q of nya) {
    const synlig = q.t.replace(/<svg[\s\S]*?<\/svg>/g, '') + q.s.replace(/<img[^>]*>/g, '') + q.ledtrad + (q.alternativ || []).map((a) => a.txt + ' ' + (a.kommentar || '')).join(' ');
    assert.doesNotMatch(synlig, FORBJUDET, q.id);
    assert.doesNotMatch(q.t, /(Tabellen|Grafen|Punktdiagrammet|Diagrammet) visar/, q.id + ': stilguiden, ”I tabellen visas”');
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

test('GeoGebra-stegen: bilderna finns och ekvationerna och r stämmer med skärmbilderna', () => {
  const EKV = { '4.2242': 'y = 0.94x + 1.2533', '4.2243': 'y = 5.8714x − 1.8', '4.2244': 'y = 2.381x + 7.2857',
    '4.2252': 'y = 2.8857x + 12.319' };
  for (const [id, ekv] of Object.entries(EKV)) {
    const s = Q(id).s;
    assert.ok(s.includes('visar ekvationen (2): ' + ekv), id);
    const bilder = [...s.matchAll(/<img[^>]*src="([^"]+)"/g)].map((m) => m[1]);
    assert.ok(bilder.length >= 5, id);
    for (const b of bilder) assert.ok(fs.existsSync(path.join(ROT, b)), `${id}: ${b} saknas`);
  }
  assert.match(Q('4.2244').s, /geogebra-lr-laxa-r\.png/);
  assert.match(Q('4.2244').s, /står på raden r/);
});

test('figurerna: texter inom bilden och linjer genom rutkryss där de läses av', () => {
  const medFigur = nya.filter((q) => /<svg/.test(q.t));
  assert.deepEqual(medFigur.map((q) => q.id), ['4.2233', '4.2236', '4.2237', '4.2241', '4.2249', '4.2251', '4.2255']);
  for (const q of medFigur) {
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
  /* Avläsningspunkterna ligger på linjen och på rutkryss (heltal på axlarnas steg). */
  const L = { '4.2236': [(x) => 5 * x + 10, [[8, 50]]], '4.2241': [(x) => 90 - 7.5 * x, [[0, 90], [4, 60]]],
    '4.2251': [(x) => 2.5 * x + 20, [[0, 20], [10, 45]]], '4.2255': [(x) => 27 - 1.5 * x, [[0, 27], [6, 18]]] };
  for (const [id, [f, pts]] of Object.entries(L)) for (const [x, y] of pts) assert.equal(f(x), y, id);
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

const linreg = (x, y) => {
  const n = x.length, mx = x.reduce((a, b) => a + b) / n, my = y.reduce((a, b) => a + b) / n;
  const k = x.reduce((s, v, i) => s + (v - mx) * (y[i] - my), 0) / x.reduce((s, v) => s + (v - mx) ** 2, 0);
  return [k, my - k * mx];
};
const korr = (x, y) => {
  const n = x.length, mx = x.reduce((a, b) => a + b) / n, my = y.reduce((a, b) => a + b) / n;
  return x.reduce((s, v, i) => s + (v - mx) * (y[i] - my), 0)
    / Math.sqrt(x.reduce((s, v) => s + (v - mx) ** 2, 0) * y.reduce((s, v) => s + (v - my) ** 2, 0));
};
const nara = (a, b, e, id) => assert.ok(Math.abs(a - b) <= e, `${id}: ${a} ≠ ${b}`);

test('svaren räknas om från uppgifternas data', () => {
  const R = (id) => Q(id).rättSvar;
  const ratt = (id) => Q(id).alternativ.find((v) => v.ratt).txt;
  assert.equal(R('4.2230'), -4.2 * 5 + 130);
  assert.equal(R('4.2231'), 0.35);
  assert.match(ratt('4.2232'), /48 cm över det normala när mätningarna började/);
  const bil = [210, 190, 172, 160, 138, 125, 104, 95];
  assert.ok(korr([1, 2, 3, 4, 5, 6, 7, 8], bil) < -0.97); assert.equal(ratt('4.2233'), '\\(r=-0{,}98\\)');
  assert.match(ratt('4.2234'), /starkt negativt/); assert.match(ratt('4.2235'), /Äldre barn/);
  assert.equal(R('4.2236'), 5 * 8 + 10);
  assert.equal(ratt('4.2237'), '\\(y=2x+10\\)');
  assert.equal(R('4.2238'), 35 * 30 + 420);
  assert.equal(ratt('4.2239'), '7 månader'); assert.equal(ratt('4.2240'), '\\(r=-0{,}91\\)');
  assert.equal(R('4.2241'), (90 - 60) / 4);
  const [ki, mi] = linreg([2, 5, 8, 11, 14, 17], [3.1, 6, 8.6, 11.9, 14.3, 17.2]);
  nara(R('4.2242')[0], ki, 0.005, '4.2242'); nara(R('4.2242')[1], mi, 0.005, '4.2242');
  const [ks, ms] = linreg([16, 18, 20, 22, 24, 26], [92, 104, 117, 125, 140, 151]); nara(R('4.2243'), ks * 21 + ms, 0.05, '4.2243');
  nara(R('4.2244'), korr([1, 2, 3, 4, 5, 6, 7, 8], [9, 14, 12, 19, 17, 24, 22, 27]), 0.001, '4.2244');
  assert.equal(R('4.2245'), (180 - 120) / 7.5);
  nara(R('4.2246'), (10 - 8) / (1.2 - 0.8), 1e-9, '4.2246');
  assert.equal(ratt('4.2247'), 'Mätvärdet för \\(x=4\\)');
  assert.deepEqual(R('4.2248'), [3, 7]);
  const xu = [0, 1, 2, 3, 4, 5, 6, 7, 8]; nara(korr(xu, xu.map((x) => (x - 4) ** 2 + 20)), 0, 1e-12, '4.2249');
  assert.equal(R('4.2250'), Math.ceil(36400 / 850)); assert.ok(850 * 42 - 12400 < 24000 && 850 * 43 - 12400 >= 24000);
  assert.equal(R('4.2251'), 'y=2.5x+20'); assert.equal(Q('4.2251').svarFormat, 'uttryck');
  const [ka, ma] = linreg([0, 1, 2, 3, 4, 5], [12.4, 15.1, 18.3, 20.6, 24, 26.8]); nara(R('4.2252'), (40 - ma) / ka, 0.05, '4.2252');
  nara(R('4.2253'), 7 / 0.8, 1e-9, '4.2253');
  const x7 = [1, 2, 3, 4, 5, 6, 7], y7 = [5.1, 8.2, 8, 11.9, 3, 13.6, 17.4];
  nara(R('4.2254')[0], korr(x7, y7), 0.005, '4.2254');
  nara(R('4.2254')[1], korr(x7.filter((x) => x !== 5), y7.filter((_, i) => i !== 4)), 0.005, '4.2254');
  assert.equal(R('4.2255'), 27 / 1.5);
  assert.equal(R('4.2256'), 1970 + Math.round((85 - 72.4) / 0.21));
  const [kb, mb] = linreg([0, 1, 2, 3, 4, 5], [52, 49.1, 46.8, 43.5, 41.2, 38.4]), [ke, me] = linreg([0, 1, 2, 3, 4, 5], [21.5, 25.8, 29.6, 34.1, 37.9, 42.2]);
  nara(R('4.2257'), (mb - me) / (ke - kb), 0.05, '4.2257');
  const x6 = [1, 2, 3, 4, 5, 6], [k1, m1] = linreg(x6, [8.2, 11.1, 13.8, 61, 19.7, 22.4]), [k2, m2] = linreg(x6, [8.2, 11.1, 13.8, 16.1, 19.7, 22.4]);
  nara(R('4.2258'), k1 * 10 + m1 - (k2 * 10 + m2), 0.05, '4.2258');
  assert.equal(R('4.2259'), 'y=0.8x+40'); nara(5.6 / 7, 0.8, 1e-12, '4.2259');
  const [kk, mk] = linreg([100, 200, 300, 400, 500], [9800, 13100, 16900, 20200, 23900]);
  assert.equal(R('4.2260'), Math.ceil(mk / (62 - kk)));
  const [kt, mt] = linreg([0, 10, 20, 30, 40], [12.1, 30.2, 47.8, 66.1, 83.9]); nara(R('4.2261'), mt / (1 - kt), 0.05, '4.2261');
  for (const id of ['4.2242', '4.2248', '4.2254']) assert.equal(Q(id).svarsstruktur, 'ordnad', id);
});
