'use strict';
/* Ma2 nollproduktmetoden, påfyllnad 2026-12-08 (agent/MA2_NOLLPRODUKT_2026-12-08.md):
   32 kort 2.1326–2.1357, två omskrivna uppgiftstexter, 15 ledtrådar och tre felkommentarer i äldre kort.
   Kontrollerar metadata, nivåer, facit, flerval och att alla svar räknas om. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'nollproduktmetoden';
const nya = B.filter((q) => q.tillagd === 'ma2 nollproduktmetoden 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
/* Alla lösningar med halvtalssteg i [-30, 30] */
const losn = (f) => { const ut = []; for (let x = -30; x <= 30; x += 0.5) if (Math.abs(f(x)) < 1e-9) ut.push(x); return ut; };
const mangd = (id, f) => { const q = Q(id); assert.equal(q.svarsstruktur, 'mängd', id);
  assert.deepEqual([...q.rättSvar].sort((a, b) => a - b), losn(f), id); assert.equal(q.antalSvar, q.rättSvar.length, id); };

test('32 kort 2.1326–2.1357 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1326 + i)));
  const niv = {}, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id);
    assert.equal(q.kap, 2, q.id);
    assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 3) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/1/0', q.id); }
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
    if (q.traningsniva === 5) { assert.equal(q.niva, 'A', q.id); assert.equal(q.poang, '0/1/2', q.id); }
    assert.equal(q.miniräknare, false, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
  assert.deepEqual(fam, { 'Nollproduktmetoden i faktoriserad form': 15, 'Faktorisera och lösa med nollproduktmetoden': 17 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera/;
  for (const q of nya) {
    assert.doesNotMatch(q.t + q.s, FORBJUDET, q.id);
    assert.doesNotMatch(q.ledtrad, FORBJUDET, q.id);
    assert.doesNotMatch(q.s, /abc-formel|4ac/, q.id);
    for (const k of ['t', 's', 'ledtrad']) assert.doesNotMatch(q[k], /[\u0000-\u001f]/, q.id + ': styrtecken i ' + k);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.match(q.s, /facit-svar/, q.id);
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 25, q.id + ': för kort ledtråd');
    if (q.t.includes('<svg')) assert.match(q.t, /aria-label="/, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
});

test('svaren räknas om', () => {
  mangd('2.1327', (x) => (x + 1) * (x - 2));
  mangd('2.1328', (x) => -2 * (x + 7) * (x - 1));
  assert.equal(Q('2.1329').rättSvar, -3);
  mangd('2.1330', (x) => 7 * x + x * x);
  mangd('2.1331', (x) => x * x - 8 * x);
  assert.equal(Q('2.1332').rättSvar, 3);
  mangd('2.1334', (x) => (x - 1.5) * (x + 2.5));
  mangd('2.1335', (x) => (x - 5) * (x + 1) * (x + 3));
  mangd('2.1336', (x) => (10 - 2 * x) * (x + 3));
  mangd('2.1337', (x) => x * x - 49);
  mangd('2.1338', (x) => 4 * x * x - 20 * x);
  mangd('2.1339', (x) => x * (2 * x - 1) - 3 * x);
  mangd('2.1340', (x) => (x + 4) * (x - 1) - 6 * (x + 4));
  mangd('2.1342', (x) => x ** 3 + 5 * x * x);
  assert.equal(Q('2.1343').rättSvar, 0.5 / 0.05);
  assert.equal(Q('2.1344').rättSvar, 7); assert.equal(7 * (7 - 4), 3 * 7);
  mangd('2.1345', (x) => (x + 2) ** 2 - (x + 2));
  assert.equal(Q('2.1346').rättSvar, 2 * 3);
  mangd('2.1348', (x) => x ** 4 - 16 * x * x);
  mangd('2.1349', (x) => (x - 3) * (x + 1) - (x - 3));
  assert.equal(Q('2.1350').rättSvar, -2);
  assert.deepEqual(Q('2.1351').rättSvar, [6, 0]); assert.equal(36 - 6 * 6, 0);
  mangd('2.1352', (x) => (2 * x - 1) ** 2 - (2 * x - 1) * (x + 3));
  mangd('2.1353', (x) => (x - 1) * (x + 2) - (x - 1) * (x + 2) * (x - 4));
  mangd('2.1354', (x) => x ** 3 - 25 * x);
  mangd('2.1355', (x) => x * x * (x - 3) - 4 * (x - 3));
  assert.equal(Q('2.1357').rättSvar, 2);
  assert.deepEqual(losn((x) => (x - 2) * (x - 3) - (x - 2) * (2 * x - 5)), [2]);
});

test('inget kort har samma svar som ett annat kort i området (som ma2-omgang-6)', () => {
  const v = (x) => JSON.stringify(x.rättSvar);
  const ovr = B.filter((x) => x.omr === OMR && x.svarstyp !== 'alternativ' && x.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ'))
    assert.deepEqual(ovr.filter((w) => w.id !== q.id && v(w) === v(q)).map((w) => w.id), [], q.id);
});

test('flervalens rätta svar', () => {
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('2.1326'), '\\((x-3)(x+4)=0\\)');
  assert.equal(ratt('2.1333'), '\\(4\\)');
  assert.equal(ratt('2.1341'), '\\(y=(x+1)(x-3)\\)');
  assert.equal(ratt('2.1347'), '\\(x=0\\)');
  assert.match(ratt('2.1356'), /a\\gt 0\\\) och \\\(a\\ne 9/);
});

test('språkgenomläsningen av äldre kort', () => {
  assert.match(Q('2.126').t, /Skriv ekvationen i faktoriserad form/);
  assert.doesNotMatch(Q('2.729').t, /egentligen/);
  const mall = /^<p>(Sätt varje faktor lika med (noll|0)\.|Bryt ut x först\.|Bryt ut 5t\.|När är en produkt lika med noll\?)<\/p>$/;
  for (const q of B.filter((x) => x.omr === OMR)) assert.doesNotMatch(q.ledtrad || '', mall, q.id);
  for (const a of Q('2.1148').alternativ) if (!a.ratt) assert.ok(a.kommentar.length >= 20, '2.1148');
  // svaren är oförändrade
  assert.deepEqual(Q('2.729').rättSvar, [1, 2, 4]); assert.equal(Q('2.126').rättSvar, '\\((x+2)(x-7)=0\\)');
});
