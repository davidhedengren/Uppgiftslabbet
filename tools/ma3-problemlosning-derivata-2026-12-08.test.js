'use strict';
/* Ma3c/Ma3b problemlösning med derivata, påfyllnad 2026-12-08 (agent/MA3_PROBLEMLOSNING_DERIVATA_2026-12-08.md):
   32 kort 3.1433–3.1464, omskrivna uppgiftstexter (2.351, 3.111, 2.723, 3.444, 3.459, 2.552, 3.1247, 3.1187)
   och nya ledtrådar. Kontrollerar metadata, nivåer, facit, flerval och räknar om alla svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 problemlosning_derivata 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === 'problemlosning_derivata'); assert.ok(t, id); return t; };
const lika = (id, v) => { const q = Q(id); assert.ok(Math.abs(q.rättSvar - v) <= Math.max(q.tolerans || 0, 1e-6), `${id}: ${q.rättSvar} ≠ ${v}`); };
const D = (f, x) => (f(x + 1e-6) - f(x - 1e-6)) / 2e-6;

test('32 kort 3.1433–3.1464 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '3.' + (1433 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'problemlosning_derivata', q.id);
    assert.equal(q.kap, 3, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    assert.equal(q.miniräknare, false, q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Tolka derivata i modeller': 11, 'Rörelse och hastighet': 10, 'Tangenter och bevis': 11 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|ges av|abc-formeln|mellanliggande|markera/;
  for (const q of nya) {
    assert.doesNotMatch(q.t, FORBJUDET, q.id);
    assert.doesNotMatch(q.ledtrad, FORBJUDET, q.id);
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
  lika('3.1434', D((t) => 20 * t - 2 * t * t, 0));
  lika('3.1435', D((t) => t * t / 2 + 2, 2));
  lika('3.1436', 5); lika('3.1437', D((t) => 4 * t + 1, 5));
  lika('3.1438', 180); lika('3.1440', D((t) => 4.9 * t * t, 3)); lika('3.1441', 12 * 5);
  lika('3.1442', 3); lika('3.1443', D((t) => 30 - 5 * t * t, 1));
  lika('3.1445', 3); assert.ok(Math.abs(D((t) => t ** 3 - 3 * t * t, 3) - 9) < 1e-6);
  lika('3.1446', 0.8); assert.ok(Math.abs(D((t) => 1.5 + 12 * t - 5 * t * t, 0.8) - 4) < 1e-6);
  lika('3.1447', D((t) => 3 * t - 0.25 * t * t, 4));
  lika('3.1448', D((t) => 6 * t * t + 2 * t, 2)); // s''(t) = derivatan av s'(t) = 6t² + 2t
  const k = D((x) => x * x - 3 * x, 4); lika('3.1449', (16 - 12) - k * 4);
  assert.deepEqual(Q('3.1450').rättSvar, [2, -16]); assert.equal(Q('3.1450').svarsstruktur, 'ordnad');
  lika('3.1451', 2); lika('3.1453', 8); lika('3.1454', 10); lika('3.1455', 8 + 10);
  lika('3.1456', 11 - 18); lika('3.1457', -D((t) => 15 + 10 * t - 5 * t * t, 3));
  lika('3.1458', 14 * 28); lika('3.1459', 2.5 * 5 / 2); lika('3.1460', 75);
  lika('3.1461', -2); lika('3.1462', 4); lika('3.1463', 20 + 4 + 4); lika('3.1464', 2 * 3 * (27 - 9));
  // största värden kontrolleras numeriskt
  const max = (f, a, b) => { let m = -Infinity; for (let x = a; x <= b; x += 0.001) m = Math.max(m, f(x)); return m; };
  assert.ok(Math.abs(max((x) => x * (40 - 2 * x), 0, 20) - 200) < 1e-3);
  assert.ok(Math.abs(max((x) => 2 * x * (27 - x * x), 0, 5.1) - 108) < 1e-3);
  assert.ok(Math.abs(max((p) => p * (300 - 2 * p), 0, 150) - 75 * 150) < 1e-2);
});

test('flervalen har rätt svar och figurerna finns', () => {
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.match(ratt('3.1433'), /ökar volymen med 15 cm³ per minut/);
  assert.equal(ratt('3.1439'), 'I punkten \\(C\\)');
  assert.match(ratt('3.1444'), /0,6 liter per mil/);
  assert.equal(ratt('3.1452'), '\\(y=2x-1\\)');
  for (const id of ['3.1435', '3.1439', '3.1447', '3.1458', '3.1464']) assert.match(Q(id).t, /<svg/, id);
  assert.equal(Q('3.1455').kgInstruktion, 'Svara med klockslaget i hela timmar, till exempel 13.');
});

test('äldre uppgiftstexter är omskrivna', () => {
  const omr = B.filter((q) => q.omr === 'problemlosning_derivata');
  for (const q of omr) assert.doesNotMatch(q.t, /ges av|relevanta|produktionsmodell|Utvärdera|ungefär/, q.id);
  for (const q of omr) assert.doesNotMatch(q.ledtrad || '', /sammanlagd|Tänk/, q.id);
});
