'use strict';
/* Ma3c/Ma3b rationella ekvationer, påfyllnad 2026-12-08 (agent/MA3_RATIONELLA_EKVATIONER_2026-12-08.md):
   32 kort 1.1464–1.1495, omskrivna uppgiftstexter (1.120, 1.123, 1.126, 1.129, 1.153, 1.207, 1.256, 1.492, 1.509,
   1.510, 1.557, 1.558) och 23 nya ledtrådar. Kontrollerar metadata, nivåer, facit, flerval och räknar om alla svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 rationella_ekvationer 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === 'rationella_ekvationer'); assert.ok(t, id); return t; };
const lika = (id, v) => { const q = Q(id); assert.ok(Math.abs(q.rättSvar - v) <= Math.max(q.tolerans || 0, 1e-9), `${id}: ${q.rättSvar} ≠ ${v}`); };
const losning = (id, f) => { for (const x of [].concat(Q(id).rättSvar)) assert.ok(Math.abs(f(x)) < 1e-9, `${id}: x = ${x}`); };
const mangd = (id, v) => assert.deepEqual([...Q(id).rättSvar].sort((a, b) => a - b), [...v].sort((a, b) => a - b), id);

test('32 kort 1.1464–1.1495 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1464 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'rationella_ekvationer', q.id);
    assert.equal(q.kap, 1, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    assert.equal(q.miniräknare, false, q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Lösa rationella ekvationer': 18, 'Rationella uttryck i problemlösning': 14 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|ges av|abc-formeln|mellanliggande|markera|förbjud/;
  for (const q of nya) {
    assert.doesNotMatch(q.t, FORBJUDET, q.id);
    assert.doesNotMatch(q.ledtrad, FORBJUDET, q.id);
    assert.doesNotMatch(q.s, /förbjud/, q.id);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 25, q.id + ': för kort ledtråd');
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) { assert.ok(a.kommentar, q.id); assert.doesNotMatch(a.kommentar, FORBJUDET, q.id); }
    }
  }
});

test('talsvaren räknas om', () => {
  losning('1.1464', (x) => 6 / x - 3); losning('1.1465', (x) => 10 / (x - 3) - 5);
  losning('1.1466', (x) => x / (x + 3)); losning('1.1467', (x) => (x - 4) / (x + 1));
  lika('1.1468', 5); losning('1.1469', (x) => 6 / (x - 1) - 3);
  lika('1.1471', 120 / 1.5); lika('1.1472', 3600 / 150); lika('1.1473', 1 / 6); lika('1.1474', (300 + 400) / 10);
  mangd('1.1475', [3, -3]);
  losning('1.1476', (x) => (x + 2) / (x - 1) - (x + 5) / (x + 1)); losning('1.1477', (x) => 1 / x + 1 / (2 * x) - 1 / 4);
  mangd('1.1478', [2, 3]); losning('1.1478', (x) => x + 6 / x - 5);
  mangd('1.1481', [2, -2]); losning('1.1481', (x) => 3 / (x + 1) - (x - 1));
  mangd('1.1482', [1, -3]); losning('1.1482', (x) => 4 / (x + 1) - (x + 1));
  losning('1.1483', (x) => 2 / (2 + x) - 0.25); losning('1.1484', (v) => 30 / (v - 2) - 3);
  losning('1.1485', (x) => 1 / 30 + 1 / x - 1 / 12); losning('1.1486', (x) => (2000 + 30 * x) / x - 50);
  losning('1.1487', (x) => 1 / (x - 2) + 3 / (x + 2) - 12 / (x * x - 4));
  losning('1.1488', (x) => x / (x - 2) - 1 / x - 2 / (x * (x - 2)));
  losning('1.1489', (x) => (3 + x) / (12 + x) - 0.4); losning('1.1490', (v) => 120 / (60 / 40 + 60 / v) - 48);
  mangd('1.1491', [2, 0.5]); losning('1.1491', (x) => x + 1 / x - 2.5);
  lika('1.1492', -4); assert.equal((-4 + 12) / 2, 4);
  losning('1.1493', (x) => (x + 4) / (x - 1) - 2 / (x + 1) - 10 / (x * x - 1));
  losning('1.1494', (x) => 1 / x + 1 / (x + 6) - 1 / 4);
  mangd('1.1495', [-1, 0]);
  // k = −1 och k = 0 ger exakt en lösning till k/x = x − 2; k = 3 ger två
  const antal = (k) => [-1, 0, 1, 2, 3, 1 + Math.sqrt(1 + Math.max(k, -1)), 1 - Math.sqrt(1 + Math.max(k, -1))]
    .filter((x, i, a) => a.indexOf(x) === i && x !== 0 && Math.abs(k / x - (x - 2)) < 1e-9).length;
  assert.equal(antal(-1), 1); assert.equal(antal(0), 1); assert.equal(antal(3), 2);
});

test('flervalen har rätt svar och figurerna finns', () => {
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('1.1470'), '\\(x=2\\)'); assert.equal(ratt('1.1479'), 'Ekvationen saknar lösning.');
  assert.equal(ratt('1.1480'), '\\(3x=5(x-2)\\)');
  for (const id of ['1.1469', '1.1482']) assert.match(Q(id).t, /<svg/, id);
});

test('äldre uppgiftstexter och ledtrådar är omskrivna', () => {
  const omr = B.filter((q) => q.omr === 'rationella_ekvationer');
  for (const q of omr) {
    assert.doesNotMatch(q.t, /[Dd]essutom|ges av|Zooma|kontrollera att lösningen är tillåten|är inte tillåtet/, q.id);
    assert.doesNotMatch(q.ledtrad || '', /Tänk så här|Viktigt steg|förbjud|alltså|Definitionsmängden hör/, q.id);
  }
  assert.match(B.find((q) => q.id === '1.207').t, /För vilka värden på/);
});
