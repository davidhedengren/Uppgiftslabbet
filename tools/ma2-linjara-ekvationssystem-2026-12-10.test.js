'use strict';
/* Ma2 linjära ekvationssystem, påfyllnad 2026-12-10 (agent/MA2_LINJARA_EKVATIONSSYSTEM_2026-12-10.md):
   32 kort 1.1561–1.1592 (omgång 33). Kontrollerar metadata, nivåer, facit, flerval och att varje talpar löser sitt system. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'linjara_ekvationssystem';
const nya = B.filter((q) => q.tillagd === 'ma2 linjära ekvationssystem 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };

test('32 kort 1.1561–1.1592 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1561 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 1, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    assert.equal(q.miniräknare, ['1.1580', '1.1590'].includes(q.id), q.id);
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

/* Varje talpar ska uppfylla båda ekvationerna i systemet (a1x+b1y=c1, a2x+b2y=c2). */
test('talparen löser systemen', () => {
  const sys = {
    '1.1561': [[1, 1, 10], [1, -1, 4]], '1.1562': [[3, -1, 0], [1, 1, 12]], '1.1563': [[3, -1, 5], [1, 1, 7]],
    '1.1565': [[2, -1, 1], [1, -1, -3]], '1.1566': [[1, 1, 55], [1, -1, 15]], '1.1567': [[1, 1, 28], [1, -1, 6]],
    '1.1571': [[1, 2, 26], [1, -1, 5]], '1.1572': [[1, -3, 0], [1, -1, 10]], '1.1573': [[3, 2, 19], [1, -2, 1]],
    '1.1574': [[3, 2, 20], [1, 1, 8]], '1.1575': [[4, 1, 5], [2, -3, 13]], '1.1576': [[0.2, 0.5, 4], [1, 1, 11]],
    '1.1579': [[3, 2, 520], [2, 3, 480]], '1.1580': [[1, 1, 15], [89, 149, 1755]], '1.1581': [[1, 1, 18], [5, 10, 125]],
    '1.1582': [[2, 1, 7], [5, 1, 16]], '1.1583': [[2, 1, 13], [-1, 2, 1]], '1.1584': [[1, 1, 10], [0.3, 0.8, 5]],
    '1.1585': [[1, 1, 900], [1, -1, 720]], '1.1587': [[0.25, 0.5, 4], [2, -1, 2]], '1.1588': [[1, -3, 0], [1, -2, 12]],
    '1.1590': [[1, 1, 5], [160, 240, 1080]], '1.1592': [[1, -1, 20], [1, -2, -30]],
  };
  for (const [id, ekv] of Object.entries(sys)) {
    const q = Q(id);
    assert.equal(q.svarsstruktur, 'ordnad', id); assert.equal(q.svarEtiketter.length, 2, id);
    const [x, y] = q.rättSvar;
    for (const [a, b, c] of ekv) assert.ok(Math.abs(a * x + b * y - c) < 1e-9, `${id}: ${a}x+${b}y=${c}`);
  }
});

test('parametrar, flerval och antal lösningar', () => {
  const a77 = Q('1.1577').rättSvar; assert.equal(a77 * 3 + 3 * 2, 27);
  /* Ingen lösning: 2x+3y=6 gånger 2 ger 4x+6y=12, inte 7. */
  assert.equal(Q('1.1586').rättSvar, 6);
  const a = Q('1.1589').rättSvar, x = 5 / (a + 3); assert.ok(Math.abs(x + a * 3 * x - 7) < 1e-12);
  assert.deepEqual(Q('1.1591').rättSvar, [1, 5]);
  const ratt = (id) => Q(id).alternativ.find((v) => v.ratt).txt;
  assert.equal(ratt('1.1564'), String.raw`\((3,\ 2)\)`);
  assert.equal(ratt('1.1568'), String.raw`\(h+k=10\) och \(2h+4k=32\)`);
  assert.equal(ratt('1.1569'), 'Exakt en lösning');
  assert.equal(ratt('1.1570'), 'Ja, punkten uppfyller båda ekvationerna.');
  assert.equal(ratt('1.1578'), 'Ingen lösning');
  /* Talparen i 1.1564: bara (3, 2) uppfyller x+2y=7 och 3x−y=7. */
  for (const [px, py, ok] of [[3, 2, true], [1, 3, false], [5, 1, false], [2, -1, false]]) assert.equal(px + 2 * py === 7 && 3 * px - py === 7, ok);
  assert.match(Q('1.1580').t, /1 755 kr/); assert.match(Q('1.1584').t, /50 % saft/);
});
