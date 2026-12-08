'use strict';
/* Ma3c/Ma3b naturliga logaritmer, påfyllnad 2026-12-08 (agent/MA3_NATURLIGA_LOGARITMER_2026-12-08.md):
   32 kort 2.1506–2.1537, två omskrivna uppgiftstexter och sju nya ledtrådar. Kontrollerar metadata, nivåer,
   facit, flerval, att talsvar räknas om och att uttryckssvaren är lösningar till ekvationerna. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 naturliga_logaritmer 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === 'naturliga_logaritmer'); assert.ok(t, id); return t; };
const { exp, log: ln, E } = Math;
const varde = (s) => Function('return ' + s.replace(/\^/g, '**').replace(/ln\(/g, 'Math.log(').replace(/\be\b/g, 'Math.E'))();
const nara = (id, v) => { const q = Q(id); assert.ok(Math.abs(q.rättSvar - v) <= Math.max(q.tolerans, 1e-9) + 1e-9, `${id}: ${q.rättSvar} ≠ ${v}`); };
const lika = (a, b, id) => assert.ok(Math.abs(a - b) < 1e-9, `${id}: ${a} ≠ ${b}`);

test('32 kort 2.1506–2.1537 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1506 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'naturliga_logaritmer', q.id);
    assert.equal(q.kap, 2, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Naturliga logaritmer och ekvationer': 14, 'Logaritmlagarna': 10, 'ln x som invers till e^x': 8 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|ges av|abc-formeln/;
  for (const q of nya) {
    assert.doesNotMatch(q.t, FORBJUDET, q.id);
    assert.doesNotMatch(q.ledtrad, FORBJUDET, q.id);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 25, q.id + ': för kort ledtråd');
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar, q.id);
    }
  }
});

test('talsvaren räknas om', () => {
  nara('2.1506', ln(5)); nara('2.1507', 5 + 2); nara('2.1509', 1); nara('2.1511', 12 / 3);
  nara('2.1515', 3 * 0.693); nara('2.1517', exp(2 * ln(3)));
  nara('2.1518', ln(10 / 40) / -0.25); nara('2.1521', ln(2) / 0.04); nara('2.1522', ln(E ** 2 * 3) - ln(3));
  nara('2.1524', 20 / 4); nara('2.1525', Math.sqrt(49)); nara('2.1526', (1 + 1) / 2);
  nara('2.1529', ln(0.5) / -0.0866); nara('2.1530', ln(28 / 70) / -0.05); nara('2.1531', ln(1.5) / ln(1.03));
  nara('2.1532', ln(4) / 0.5); nara('2.1533', 2); nara('2.1536', ln(100) / (ln(10) / 4)); nara('2.1537', 4);
  lika(80 * exp(-0.3 * Q('2.1532').rättSvar), 2 * 10 * exp(0.2 * Q('2.1532').rättSvar), '2.1532');
  lika(ln(4) + ln(9), 2 * ln(6), '2.1537');
});

test('uttryckssvaren löser ekvationerna', () => {
  lika(ln(varde(Q('2.1508').rättSvar)), -1, '2.1508');
  lika(5 * exp(varde(Q('2.1513').rättSvar)), 35, '2.1513');
  lika(varde(Q('2.1514').rättSvar), ln(24) - ln(3), '2.1514');
  const x19 = varde(Q('2.1519').rättSvar); lika(exp(2 * x19), 3 * exp(x19), '2.1519');
  lika(2 ** varde(Q('2.1520').rättSvar), E ** 3, '2.1520');
  lika(varde(Q('2.1523').rättSvar), 2 * ln(3) + ln(5) - ln(15), '2.1523');
  lika(ln(varde(Q('2.1527').rättSvar) + 3), 2, '2.1527');
  const x34 = varde(Q('2.1534').rättSvar); lika(2 ** x34, 3 ** (x34 - 1), '2.1534');
  assert.equal(Q('2.1535').svarsstruktur, 'mängd');
  for (const s of Q('2.1535').rättSvar) { const x = varde(s); lika(exp(x) + 2 * exp(-x), 3, '2.1535 ' + s); }
});

test('flervalens rätta svar', () => {
  const r = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(r('2.1510'), 'Mellan 2 och 3');
  assert.match(r('2.1512'), /\\ln6/);
  assert.match(r('2.1516'), /\\ln5\+\\ln x/);
  assert.match(r('2.1528'), /\\ln x/);
});

test('språkgenomläsningen av äldre kort', () => {
  assert.match(Q('2.144').t, /där \\\(t\\\) är tiden i timmar/);
  assert.match(Q('2.149').t, /kr, där \\\(t\\\) är tiden i år/);
  for (const id of ['2.44', '2.48', '2.52', '2.144', '2.149', '2.234', '2.16']) {
    assert.doesNotMatch(Q(id).ledtrad, /Målet är först|Först när exponentialtermen|Tänk så här|Viktigt steg|alltså/, id);
  }
  assert.equal(new Set(['2.44', '2.48', '2.52'].map((id) => Q(id).ledtrad)).size, 3);
  for (const id of ['2.144', '2.149', '2.234']) assert.match(Q(id).ledtrad, /N\^\{\\prime\}|V\^\{\\prime\}/, id);
});
