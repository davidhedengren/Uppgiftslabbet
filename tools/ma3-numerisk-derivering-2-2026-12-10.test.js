'use strict';
/* Ma3c numerisk derivering, andra påfyllnaden 2026-12-10 (agent/MA3_NUMERISK_DERIVERING_2_2026-12-10.md):
   32 kort 2.1826–2.1857 (omgång 49). Kontrollerar metadata, nivåer, facit, flerval och räknar om varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const OMR = 'numerisk_derivering';
const nya = B.filter((q) => q.tillagd === 'ma3 numerisk derivering 2 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const nara = (a, b, e = 1e-5) => assert.ok(Math.abs(a - b) < e, `${a} ≠ ${b}`);

test('32 kort 2.1826–2.1857 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1826 + i)));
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

test('differenskvoter och avlästa lutningar stämmer', () => {
  nara(Q('2.1826').rättSvar, (5.58 - 5.22) / 0.2);
  nara(Q('2.1827').rättSvar, (16.81 - 16) / 0.1);
  const s = (t) => 0.4 * t * t + 3 * t; nara(Q('2.1828').rättSvar, (s(5.1) - s(4.9)) / 0.2);
  nara(Q('2.1829').rättSvar, (10 - 9.41) / 0.1);
  nara(Q('2.1830').rättSvar, (6.01 ** 2 - 5.99 ** 2) / 0.02);
  nara(Q('2.1832').rättSvar, (6 - 4) / (5 - 1));
  nara(Q('2.1834').rättSvar, (123.5 - 118.3) / 0.2);
  nara(Q('2.1835').rättSvar, (81.4 - 84.6) / 2);
  nara(Q('2.1836').rättSvar, d(Math.sqrt, 16), 1e-6);
  nara(Q('2.1838').rättSvar, d((x) => 2 ** x, 3), 1e-5);
  nara(Q('2.1839').rättSvar, (1.1 ** 3 - 1) / 0.1 - 3);
  nara(Q('2.1840').rättSvar, 2.25 - 2 * 2.25 * Math.log(1.5), 1e-6);
  nara(d((x) => x ** 3 - 6 * x + 1, Q('2.1841').rättSvar), 0, 1e-5);
  nara(Q('2.1842').rättSvar, d((t) => 40 * 0.85 ** t, 3), 1e-5);
  nara(Q('2.1843').rättSvar, (-2 - 3) / (1 - -1));
  assert.deepEqual(Q('2.1844').rättSvar.map((v) => Math.round(v * 10) / 10), [8.6, 7.8]);
  assert.equal(Q('2.1845').rättSvar, 1 - 4 + 3);
  nara(Q('2.1846').rättSvar, d((x) => 5000 + 30 * x + 0.02 * x * x, 400), 1e-4);
  nara(Q('2.1847').rättSvar, d((t) => 2000 * 1.03 ** t, 10), 1e-4); /* 2026-12-17: inget e före talet_e (tools/mato1-kap2-forkunskaper-2026-12-17.py) */
  assert.equal(Q('2.1837').svarstyp, 'alternativ');
});

test('nivå 3–5 stämmer', () => {
  const h = Q('2.1848').rättSvar; nara((((2 + h) ** 3) - ((2 - h) ** 3)) / (2 * h), 12.01, 1e-9);
  nara(d((x) => x * 0.8 ** x, Q('2.1849').rättSvar), 0, 1e-6);
  const f = (x) => 1.5 ** x; nara(Q('2.1850').rättSvar, 2 - f(2) / d(f, 2), 1e-6); /* 2026-12-17: inget e före talet_e (tools/mato1-kap2-forkunskaper-2026-12-17.py) */
  for (const x of Q('2.1851').rättSvar) nara(d((t) => t ** 3 - 2 * t, x), 4, 1e-5);
  nara(Q('2.1852').rättSvar, 400 + (384 - 412) / 2 * 0.5);
  const [a, b] = Q('2.1853').rättSvar; assert.equal(2 * a + b, 7); assert.equal(6 * a + b, 15);
  const g = (x) => x ** 3 - 5 * x * x + 3 * x + 4, xs = Array.from({ length: 5001 }, (_, i) => i / 1000).map(g);
  nara(Q('2.1854').rättSvar[0], Math.max(...xs), 1e-6); nara(Q('2.1854').rättSvar[1], Math.min(...xs), 1e-6);
  nara(Q('2.1855').rättSvar, d((x) => x ** x, 2), 1e-5);
  const hh = Q('2.1856').rättSvar; nara((((3 + hh) ** 3) - ((3 - hh) ** 3)) / (2 * hh), 27.04, 1e-9);
  const [fp, aa] = Q('2.1857').rättSvar; assert.equal(fp + aa, 14); assert.equal(fp + 4 * aa, 23);
});
