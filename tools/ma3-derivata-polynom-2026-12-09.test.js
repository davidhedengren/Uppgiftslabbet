'use strict';
/* Ma3c derivata_polynom, påfyllnad 2026-12-09 (agent/MA3_DERIVATA_POLYNOM_2026-12-09.md):
   32 kort 2.1570–2.1601. Kontrollerar metadata, nivåer, facit, flerval och att alla svar räknas om. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 derivata_polynom 2026-12-09');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === 'derivata_polynom'); assert.ok(t, id); return t; };
const P = (...k) => (x) => k.reduce((s, a) => s * x + a, 0);
const d = (f, x, h = 1e-6) => (f(x + h) - f(x - h)) / (2 * h);
const noll = (f, xs) => xs.every((x) => Math.abs(d(f, x)) < 1e-5);
const svar = (id) => Q(id).rättSvar;

test('32 kort 2.1570–2.1601 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1570 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'derivata_polynom', q.id);
    assert.equal(q.kap, 2, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Lösa ekvationer med derivata': 13, 'Derivatans tecken': 9, 'Parameterproblem med derivata': 10 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|abc-formeln/;
  for (const q of nya) {
    assert.doesNotMatch(q.t + q.s, FORBJUDET, q.id);
    assert.doesNotMatch(q.ledtrad, FORBJUDET, q.id);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 25, q.id + ': för kort ledtråd');
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
});

test('svaren räknas om', () => {
  assert.ok(noll(P(2, -16, 0), [svar('2.1570')]));
  assert.ok(noll(P(3, 12, 0), [svar('2.1571')]));
  assert.ok(4 * 1 - 8 < 0 && svar('2.1572') === 'Avtagande');
  assert.ok(Math.abs(d(P(1, -10, 0), 2) - svar('2.1573')) < 1e-6);
  { const b = svar('2.1574'); assert.ok(noll(P(1, b, 0), [2])); }
  assert.ok(noll(P(1, 2, -3), [svar('2.1575')]));
  assert.deepEqual(svar('2.1576'), [-2, 2]); assert.ok(noll(P(1, 0, -12, 0), svar('2.1576')));
  assert.ok(noll(P(5, -20, 3), [svar('2.1578')]));
  { const k = svar('2.1579'); assert.ok(Math.abs(d(P(1, k, 0), 0) - 5) < 1e-6); }
  assert.ok(Math.abs(d(P(1, 3, 0), -3) - svar('2.1580')) < 1e-6);
  assert.ok(noll(P(1, 0, -3, 0), [1]) && svar('2.1581').includes('x=1'));
  assert.ok(noll(P(1, -3, -24, 0), svar('2.1582')) && svar('2.1582').length === 2);
  assert.ok(noll(P(2, 3, -36, 0), svar('2.1583')) && svar('2.1583').length === 2);
  assert.ok(noll(P(1, 0, -18, 0, 0), svar('2.1584')) && svar('2.1584').length === 3);
  assert.ok((3 - 1) * (3 - 5) < 0 && svar('2.1586') === 'Avtagande');
  { const a = svar('2.1587'); assert.ok(noll(P(1, a, 0, 0), [2])); }
  { const [a, b] = svar('2.1588'); for (const x of [0.5, 2, -3]) assert.ok(Math.abs(d(P(a, 0, b, 0), x) - (12 * x * x - 5)) < 1e-5); }
  for (const x of svar('2.1589')) assert.ok(Math.abs(d(P(1, 0, -3, 0), x) - 24) < 1e-5);
  { const x = svar('2.1590'); assert.ok(Math.abs(2 * x - (4 - 2 * x)) < 1e-12); }
  { const [b, cc] = svar('2.1592'); assert.equal(P(1, b, cc)(0), 2); assert.ok(noll(P(1, b, cc), [3])); }
  { const [a, b] = svar('2.1593'); assert.ok(noll(P(1, a, b, 0), [-1, 2])); }
  { const [a, b] = svar('2.1594'), f = P(2, -9, 12, 0); assert.ok(noll(f, [a, b]) && d(f, (a + b) / 2) < 0 && d(f, b + 1) > 0); }
  { const x = svar('2.1595'), f = P(1, -6, 9, 0); assert.ok(Math.abs(d(f, x) + 3) < 1e-5); for (const t of [0, 1, 3, 5]) assert.ok(d(f, t) > -3); }
  { const k = svar('2.1596'); assert.ok(noll(P(k, 0, -3, 0), [2])); }
  for (const x of svar('2.1597')) assert.ok(Math.abs(d(P(1, -3, 0, 0), x) - 9) < 1e-5);
  { const [a, b] = svar('2.1598'), f = P(a, b, 0, 0); assert.equal(f(2), -4); assert.ok(noll(f, [2])); }
  { const k = svar('2.1599'), x = -1; assert.ok(Math.abs(d(P(1, 4, 3), x) - 2) < 1e-6 && P(1, 4, 3)(x) === 2 * x + k); }
  { const a = svar('2.1600'), f = P(1, 0, -3 * a, 0); assert.ok(noll(f, [-3, 3]) && d(f, 0) < 0 && d(f, 3.5) > 0); }
  { const k = svar('2.1601'); assert.equal(12 * 12 - 4 * 3 * k, 0); }
});

test('flervalens rätta svar', () => {
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('2.1577'), '\\(f(x)=x^2-4x\\)');
  assert.equal(ratt('2.1585'), '\\(-2\\lt x\\lt 2\\)');
  assert.equal(ratt('2.1591'), '\\(x\\gt3\\)');
});
