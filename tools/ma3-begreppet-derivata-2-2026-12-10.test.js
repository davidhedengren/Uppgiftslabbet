'use strict';
/* Ma3c begreppet derivata, andra påfyllnaden 2026-12-10 (agent/MA3_BEGREPPET_DERIVATA_2_2026-12-10.md):
   32 kort 2.1794–2.1825 (omgång 48). Kontrollerar metadata, nivåer, facit, flerval och räknar om varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const OMR = 'begreppet_derivata';
const nya = B.filter((q) => q.tillagd === 'ma3 begreppet derivata 2 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const nara = (a, b, e = 1e-5) => assert.ok(Math.abs(a - b) < e, `${a} ≠ ${b}`);

test('32 kort 2.1794–2.1825 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1794 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 2, q.id); assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 13, 2: 12, 3: 3, 4: 1, 5: 3 });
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

const svgPunkter = (q) => (q.t.match(/<svg[^]*?<\/svg>/) || [''])[0];

test('avlästa lutningar och tolkningar stämmer', () => {
  nara(Q('2.1794').rättSvar, (2 - 3) / (4 - 2));
  assert.equal(Q('2.1795').rättSvar, -4);
  assert.equal(Q('2.1798').rättSvar, 18);
  nara(Q('2.1800').rättSvar, (6 - 0) / (3 - -1));
  assert.equal(Q('2.1801').rättSvar, 0.4);
  assert.equal(Q('2.1802').rättSvar, 0.75);
  assert.equal(Q('2.1805').rättSvar, 2.5 * 10);
  nara(Q('2.1806').rättSvar, (9 - 7) / (6 - 2));
  nara(Q('2.1807').rättSvar, (1 - 5) / 6);
  assert.deepEqual(Q('2.1808').rättSvar, [3 * 2 - 1, 3]);
  assert.equal(Q('2.1809').rättSvar, 37);
  assert.equal(Q('2.1810').rättSvar, 140 - 8 * 0.5);
  assert.equal(Q('2.1812').rättSvar, 9);
  assert.equal(Q('2.1814').rättSvar, 8000 + 1200 * 0.25);
  assert.equal(Q('2.1817').rättSvar, 3 - 2 * 1);
  assert.equal(Q('2.1818').rättSvar, 900 / 6);
  for (const id of ['2.1794', '2.1800', '2.1807', '2.1811', '2.1813']) assert.match(svgPunkter(Q(id)), /<svg/, id + ' har figur');
  for (const id of ['2.1796', '2.1797', '2.1799', '2.1803', '2.1804', '2.1811', '2.1813', '2.1815', '2.1816', '2.1820']) {
    const q = Q(id);
    assert.equal(q.svarstyp, 'alternativ', id);
    assert.equal(q.alternativ.find((a) => a.ratt).txt, q.rättSvar, id);
  }
});

test('nivå 3–5 stämmer', () => {
  nara(Q('2.1819').rättSvar, (0 - 6) / (6.5 - 2));
  const t = Q('2.1821').rättSvar; nara(30 - 5 * (t - 4), 27.5);
  const b = Q('2.1822').rättSvar; nara((3 / 2) ** 2 - (1 - b), 0);
  const f = (x) => 0.4 * x * x, d = (g, x) => (g(x + 1e-6) - g(x - 1e-6)) / 2e-6;
  nara(d(f, 2), 1.6, 1e-5); nara(Q('2.1823').rättSvar, d(f, -2), 1e-5);
  const g0 = (x) => 6.5 * x + Math.sin(x - 1) * 0, g = (x) => g0(x - 2);
  nara(Q('2.1824').rättSvar, d(g, 3), 1e-5);
  const a = Q('2.1825').rättSvar; nara(7 + 2 * (0 - a), 0);
});
