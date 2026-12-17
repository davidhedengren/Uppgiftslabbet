'use strict';
/* Ma3c/Ma3b kontinuitet, påfyllnad 2026-12-08 (agent/MA3_KONTINUITET_2026-12-08.md):
   32 kort 1.1432–1.1463, omskrivna uppgiftstexter (”dessutom”, ”Funktionen definieras av” m.m.) och 22 nya ledtrådar.
   Kontrollerar metadata, nivåer, facit, flerval och räknar om alla svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 kontinuitet 2026-12-08');
const FLYTT_1217 = new Set(['1.927', '1.1442', '1.1447', '1.1592', '1.1611']); // 2026-12-17: vänster- och högergränsvärden flyttade till deriverbarhet, nivå 3 (tools/mato1-kontinuitet-ensidiga-2026-12-17.py)
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === (FLYTT_1217.has(id) ? 'deriverbarhet' : 'kontinuitet')); assert.ok(t, id); return t; };
const lika = (id, v) => { const q = Q(id); assert.ok(Math.abs(q.rättSvar - v) <= Math.max(q.tolerans || 0, 1e-6), `${id}: ${q.rättSvar} ≠ ${v}`); };
const gr = (f, a) => (f(a - 1e-7) + f(a + 1e-7)) / 2;

test('32 kort 1.1432–1.1463 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1432 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, FLYTT_1217.has(q.id) ? 'deriverbarhet' : 'kontinuitet', q.id);
    assert.equal(q.kap, FLYTT_1217.has(q.id) ? 3 : 1, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    assert.equal(q.miniräknare, false, q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  // 2026-12-17: 1.1442 (nivå 1) och 1.1447 (nivå 2) ligger på nivå 3 i deriverbarhet.
  assert.deepEqual(niv, { 1: 10, 2: 11, 3: 7, 4: 4 }); // 2026-12-17: tillämpningar minst nivå 2 (tools/mato1-gransvarde-utan-e-2026-12-17.py)
  assert.deepEqual(fam, { 'Kontinuitet och hål i grafer': 14, 'Bestämma parametrar för kontinuitet': 16, 'Vänster- och högergränsvärden': 2 });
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
  lika('1.1432', 1 + 3); lika('1.1433', 0.5 * 3 + 0.5); lika('1.1435', 5);
  lika('1.1437', 0 + 4); lika('1.1438', 0.5 * 4 - 2 + 3); lika('1.1439', 3 - 2); lika('1.1440', 9); lika('1.1441', 7);
  lika('1.1444', 2 * 500 - 1.5 * 500); lika('1.1445', gr((x) => (2 * x * x - 8) / (x + 2), -2));
  lika('1.1446', -((-1) ** 2 - 3 - 1)); assert.deepEqual(Q('1.1447').rättSvar, [2, 4]);
  assert.deepEqual(Q('1.1448').rättSvar, [2, 5]); assert.equal(Q('1.1448').svarsstruktur, 'mängd');
  lika('1.1450', 12 / 4); lika('1.1451', gr((x) => (x * x - 4 * x) / x, 0)); lika('1.1452', 0.5 * 8 ** 2 - 8 * 8); /* nya tal 2026-12-17 */
  lika('1.1453', -2); assert.ok(Number.isFinite(gr((x) => (x + 2) / (x * x - 4), -2)));
  lika('1.1454', 4); assert.equal(4 + 3, 2 * 4 - 1);
  assert.deepEqual(Q('1.1455').rättSvar, [5, 3]);
  lika('1.1456', gr((x) => (x * x + x - 6) / (x * x - 4), 2));
  assert.deepEqual(Q('1.1457').rättSvar, [9, 6]); assert.ok(Math.abs(gr((x) => (x * x - 9) / (x - 3), 3) - 6) < 1e-6);
  assert.deepEqual([...Q('1.1458').rättSvar].sort((a, b) => a - b), [-1, 4]);
  for (const cc of Q('1.1458').rättSvar) assert.equal(cc * cc - 4, 3 * cc);
  const f = (x) => x ** 3 - 3 * x + 1; let byten = 0;
  for (let x = -2; x < 2; x += 0.001) if (Math.sign(f(x)) !== Math.sign(f(x + 0.001))) byten++;
  lika('1.1459', byten);
  assert.deepEqual(Q('1.1460').rättSvar, [5, -1]); assert.ok(Math.abs(gr((x) => (x * x + 5 * x + 6) / (x + 3), -3) + 1) < 1e-6);
  lika('1.1462', gr((x) => (x * x - 3 * x + 2) / (x * x - 1), 1));
  assert.deepEqual([...Q('1.1463').rättSvar].sort(), [0, 1]);
});

test('flervalen har rätt svar och figurerna finns', () => {
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.match(ratt('1.1434'), /^Nej, portot hoppar/); assert.match(ratt('1.1436'), /^Ja, båda uttrycken ger 6/);
  assert.match(ratt('1.1442'), /finns inte/); assert.equal(ratt('1.1443'), 'Graf C');
  assert.match(ratt('1.1449'), /minst en lösning/); assert.match(ratt('1.1461'), /För alla värden/);
  for (const id of ['1.1432', '1.1433', '1.1438', '1.1439', '1.1443', '1.1447', '1.1448']) assert.match(Q(id).t, /<svg/, id);
});

test('äldre uppgiftstexter och ledtrådar är omskrivna', () => {
  const omr = B.filter((q) => q.omr === 'kontinuitet');
  for (const q of omr) {
    assert.doesNotMatch(q.t, /[Dd]essutom|definieras av|är definierad av|Den styckvis|Zooma|Hitta flera/, q.id);
    assert.doesNotMatch(q.ledtrad || '', /Tänk så här|Viktigt steg|Begrepp:|dessutom|i den aktuella punkten/, q.id);
  }
});
