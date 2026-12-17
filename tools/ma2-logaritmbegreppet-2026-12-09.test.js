'use strict';
/* Ma2 logaritmbegreppet, påfyllnad 2026-12-09 (agent/MA2_LOGARITMBEGREPPET_2026-12-09.md):
   32 kort 2.1678–2.1709, tre omskrivna uppgiftstexter och elva nya ledtrådar i äldre kort.
   Kontrollerar metadata, facit, flerval och att varje svar stämmer. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'logaritmbegreppet';
const nya = B.filter((q) => q.tillagd === 'ma2 logaritmbegreppet 2026-12-09');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const lika = (id, v) => assert.deepEqual(Q(id).rättSvar, v, id);
const nara = (id, v) => assert.ok(Math.abs(Q(id).rättSvar - v) < 1e-9, id);
const lg = Math.log10;

test('32 kort 2.1678–2.1709 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1678 + i)));
  const niv = {}, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 2, q.id); assert.deepEqual(q.kurs, ['2b', '2c'], q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
  assert.deepEqual(fam, { 'Bestämma logaritmvärden': 15, 'Logaritm som invers till exponentialfunktion': 17 });
  assert.deepEqual(nya.filter((q) => q.miniräknare).map((q) => q.id),
    ['2.1691', '2.1692', '2.1693', '2.1700', '2.1701', '2.1704', '2.1707', '2.1709']);
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|Endast svar|\.replace/;
  for (const q of nya) {
    const alt = (q.alternativ || []).map((a) => a.txt + ' ' + (a.kommentar || '')).join(' ');
    assert.doesNotMatch(q.t + q.s + q.ledtrad + alt, FORBJUDET, q.id);
    for (const k of ['t', 's', 'ledtrad']) assert.doesNotMatch(q[k], /[\u0000-\u001f]/, q.id + ': styrtecken i ' + k);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.match(q.s, /facit-svar/, q.id);
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 25, q.id + ': för kort ledtråd');
    assert.equal(q.kgInstruktion, undefined, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
});

test('svaren stämmer', () => {
  lika('2.1678', 8); lika('2.1679', -5); lika('2.1680', 0); lika('2.1681', 100000); lika('2.1682', 0.1); lika('2.1683', 9);
  lika('2.1684', -2.5); lika('2.1685', '\\(10^x=50\\)'); lika('2.1686', '\\(\\lg 1=0\\)'); lika('2.1687', 0.4); lika('2.1688', 11);
  lika('2.1689', 1); lika('2.1690', [2, 3]); assert.ok(2 < lg(350) && lg(350) < 3);
  nara('2.1691', lg(2000)); nara('2.1692', lg(40)); nara('2.1693', 10 ** 1.2);
  lika('2.1694', -2); assert.ok(Math.abs(lg(0.25) + lg(0.04) + 2) < 1e-12);
  lika('2.1695', 1.5); lika('2.1696', 1000); /* 2026-12-17: 30 dB, inte samma svar som 2.603 */ lika('2.1697', '\\(-1{,}3\\)'); lika('2.1698', 500); lika('2.1699', -6);
  nara('2.1700', 70 + 10 * lg(3)); assert.equal(Q('2.1700').svarEnhet, 'dB');
  lika('2.1701', 13); assert.equal(String(2n ** 40n).length, 13);
  lika('2.1702', 12); assert.equal(lg(144 - 44), 2);
  lika('2.1703', '\\(a=100b\\)'); nara('2.1704', 10 ** 1.5);
  lika('2.1705', 20); assert.equal(lg(20) + lg(5), 2);
  lika('2.1706', 1.857); assert.equal(Q('2.1706').tolerans, 0.001); assert.ok(Math.abs(lg(72) - 1.857) < 0.001);
  lika('2.1707', 32); assert.ok(85 + 10 * lg(31) < 100 && 85 + 10 * lg(32) >= 100);
  lika('2.1708', [0, 1]); assert.equal(Q('2.1708').svarsstruktur, 'mängd');
  lika('2.1709', 70); assert.equal(String(5n ** 100n).length, 70);
});

test('språkgranskning av äldre kort', () => {
  for (const id of ['2.186', '2.216']) assert.doesNotMatch(Q(id).t, /Endast svar|<p><\/p>/, id);
  const q = Q('2.714');
  for (const x of [q, ...(q.spelDelar || [])]) assert.doesNotMatch(String(x.t || ''), /alltså/);
  for (const id of ['2.13', '2.181', '2.184', '2.280', '2.499', '2.500', '2.558', '2.752', '2.1099', '2.1100', '2.1106']) {
    assert.match(Q(id).ledtrad, /\\\(/, id); assert.ok(Q(id).ledtrad.replace(/<[^>]+>/g, '').length >= 25, id);
  }
  assert.doesNotMatch(Q('2.500').ledtrad, /x=10\^\{-0/);
});

test('inget kort har samma svar som ett annat kort i området', () => {
  const v = (x) => JSON.stringify(x.rättSvar);
  const ovr = B.filter((x) => x.omr === OMR && x.svarstyp !== 'alternativ' && x.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ'))
    assert.deepEqual(ovr.filter((w) => w.id !== q.id && v(w) === v(q)).map((w) => w.id), [], q.id);
});
