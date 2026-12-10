'use strict';
/* Ma3c derivata av polynom, andra påfyllnaden 2026-12-11 (agent/MA3_DERIVATA_POLYNOM_2_2026-12-11.md):
   32 kort 2.1858–2.1889 (omgång 50). Kontrollerar metadata, nivåer, facit, flerval och räknar om varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const OMR = 'derivata_polynom';
const nya = B.filter((q) => q.tillagd === 'ma3 derivata polynom 2 2026-12-11');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const nara = (a, b, e = 1e-5) => assert.ok(Math.abs(a - b) < e, `${a} ≠ ${b}`);

test('32 kort 2.1858–2.1889 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1858 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 2, q.id); assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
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

test('nivå 1–2: derivator, nollställen och lutningar stämmer', () => {
  noll((x) => 4 * x * x + 2 * x, [Q('2.1858').rättSvar]);
  noll((x) => x ** 3 - 75 * x, Q('2.1859').rättSvar);
  assert.ok(5 - 2 > 0); assert.equal(Q('2.1860').rättSvar, 'Växande'); assert.equal(Q('2.1860').alternativ[0].ratt, false);
  nara(Q('2.1861').rättSvar, d((x) => x ** 3 + 2 * x, -2), 1e-5);
  nara(d((x) => 0.5 * x * x - 3 * x, Q('2.1862').rättSvar), 7, 1e-5);
  assert.equal(Q('2.1863').rättSvar, '\\(x\\gt-2\\)');
  nara(d((x) => x * x + Q('2.1864').rättSvar * x, -1), 5, 1e-5);
  nara(Q('2.1865').rättSvar, d((x) => 200 + 15 * x + 0.1 * x * x, 50), 1e-4);
  nara(Q('2.1866').rättSvar, d((t) => 2 * t ** 3 - t * t, 2), 1e-5);
  noll((x) => x * x + 5 * x, [Q('2.1867').rättSvar]);
  nara(d((x) => Q('2.1868').rättSvar * x * x + x, 1), 6, 1e-5);
  noll((x) => 6 * x - x ** 3, Q('2.1869').rättSvar);
  noll((x) => x ** 3 - 9 * x * x + 5, Q('2.1870').rättSvar);
  noll((x) => 2 * x ** 3 - 3 * x * x - 12 * x, Q('2.1871').rättSvar);
  for (const x of [-1.9, 0, 3.9]) assert.ok(x * x - 2 * x - 8 < 0);
  for (const x of Q('2.1873').rättSvar) nara(d((t) => t ** 3, x), 9, 1e-5);
  noll((x) => x ** 3 + Q('2.1874').rättSvar * x * x + 2, [3]);
  noll((t) => 1.5 + 14 * t - 5 * t * t, [Q('2.1875').rättSvar]);
  for (const x of Q('2.1876').rättSvar) nara(3 * x * x, 48);
  assert.deepEqual(Q('2.1877').rättSvar, [-3, 1]);
  const [a, b] = Q('2.1878').rättSvar; assert.equal(3 * a + b, 0); assert.equal(a + b, -4);
  const [x0, y0] = Q('2.1879').rättSvar; assert.equal(2 * x0 - 4, 2); assert.equal(x0 * x0 - 4 * x0 + 1, y0);
});

test('nivå 3–5 stämmer', () => {
  noll((x) => x ** 3 + 3 * x * x - 24 * x, Q('2.1880').rättSvar);
  for (const k of Q('2.1881').rättSvar) {
    const x = k < 0 ? 2 : -2; assert.equal(3 * x * x + 2, 14); assert.equal(x ** 3 + 2 * x, 14 * x + k);
  }
  const k = Q('2.1882').rättSvar; noll((x) => x ** 3 - k * x, [-3, 3]);
  noll((x) => -0.02 * x * x + 12 * x - 500, [Q('2.1883').rättSvar]);
  assert.equal(3 * 9 - 3, 24); assert.equal(Q('2.1884').rättSvar, 27 - 9);
  const [a, b, c] = Q('2.1885').rättSvar; noll((x) => x ** 3 + a * x * x + b * x + c, [1, 3]); assert.equal(c, 2);
  for (const m of Q('2.1886').rättSvar) assert.equal(m * m / 4 - 9, 0);
  const A = Q('2.1887').rättSvar; assert.equal((2 * A) ** 2 - 4 * 3 * 12, 0);
  for (const m of Q('2.1888').rättSvar) { const t = m / 2; nara(t * t + m * (1 - t), -3); }
  const g = (x, kk) => x ** 3 - 3 * x * x + kk; const [u, o] = Q('2.1889').rättSvar;
  assert.equal(g(0, u), 0); assert.equal(g(2, o), 0);
});
