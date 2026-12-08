'use strict';
/* Ma2 potensfunktioner, påfyllnad 2026-12-09 (agent/MA2_POTENSFUNKTIONER_2026-12-09.md):
   32 kort 2.1710–2.1741 (Ma2a), två omskrivna uppgiftstexter och 18 nya ledtrådar i äldre kort.
   Kontrollerar metadata, facit, flerval, figuren och att varje svar stämmer. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'potensfunktioner';
const nya = B.filter((q) => q.tillagd === 'ma2 potensfunktioner 2026-12-09');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const lika = (id, v) => assert.deepEqual(Q(id).rättSvar, v, id);
const nara = (id, v, tol = 1e-9) => assert.ok(Math.abs(Q(id).rättSvar - v) < tol, id + ' ' + Q(id).rättSvar);

test('32 kort 2.1710–2.1741 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1710 + i)));
  const niv = {}, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 2, q.id); assert.deepEqual(q.kurs, ['2a'], q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
  assert.deepEqual(fam, { 'Tolka och använda potensfunktioner': 22, 'Skalning med potensfunktioner': 10 });
  assert.deepEqual(nya.filter((q) => q.miniräknare).map((q) => q.id),
    ['2.1720', '2.1725', '2.1726', '2.1727', '2.1731', '2.1734', '2.1735', '2.1736', '2.1739']);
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
  lika('2.1710', 4 * 2 ** 3); lika('2.1711', 20); lika('2.1712', 2.5); lika('2.1713', 3 * Math.sqrt(16));
  lika('2.1714', '\\(y=2\\cdot3^x\\)'); lika('2.1715', 3); assert.equal(2 * 3 ** 4, 162);
  lika('2.1716', 0.75); assert.equal(0.75 * 2 ** 3, 6);
  lika('2.1717', 25); lika('2.1718', 16); lika('2.1719', '\\((2,\\,16)\\)'); assert.equal(2 * 2 ** 3, 16);
  lika('2.1720', 44.1); assert.equal(Q('2.1720').svarEnhet, 'm'); lika('2.1721', 1);
  lika('2.1722', 0.125); lika('2.1723', [2, 3]); assert.deepEqual([1, 2, 3].map((x) => 2 * x ** 3), [2, 16, 54]);
  lika('2.1724', 49); nara('2.1725', 1.8 * 4 ** 2.5); nara('2.1726', 16 / 9); nara('2.1727', Math.cbrt(50));
  lika('2.1728', -2); lika('2.1729', [4, 3]); assert.equal(4 * 2 ** 3, 32);
  assert.match(Q('2.1730').rättSvar, /minskar/);
  nara('2.1731', 72.8, 1e-9); assert.equal(Q('2.1731').svarEnhet, '%');
  lika('2.1732', [2.5, 2]); assert.equal(2.5 * 6 ** 2, 90);
  lika('2.1733', 1.2); assert.equal(Q('2.1733').svarEnhet, 'kg');
  nara('2.1734', 5 ** (5 / 3)); nara('2.1735', (1.2 ** 2.5 - 1) * 100); nara('2.1736', 4 ** (2 / 3));
  assert.ok(Math.abs(4 * Math.sqrt(4 ** (2 / 3)) - (4 ** (2 / 3)) ** 2) < 1e-9);
  lika('2.1737', 2.25); lika('2.1738', [5, 0.5]); assert.equal(5 * Math.sqrt(9), 15);
  lika('2.1739', 1350); assert.equal(Q('2.1739').svarEnhet, 'g');
  lika('2.1740', 384); assert.ok(Math.abs(6 / 2 ** 1.5 * 32 ** 1.5 - 384) < 1e-9);
  lika('2.1741', [10, 0.25]); assert.deepEqual(Q('2.1741').svarEnhet, ['kg', 'liter']);
});

test('figuren i 2.1716 har texter inom bilden och punkten (2, 6)', () => {
  const t = Q('2.1716').t;
  const vb = t.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);
  assert.ok(vb, 'viewBox');
  for (const m of t.matchAll(/<text[^>]*\bx="([-\d.]+)"[^>]*\by="([-\d.]+)"/g))
    assert.ok(+m[1] >= 0 && +m[1] <= +vb[1] && +m[2] >= 0 && +m[2] <= +vb[2], m[0]);
  assert.match(t, />\(2, 6\)</);
});

test('språkgranskning av äldre kort', () => {
  assert.doesNotMatch(Q('2.758').t, /ungefär/);
  assert.match(Q('2.1172').t, /För en funktion gäller att/);
  const ids = ['2.1171', '2.1172', '2.1173', '2.1174', '2.1175', '2.1176', '2.1177', '2.1178', '2.1181', '2.553', '2.573',
    '2.595', '2.606', '2.352', '2.277', '2.346', '2.466', '2.518'];
  const sett = new Set();
  for (const id of ids) {
    const l = Q(id).ledtrad;
    assert.match(l, /\\\(/, id); assert.ok(l.replace(/<[^>]+>/g, '').length >= 25, id);
    assert.ok(!sett.has(l), id); sett.add(l);
  }
});

test('inget kort har samma svar som ett annat kort i området', () => {
  const v = (x) => JSON.stringify(x.rättSvar);
  const ovr = B.filter((x) => x.omr === OMR && x.svarstyp !== 'alternativ' && x.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ'))
    assert.deepEqual(ovr.filter((w) => w.id !== q.id && v(w) === v(q)).map((w) => w.id), [], q.id);
});
