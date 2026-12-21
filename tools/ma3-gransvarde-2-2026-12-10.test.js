'use strict';
/* Ma3c gränsvärde, andra påfyllnaden 2026-12-10 (agent/MA3_GRANSVARDE_2_2026-12-10.md):
   32 kort 1.1560–1.1591 (omgång 45). Kontrollerar metadata, nivåer, facit, flerval och räknar om varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const OMR = 'gransvarde';
const nya = B.filter((q) => q.tillagd === 'ma3 gransvarde 2 2026-12-10');
const FLYTT_1217 = new Set(['1.483', '1.941', '1.1568', '1.1661', '1.1666', '1.1670', '1.1502', '1.1517', '3.51', '3.816', '1.1516', '1.1579', '1.1679', '1.276', '1.277', '1.1687']); // 2026-12-17: ensidiga gränsvärden flyttade till deriverbarhet (tools/mato1-gransvarde-nivaer-2026-12-17.py)
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === (FLYTT_1217.has(id) ? 'deriverbarhet' : OMR)); assert.ok(t, id); return t; };
const lim = (f, a, h = 1e-6) => (f(a - h) + f(a + h)) / 2;
const oandl = (f) => f(1e7);
const nara = (a, b, e = 1e-5) => assert.ok(Math.abs(a - b) < e, `${a} ≠ ${b}`);

test('32 kort 1.1560–1.1591 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1560 + i)));
  const niv = {};
  for (const q of nya) {
    const fl = FLYTT_1217.has(q.id);
    assert.equal(q.omr, fl ? 'deriverbarhet' : OMR, q.id); assert.equal(q.kap, fl ? 3 : 1, q.id); assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  // 2026-12-17: 1.1565 och 1.1567 nivå 1 → 2, 1.1575 och 1.1578 nivå 2 → 3 (användarbeslut om enklare nivå 1–2).
  // 1.1570 (tryckeri) är en tillämpning på nivå 2. Från 2026-12-21 gäller nivå 2 även för 1.1568.
  assert.equal(Q('1.1568').traningsniva, 2);
  assert.deepEqual(niv, { 1: 8, 2: 12, 3: 7, 4: 3, 5: 2 });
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
  for (const q of nya.filter((w) => !FLYTT_1217.has(w.id))) {
    if (q.svarstyp !== 'alternativ') {
      const krock = omr.filter((w) => w.id !== q.id && w.svarstyp !== 'alternativ' && norm(w.rättSvar) === norm(q.rättSvar));
      assert.deepEqual(krock.map((w) => w.id), [], q.id);
    }
    assert.deepEqual(omr.filter((w) => w.id !== q.id && text(w.t) === text(q.t)).map((w) => w.id), [], q.id);
  }
});

test('gränsvärden i en punkt stämmer', () => {
  nara(Q('1.1560').rättSvar, lim((x) => 3 * x * x - x, -2));
  nara(Q('1.1561').rättSvar, lim((x) => (3 * x - 1) / (x + 2), 2));
  nara(Q('1.1562').rättSvar, 0.5 * 1 + 1);
  nara(Q('1.1563').rättSvar, lim((x) => 1 / (x - 1), 3));
  nara(Q('1.1567').rättSvar, lim((x) => (x * x + 13 * x) / x, 0));
  nara(Q('1.1568').rättSvar, 3 + 21);
  nara(Q('1.1569').rättSvar, lim((x) => x ** 3 - 3 * x, 3));
  nara(Q('1.1572').rättSvar, lim((x) => (x * x - 25) / (x + 5), -5));
  nara(Q('1.1573').rättSvar, lim((x) => (x * x + 2 * x - 48) / (x + 8), -8));
  nara(Q('1.1574').rättSvar, lim((x) => ((x - 10) ** 2 - 100) / x, 0));
  nara(Q('1.1575').rättSvar, lim((x) => (x - 121) / (Math.sqrt(x) - 11), 121), 1e-4);
  nara(Q('1.1580').rättSvar, Math.log(3), 0.01);
  nara(Q('1.1582').rättSvar, lim((x) => (x ** 3 - 27) / (x * x - 9), 3));
  nara(Q('1.1583').rättSvar, lim((x) => (1 / (x + 2) - 0.5) / x, 0));
  nara(Q('1.1586').rättSvar, lim((h) => (Math.sqrt(25 + h) - 5) / h, 0), 1e-4);
  nara(Q('1.1591').rättSvar, lim((x) => (x * x - 16) / (Math.sqrt(x) - 2), 4), 1e-4);
});

test('gränsvärden när x växer och parametrar stämmer', () => {
  nara(Q('1.1564').rättSvar, oandl((x) => 4 / (x * x) - 12));
  nara(Q('1.1565').rättSvar, -18 + 38 * Math.exp(-0.2 * 1e3));
  nara(Q('1.1570').rättSvar, oandl((x) => 48 + 600 / x), 1e-4);
  nara(Q('1.1571').rättSvar, oandl((x) => (30 * x - 1) / (x + 2)), 1e-4);
  nara(Q('1.1576').rättSvar, oandl((x) => (3 * x - 2 * x * x) / (5 * x * x + 1)));
  nara(Q('1.1577').rättSvar, oandl((t) => 95 * t / (t + 8)), 1e-3);
  nara(Q('1.1581').rättSvar, 60 * (1 - 0.75 ** 200));
  nara(Q('1.1585').rättSvar, oandl((x) => Math.sqrt(16 * x * x + 1) / (5 * x - 2)));
  nara(Q('1.1588').rättSvar, oandl((x) => Math.sqrt(x * x + 13 * x) - x), 1e-4);
  const k = Q('1.1578').rättSvar; nara(4 + 2 * k - 3, 0, 1e-12);
  const a = Q('1.1579').rättSvar; nara(4 * a + 2, 3 * 4 + 12, 1e-12);
  const b = Q('1.1584').rättSvar; nara(40000 / (1 + b), 1000, 1e-9);
  const [a4, b4] = Q('1.1587').rättSvar;
  nara(2 - a4 + b4, 0, 1e-12); nara(lim((x) => (2 * x * x + a4 * x + b4) / (x + 1), -1), -7);
  const [fast, gr] = Q('1.1589').rättSvar; nara((fast + 40 * 80) / 80, 70, 1e-12); nara(gr, 40);
  const [a5, b5] = Q('1.1590').rättSvar; assert.equal(a5, 0); nara(oandl((x) => (b5 * x + 1) / (2 * x + 3)), 3);
  assert.equal(Q('1.1566').svarstyp, 'alternativ');
  assert.match(Q('1.1566').rättSvar, /närmar sig 7 när/);
});
