'use strict';
/* Ma3c derivata av potensfunktioner, andra påfyllnaden 2026-12-11 (agent/MA3_DERIVATA_POTENS_2_2026-12-11.md):
   32 kort 2.1890–2.1921 (omgång 51). Kontrollerar metadata, nivåer, facit, flerval och räknar om varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const OMR = 'derivata_potens';
const nya = B.filter((q) => q.tillagd === 'ma3 derivata potens 2 2026-12-11');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const nara = (a, b, e = 1e-5) => assert.ok(Math.abs(a - b) < e, `${a} ≠ ${b}`);

test('32 kort 2.1890–2.1921 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1890 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 2, q.id); assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 14, 2: 8, 3: 5, 4: 3, 5: 2 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|[Aa]vrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|Endast svar|abc-formeln|decimaler\./;
  for (const q of nya) {
    const synlig = q.t + q.s + q.ledtrad + (q.alternativ || []).map((a) => a.txt + ' ' + (a.kommentar || '')).join(' ');
    assert.doesNotMatch(synlig, FORBJUDET, q.id);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.equal((q.s.match(/<div/g) || []).length, (q.s.match(/<\/div>/g) || []).length, q.id + ': balanserade div');
    assert.doesNotMatch(q.s, /<p><\/p>/, q.id);
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 20, q.id);
    assert.equal(q.kgInstruktion, undefined, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.equal(q.alternativ[0].ratt, false, q.id + ': rätt alternativ inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
});

test('inga svar och inga frågetexter upprepar ett annat kort i området', () => {
  const omr = B.filter((q) => q.omr === OMR);
  const text = (t) => t.replace(/<svg[^]*?<\/svg>/g, '').replace(/<[^>]+>/g, '').trim();
  const norm = (v) => JSON.stringify(typeof v === 'string' && v.trim() !== '' && !isNaN(+v) ? +v : v);
  for (const q of nya) {
    if (q.svarstyp !== 'alternativ') {
      const krock = omr.filter((w) => w.id !== q.id && w.svarstyp !== 'alternativ' && norm(w.rättSvar) === norm(q.rättSvar));
      assert.deepEqual(krock.map((w) => w.id), [], q.id);
    }
    assert.deepEqual(omr.filter((w) => w.id !== q.id && text(w.t) === text(q.t)).map((w) => w.id), [], q.id);
  }
});

const d = (f, a, h = 1e-6) => (f(a + h) - f(a - h)) / (2 * h);
const noll = (f, xs) => xs.forEach((x) => nara(d(f, x), 0, 1e-5));

test('nivå 1–2: derivator i punkter och tolkningar stämmer', () => {
  nara(Q('2.1890').rättSvar, d((x) => 6 / x, 3), 1e-6);
  nara(Q('2.1891').rättSvar, d((x) => 12 * Math.sqrt(x), 16), 1e-6);
  for (const id of ['2.1892', '2.1893', '2.1898', '2.1902', '2.1908']) {
    const q = Q(id); assert.equal(q.svarstyp, 'alternativ', id);
    assert.equal(q.alternativ.find((a) => a.ratt).txt, q.rättSvar, id); assert.equal(q.alternativ[0].ratt, false, id);
  }
  nara(Q('2.1894').rättSvar, d((t) => 9 * Math.sqrt(t), 4), 1e-6);
  nara(Q('2.1895').rättSvar, d((x) => 1 / x, 3), 1e-6);
  const n = Q('2.1896').rättSvar; assert.equal(n, -4); assert.equal(n - 1, -5);
  nara(Q('2.1897').rättSvar, d((x) => x ** -2, 0.5), 1e-4);
  nara(Q('2.1899').rättSvar, d((x) => 6 / x, 2), 1e-6); nara(Q('2.1899').rättSvar, (0 - 6) / (4 - 0));
  nara(Q('2.1900').rättSvar, d((v) => 600 / v, 10), 1e-6);
  nara(Q('2.1901').rättSvar, d((x) => x ** 1.5, 9), 1e-6);
  nara(Q('2.1903').rättSvar, d((x) => x * x + 3 / x, -1), 1e-5);
  nara(Q('2.1904').rättSvar, 5 - d((x) => 10 / x, 2) * 2, 1e-5);
  nara(d(Math.sqrt, Q('2.1905').rättSvar), 0.05, 1e-6);
  noll((x) => x * Math.sqrt(x) - 7.5 * x, [Q('2.1906').rättSvar]);
  nara(Q('2.1907').rättSvar, d((r) => 400 / r ** 2, 5), 1e-5);
  nara(Q('2.1909').rättSvar, d((x) => (x ** 3 + 2) / x, 1), 1e-5);
  for (const x of Q('2.1910').rättSvar) nara(d((t) => 4 / t, x), -1, 1e-5);
  nara(Q('2.1911').rättSvar, d((t) => 40 - 90 / t, 5), 1e-5);
});

test('nivå 3–5 stämmer', () => {
  const a = Q('2.1912').rättSvar; nara(1 / a - d((x) => 1 / x, a) * a, 3, 1e-5);
  const f = (x) => 5 * x + 20 / x, xs = Array.from({ length: 9000 }, (_, i) => 0.1 + i / 1000).map(f);
  nara(Q('2.1913').rättSvar, Math.min(...xs), 1e-5);
  const aa = Q('2.1914').rättSvar; noll((x) => aa * Math.sqrt(x) + 2 * x, [4]);
  const L = (x) => 2 * x + 200 / x; nara(Q('2.1915').rättSvar, Math.min(...Array.from({ length: 5000 }, (_, i) => L(1 + i / 100))), 1e-3);
  const [x0, y0] = Q('2.1916').rättSvar; nara(d((x) => x ** -2, x0), 16, 1e-4); nara(y0, x0 ** -2);
  const n = Q('2.1917').rättSvar; nara(n * 4 ** (n - 1), 1.75 * 4 ** n, 1e-6);
  for (const t of [0.5, 2, 9]) { const k = d((x) => 7 / x, t), m = 7 / t - k * t; nara(0.5 * (-m / k) * m, Q('2.1918').rättSvar, 1e-4); }
  const [A, B] = Q('2.1919').rättSvar; noll((x) => A * x * x + B / x, [2]); assert.equal(4 * A + B / 2, 12);
  noll((r) => 2 * Math.PI * r * r + 2000 / r, [Q('2.1920').rättSvar]);
  const nn = Q('2.1921').rättSvar; nara(1 - 1 / nn, 0.875);
});
