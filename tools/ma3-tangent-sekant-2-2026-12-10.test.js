'use strict';
/* Ma3c tangent och sekant, andra påfyllnaden 2026-12-10 (agent/MA3_TANGENT_SEKANT_2_2026-12-10.md):
   32 kort 1.1528–1.1559 (omgång 44). Kontrollerar metadata, nivåer, facit, flerval och räknar om varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const OMR = 'tangent_sekant';
const nya = B.filter((q) => q.tillagd === 'ma3 tangent_sekant 2 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const sek = (f, a, b) => (f(b) - f(a)) / (b - a);
const tan = (f, a) => sek(f, a - 1e-6, a + 1e-6);
const nara = (a, b, e = 1e-6) => assert.ok(Math.abs(a - b) < e, `${a} ≠ ${b}`);

test('32 kort 1.1528–1.1559 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1528 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 1, q.id); assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|Endast svar|abc-formeln|derivera|f'\(|f′/;
  for (const q of nya) {
    const synlig = q.t + q.s + q.ledtrad + (q.alternativ || []).map((a) => a.txt + ' ' + (a.kommentar || '')).join(' ');
    assert.doesNotMatch(synlig, FORBJUDET, q.id);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.equal((q.s.match(/<div/g) || []).length, (q.s.match(/<\/div>/g) || []).length, q.id + ': balanserade div');
    assert.doesNotMatch(q.s, /<p><\/p>/, q.id);
    assert.doesNotMatch(q.s, /begin\{aligned\}[^]*?&[^\\]*&/, q.id + ': ett & per rad i aligned');
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 20, q.id);
    assert.equal(q.kgInstruktion, undefined, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.equal(q.alternativ[0].ratt, false, q.id + ': rätt alternativ inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
  assert.equal(nya.filter((q) => /<svg/.test(q.t)).length, 7);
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

test('sekantlutningar och medelförändringar stämmer', () => {
  nara(Q('1.1528').rättSvar, sek((x) => 4 - x * x, 1, 3));
  nara(Q('1.1529').rättSvar, (450 - 180) / (8 - 2));
  nara(Q('1.1530').rättSvar, (40 - 90) / 20);
  nara(Q('1.1531').rättSvar, sek((x) => x ** 3, 1, 3));
  nara(Q('1.1532').rättSvar, (4 - -2) / (3 - -1));
  nara(Q('1.1535').rättSvar, sek(Math.sqrt, 0, 4));
  nara(Q('1.1536').rättSvar, 22 / 8);
  nara(Q('1.1538').rättSvar, sek((x) => 6 - x / 2, -2, 6));
  nara(Q('1.1539').rättSvar, sek((t) => 1.25 * t * t + 2.5 * t, 2, 6));
  nara(Q('1.1540').rättSvar, sek((x) => x * x + 4 * x, 1, 1.01));
  nara(Q('1.1541').rättSvar, tan((x) => 2 ** x, 0), 0.01);
  nara(Q('1.1543').rättSvar, sek((t) => 25 * t - 5 * t * t, 0, 1));
  nara(Q('1.1545').rättSvar, (1 - 5) / (3 - -3));
  nara(Q('1.1547').rättSvar, (480 - 300) / 6);
  nara(Q('1.1548').rättSvar, sek((x) => x ** 3 - x, 2, 4));
  assert.equal(Q('1.1533').rättSvar, 'Punkten \\(A\\)');
  assert.equal(Q('1.1534').rättSvar, 'En sekant');
  assert.equal(Q('1.1537').rättSvar, -0.6);
});

test('villkor, gränsvärden och tangenter stämmer', () => {
  const f44 = (x) => x * x - 8 * x;
  nara(sek(f44, 2, Q('1.1544').rättSvar), 0);
  const a = Q('1.1549').rättSvar;
  nara(sek((x) => a * x * x, 1, 3), 14);
  nara(Q('1.1550').rättSvar, tan((x) => x * x + 3 * x, 2), 1e-5);
  nara(Q('1.1551').rättSvar, 4 - -2 * 3);
  nara(Q('1.1552').rättSvar, tan((t) => 1.4 * t * t, 5), 1e-5);
  nara(tan((x) => x * x, Q('1.1553').rättSvar), sek((x) => x * x, 1, 8), 1e-5);
  const r = Q('1.1554').rättSvar;
  nara(sek((x) => x ** 3 - 6 * x, -r, r), 0, 1e-9);
  nara(Q('1.1556').rättSvar, tan((t) => 60 * t - 4 * t * t, 4), 1e-5);
  nara(Q('1.1557').rättSvar, tan((x) => x * x - 3 * x + 2, -1), 1e-5);
  nara(sek((x) => x * x - 3 * x + 2, 0, 4), 1);
  const b = Q('1.1558').rättSvar;
  nara(sek((x) => x * x - 4 * x, -1, b), tan((x) => x * x - 4 * x, 5), 1e-5);
  const m = Q('1.1559').rättSvar;
  assert.ok(m > -1 && m < 3);
  nara(tan((x) => x ** 3, m), sek((x) => x ** 3, -1, 3), 1e-5);
  /* Tangentekvationer som uttryck: rätt lutning och rätt punkt. */
  assert.equal(Q('1.1542').rättSvar, 'y=2x-3'); assert.equal(Q('1.1542').svarFormat, 'uttryck');
  nara(2 * 2 - 3, 0.5 * 2 * 2 - 1);
  assert.equal(Q('1.1555').rättSvar, 'y=12x-16'); assert.equal(Q('1.1555').svarFormat, 'uttryck');
  nara(12, tan((x) => x ** 3, 2), 1e-5); nara(12 * 2 - 16, 8);
  assert.equal(Q('1.1546').rättSvar, '2h-4');
  for (const h of [0.5, 0.1, -0.3]) nara(sek((x) => 2 * x * x, -1, -1 + h), 2 * h - 4, 1e-9);
});
