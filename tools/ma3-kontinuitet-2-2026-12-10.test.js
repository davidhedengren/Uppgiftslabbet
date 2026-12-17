'use strict';
/* Ma3c kontinuitet, andra påfyllnaden 2026-12-10 (agent/MA3_KONTINUITET_2_2026-12-10.md):
   32 kort 1.1592–1.1623 (omgång 46). Kontrollerar metadata, nivåer, facit, flerval och räknar om varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const OMR = 'kontinuitet';
const nya = B.filter((q) => q.tillagd === 'ma3 kontinuitet 2 2026-12-10');
const FLYTT_1217 = new Set(['1.927', '1.1442', '1.1447', '1.1592', '1.1611']); // 2026-12-17: vänster- och högergränsvärden flyttade till deriverbarhet, nivå 3 (tools/mato1-kontinuitet-ensidiga-2026-12-17.py)
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === (FLYTT_1217.has(id) ? 'deriverbarhet' : OMR)); assert.ok(t, id); return t; };
const lim = (f, a, h = 1e-6) => (f(a - h) + f(a + h)) / 2;
const nara = (a, b, e = 1e-5) => assert.ok(Math.abs(a - b) < e, `${a} ≠ ${b}`);

test('32 kort 1.1592–1.1623 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1592 + i)));
  const niv = {};
  for (const q of nya) {
    const fl = FLYTT_1217.has(q.id);
    assert.equal(q.omr, fl ? 'deriverbarhet' : OMR, q.id); assert.equal(q.kap, fl ? 3 : 1, q.id); assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  // 2026-12-17: 1.1592 (nivå 1) och 1.1611 (nivå 2) ligger på nivå 3 i deriverbarhet.
  assert.deepEqual(niv, { 1: 9, 2: 11, 3: 7, 4: 3, 5: 2 }); // 2026-12-17: tillämpningar minst nivå 2 (tools/mato1-gransvarde-utan-e-2026-12-17.py)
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

test('gränsvärden, funktionsvärden och hopp stämmer', () => {
  assert.equal(Q('1.1592').rättSvar, 1 - 4);
  assert.equal(Q('1.1594').rättSvar, 40 - 20);
  assert.equal(Q('1.1595').rättSvar, 2 + 9);
  nara(Q('1.1596').rättSvar, lim((x) => (x * x - 64) / (x - 8), 8), 1e-4);
  nara(Q('1.1598').rättSvar, 4 / (4 + 4));
  assert.equal(Q('1.1600').rättSvar, 4 * 5 - 25);
  assert.equal(Q('1.1601').rättSvar, 450 - 300);
  assert.equal(Q('1.1602').rättSvar, 1 / 2 + 2);
  assert.equal(Q('1.1603').rättSvar, 2 + 6);
  nara(Q('1.1604').rättSvar, lim((x) => (x * x + 4 * x - 21) / (x - 3), 3), 1e-4);
  nara(Q('1.1608').rättSvar, lim((x) => (x * x - x - 6) / (x * x - 9), 3), 1e-4);
  assert.equal(Q('1.1611').rättSvar, 0.5 * 2 - 2.5);
  assert.equal(Q('1.1613').rättSvar, (2 * 2 + 14) - (2 * 2 + 1));
  for (const id of ['1.1593', '1.1599', '1.1610', '1.1618']) {
    const q = Q(id);
    assert.equal(q.svarstyp, 'alternativ', id);
    assert.equal(q.alternativ.find((a) => a.ratt).txt, q.rättSvar, id);
  }
});

test('parametrar och nollställe stämmer', () => {
  const a5 = Q('1.1605').rättSvar; assert.equal(a5 * -1 - 2, 1 + 6);
  const c6 = Q('1.1606').rättSvar; assert.equal(6 * 100 + c6, 8 * 100);
  assert.deepEqual(Q('1.1607').rättSvar, [-2, 3]);
  const a9 = Q('1.1609').rättSvar; assert.equal(a9 - 10, 20 + 15);
  const k = Q('1.1612').rättSvar; nara(9 * k, 3 + k);
  const [a14, f2] = Q('1.1614').rättSvar; assert.equal(4 + 2 * a14 - 10, 0); nara(f2, lim((x) => (x * x + a14 * x - 10) / (x - 2), 2), 1e-4);
  const [a, b] = Q('1.1615').rättSvar; assert.equal(-a + b, 3); assert.equal(2 * a + b, 6);
  const b16 = Q('1.1616').rättSvar; assert.equal(12 * 3 + b16, 2 * 9);
  const r = Q('1.1617').rättSvar; assert.ok(Math.abs(r ** 3 + r - 3) < 0.01);
  const [a19, b19] = Q('1.1619').rättSvar; nara(lim((x) => (x * x + a19 * x + b19) / (x - 1), 1), 5, 1e-4);
  const [a20, b20] = Q('1.1620').rättSvar; assert.equal(a20 + 1, 5); assert.equal(a20 + 1, b20 + 3);
  for (const c of Q('1.1621').rättSvar) assert.equal(c * c, 5 * c - 6);
  const [a22, f1] = Q('1.1622').rättSvar; nara(lim((x) => (Math.sqrt(x + a22) - 2) / (x - 1), 1), f1, 1e-4);
  const a23 = Q('1.1623').rättSvar; nara(lim((x) => (x ** 3 - a23 ** 3) / (x - a23), a23), 6.75, 1e-4);
});
