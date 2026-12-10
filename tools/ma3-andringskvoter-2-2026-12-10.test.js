'use strict';
/* Ma3c ändringskvoter, andra påfyllnaden 2026-12-10 (agent/MA3_ANDRINGSKVOTER_2_2026-12-10.md):
   32 kort 2.1762–2.1793 (omgång 47). Kontrollerar metadata, nivåer, facit, flerval och räknar om varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const OMR = 'andringskvoter';
const nya = B.filter((q) => q.tillagd === 'ma3 andringskvoter 2 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const nara = (a, b, e = 1e-5) => assert.ok(Math.abs(a - b) < e, `${a} ≠ ${b}`);

test('32 kort 2.1762–2.1793 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1762 + i)));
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

const kv = (f, a, b) => (f(b) - f(a)) / (b - a);

test('förändringskvoter och medelhastigheter stämmer', () => {
  nara(Q('2.1762').rättSvar, kv((x) => 7 - 0.5 * x, 1, 4));
  nara(Q('2.1763').rättSvar, (7800 - 1200) / 12);
  nara(Q('2.1764').rättSvar, (6 - -1) / 5);
  nara(Q('2.1765').rättSvar, (46 - 100) / 6);
  nara(Q('2.1766').rättSvar, (46 - 4) / 3);
  nara(Q('2.1767').rättSvar, kv((x) => 0.5 * x * x, 2, 5));
  nara(Q('2.1769').rättSvar, (70 - 20) / 2);
  nara(Q('2.1770').rättSvar, (2210 - 2450) / 8);
  nara(Q('2.1771').rättSvar, (12 - -6) / 4);
  nara(Q('2.1773').rättSvar, 340 / 25);
  nara(Q('2.1774').rättSvar, kv((x) => x ** 3 + 1, 1, 3));
  nara(Q('2.1775').rättSvar, kv((x) => 36 / x, 2, 3));
  nara(Q('2.1776').rättSvar, kv((x) => 2 ** x, 1, 4));
  nara(Q('2.1777').rättSvar, kv((t) => 0.8 * t * t, 5, 10));
  assert.deepEqual(Q('2.1778').rättSvar, [(1380 - 420) / 3, (3060 - 1380) / 3]);
  nara(Q('2.1779').rättSvar, kv((t) => 20 * t - 5 * t * t, 2, 3.5));
  nara(Q('2.1780').rättSvar, kv((t) => 10 + 1.875 * t * t, 0, 4));
  nara(Q('2.1781').rättSvar, kv((x) => x * x - 4 * x, 0.5, 2));
  nara(Q('2.1782').rättSvar, kv((t) => 500 * 1.2 ** t, 0, 3));
  for (const id of ['2.1768', '2.1772', '2.1783']) {
    const q = Q(id);
    assert.equal(q.svarstyp, 'alternativ', id);
    assert.equal(q.alternativ.find((a) => a.ratt).txt, q.rättSvar, id);
  }
});

test('okända gränser och parametrar stämmer', () => {
  const h = Q('2.1784').rättSvar; nara(kv((x) => x ** 3, 1, 1 + h), 4.75);
  const a = Q('2.1785').rättSvar; nara(kv((t) => 4 + 6 * t - 0.5 * t * t, 0, a), 0.5);
  assert.equal(Q('2.1786').rättSvar, 500 + 40 * 3 - 15 * 6);
  const a7 = Q('2.1787').rättSvar; nara(kv((x) => 1 / x, a7, 2 * a7), -0.32);
  const T = Q('2.1788').rättSvar; nara(kv((t) => 1 + 12.25 * t - 4.9 * t * t, 0, T), 0);
  const [a9, b9] = Q('2.1789').rättSvar; nara(kv((x) => a9 * x * x + b9, 1, 3), 12); nara(a9 * 9 + b9, 25);
  nara(Q('2.1790').rättSvar, (150 - 72) / 0.8);
  const n = Q('2.1791').rättSvar, N = (t) => 800 * 1.25 ** t;
  assert.ok(kv(N, 0, n) > 500 && kv(N, 0, n - 1) < 500);
  const [a2, b2] = Q('2.1792').rättSvar; nara(kv((x) => x * x, a2, b2), 7); assert.equal(b2 - a2, 3);
  for (const x of Q('2.1793').rättSvar) nara(kv((t) => t ** 3, x, x + 1), 19);
});
