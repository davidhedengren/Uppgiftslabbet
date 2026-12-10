'use strict';
/* Ma2 substitutionsmetoden, påfyllnad 2026-12-10 (agent/MA2_SUBSTITUTIONSMETODEN_2026-12-10.md):
   32 kort 1.1593–1.1624 (omgång 34). Kontrollerar metadata, nivåer, facit, flerval och att varje svar löser sitt system. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'substitutionsmetoden';
const nya = B.filter((q) => q.tillagd === 'ma2 substitutionsmetoden 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };

test('32 kort 1.1593–1.1624 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1593 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 1, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    assert.equal(q.miniräknare, false, q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|Endast svar|abc-formeln/;
  for (const q of nya) {
    const synlig = q.t.replace(/<svg[\s\S]*?<\/svg>/g, '') + q.s + q.ledtrad + (q.alternativ || []).map((a) => a.txt + ' ' + (a.kommentar || '')).join(' ');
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

test('inga svar och inga frågetexter upprepar ett annat kort i området', () => {
  const omr = B.filter((q) => q.omr === OMR);
  const text = (t) => t.replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, '').trim();
  for (const q of nya) {
    if (q.svarstyp !== 'alternativ') {
      const krock = omr.filter((w) => w.id !== q.id && w.svarstyp !== 'alternativ' && JSON.stringify(w.rättSvar) === JSON.stringify(q.rättSvar));
      assert.deepEqual(krock.map((w) => w.id), [], q.id);
    }
    assert.deepEqual(omr.filter((w) => w.id !== q.id && text(w.t) === text(q.t)).map((w) => w.id), [], q.id);
  }
});

/* Varje talpar ska uppfylla båda ekvationerna (skrivna som funktioner som ska bli 0). */
test('talparen löser systemen', () => {
  const sys = {
    '1.1593': [(x, y) => y - 4 * x, (x, y) => x + y - 15], '1.1594': [(x, y) => x - 3 * y, (x, y) => 2 * x + y - 21],
    '1.1595': [(x, y) => y - x + 2, (x, y) => 2 * x + y - 13], '1.1599': [(x, y) => y + 2 * x - 11, (x, y) => y - x - 2],
    '1.1600': [(x) => x - 5, (x, y) => 3 * x - y - 8], '1.1601': [(a, p) => a - p - 3, (a, p) => 2 * a + 3 * p - 46],
    '1.1603': [(x, y) => y - 2 * x - 3, (x, y) => 4 * x - y - 7], '1.1604': [(l, k) => l - 2 * k, (l, k) => l + k - 18],
    '1.1605': [(x, y) => y - x / 2 - 2, (x, y) => 3 * x - 2 * y - 8], '1.1606': [(x, y) => x + 3 * y - 10, (x, y) => 2 * x - y + 1],
    '1.1607': [(x, y) => y + 3 * x - 4, (x, y) => 2 * x + y - 7], '1.1608': [(x, y) => y - 0.5 * x + 1, (x, y) => x + 2 * y - 10],
    '1.1610': [(v, b) => v - 2 * b, (v, b) => 2 * v + 3 * b - 490], '1.1612': [(x, y) => x - 2 * y + 1, (x, y) => 3 * x - 4 * y - 5],
    '1.1613': [(x, y) => y - 4 * x + 3, (x, y) => y - x - 6], '1.1617': [(x, y) => x - 2 * (y - 1), (x, y) => 3 * x - 2 * y - 14],
    '1.1618': [(l, b) => l - 2 * b - 4, (l, b) => 2 * l + 2 * b - 44], '1.1619': [(x, y) => y - (x + 3) / 2, (x, y) => 3 * x - 4 * y + 2],
    '1.1620': [(x, y) => y - 8 * x + 15, (x, y) => y - x * x - 1], '1.1622': [(m, l) => m + 5 - 2 * (l + 5), (m, l) => m - 3 - 3 * (l - 3)],
  };
  for (const [id, ekv] of Object.entries(sys)) {
    const q = Q(id);
    assert.equal(q.svarsstruktur, 'ordnad', id); assert.equal(q.svarEtiketter.length, 2, id);
    const [x, y] = q.rättSvar;
    for (const f of ekv) assert.ok(Math.abs(f(x, y)) < 1e-9, id);
  }
  /* 1.1620: dubbelrot, linjen tangerar kurvan. */
  assert.equal(8 * 8 - 4 * 16, 0);
});

test('parametrar, mängder och flerval', () => {
  assert.equal(Q('1.1596').rättSvar, 8); assert.equal(8 + 2 * 2, 12);
  assert.equal(Q('1.1602').rättSvar * 2, 16 - 2);
  assert.equal(3 * 2 + Q('1.1611').rättSvar, 9 - 2);
  const [a, y] = Q('1.1616').rättSvar; assert.equal(2 + 0 * a + y, 11); assert.equal(a * 2 + 1, y);
  for (const x of Q('1.1615').rättSvar) assert.equal(x * x, 2 * x + 3);
  assert.equal(Q('1.1621').rättSvar, 5);
  for (const x of Q('1.1623').rättSvar) assert.equal(x * x + (x - 1) ** 2, 25);
  const a24 = Q('1.1624').rättSvar; assert.equal((a24 / 2) ** 2 - 9, 0); assert.ok(a24 / 2 > 0);
  for (const id of ['1.1615', '1.1623']) assert.equal(Q(id).svarsstruktur, 'mängd', id);
  const ratt = (id) => Q(id).alternativ.find((v) => v.ratt).txt;
  assert.equal(ratt('1.1597'), String.raw`\(2x+3x-2=13\)`);
  assert.equal(ratt('1.1598'), String.raw`\(x=4y+3\)`);
  assert.match(ratt('1.1609'), /\+8/);
  assert.equal(ratt('1.1614'), 'Systemet har oändligt många lösningar.');
});

test('inga svar upprepar ett annat kort i området, inte heller svar lagrade som text', () => {
  const norm = (v) => (Array.isArray(v) ? v.map(norm) : Number.isNaN(Number(String(v).replace(',', '.'))) ? String(v) : Number(String(v).replace(',', '.')));
  const omr = B.filter((q) => q.omr === OMR && q.svarstyp !== 'alternativ');
  for (const q of nya.filter((w) => w.svarstyp !== 'alternativ')) {
    const k = JSON.stringify(norm(q.rättSvar));
    assert.deepEqual(omr.filter((w) => w.id !== q.id && JSON.stringify(norm(w.rättSvar)) === k).map((w) => w.id), [], q.id);
  }
});
