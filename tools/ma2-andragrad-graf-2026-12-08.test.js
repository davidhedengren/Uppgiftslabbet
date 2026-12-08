'use strict';
/* Ma2 andragradsfunktion_graf, påfyllnad 2026-12-08 (agent/MA2_ANDRAGRAD_GRAF_2026-12-08.md):
   32 kort 2.1390–2.1421, två omskrivna uppgiftstexter och 12 ledtrådar i äldre kort.
   Kontrollerar metadata, nivåer, facit, flerval och att alla svar räknas om. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'andragradsfunktion_graf';
const nya = B.filter((q) => q.tillagd === 'ma2 andragrad graf 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const lika = (id, v) => assert.deepEqual(Q(id).rättSvar, v, id);
const nollst = (f) => { const ut = []; for (let x = -20; x <= 20; x += 0.5) if (Math.abs(f(x)) < 1e-9) ut.push(x); return ut; };
const mangd = (id, f) => assert.deepEqual([...Q(id).rättSvar].sort((a, b) => a - b), nollst(f), id);

test('32 kort 2.1390–2.1421 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1390 + i)));
  const niv = {}, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 2, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
    assert.equal(q.miniräknare, false, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
  assert.deepEqual(fam, { 'Avläsa egenskaper ur grafen': 24, 'Bestämma formel från graf': 8 });
  assert.ok(nya.filter((q) => q.t.includes('<svg')).length >= 29, 'nästan alla kort har en graf');
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera/;
  for (const q of nya) {
    assert.doesNotMatch(q.t.replace(/<svg[\s\S]*?<\/svg>/g, '') + q.s + q.ledtrad, FORBJUDET, q.id);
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
  mangd('2.1390', (x) => (x + 2) * (x - 4));
  lika('2.1391', 5); lika('2.1392', -4); lika('2.1393', -9 + 12 + 4); lika('2.1394', [-2, 3]); lika('2.1395', (2 + 6) / 2);
  lika('2.1397', 1); lika('2.1398', [-1, -3]);
  mangd('2.1399', (x) => -x * x + 3 * x + 4);
  lika('2.1401', 0.5 * 4 - 3);
  mangd('2.1402', (x) => x * x - 2 * x - 3);
  lika('2.1403', [-3, 2]); assert.deepEqual(nollst((x) => x * x + x - 6), [-3, 2]);
  lika('2.1404', [-1, -2]); lika('2.1405', [-2, 8]);
  mangd('2.1406', (x) => (x * x - 2) - (-x * x + 6));
  lika('2.1407', (1 - 3) ** 2 - 1); lika('2.1408', [4.5, 1]); lika('2.1409', 6 / -3); lika('2.1410', 0);
  mangd('2.1411', (x) => x * x + 2 * x - 5 + 2);
  lika('2.1412', [-2, 8, 0]); assert.equal(-2 * 4 + 16, 8);
  lika('2.1413', 6 / ((-1 + 3) * (-1 - 1)));
  lika('2.1414', [-1, 2]); assert.deepEqual(nollst((x) => x * x - 1 - (x + 1)), [-1, 2]);
  lika('2.1415', [0.5, -2]);
  lika('2.1417', [2, -4, -6]); assert.deepEqual(nollst((x) => 2 * x * x - 4 * x - 6), [-1, 3]);
  lika('2.1418', 25 - 20 + 1);
  lika('2.1419', [1, 0.5 * 3 * -3]);
  lika('2.1420', 0.5 * 4 * 4);
  lika('2.1421', [7, 11]);
});

test('inget kort har samma svar som ett annat kort i området (som ma2-omgang-6)', () => {
  const v = (x) => JSON.stringify(x.rättSvar);
  const ovr = B.filter((x) => x.omr === OMR && x.svarstyp !== 'alternativ' && x.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ'))
    assert.deepEqual(ovr.filter((w) => w.id !== q.id && v(w) === v(q)).map((w) => w.id), [], q.id);
});

test('flervalens rätta svar', () => {
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('2.1396'), '\\(a\\lt 0\\)');
  assert.equal(ratt('2.1400'), 'växande');
  assert.equal(ratt('2.1416'), '\\(a\\lt 0\\) och \\(c\\lt 0\\)');
});

test('språkgenomläsningen av äldre kort', () => {
  assert.match(Q('2.310').t, /^<p>Figuren visar grafen till en andragradsfunktion\.<\/p>/);
  assert.ok(Q('2.694').t.indexOf('</svg>') < Q('2.694').t.indexOf('a) Bestäm'), '2.694: figuren före frågorna');
  for (const q of B.filter((x) => x.omr === OMR)) assert.doesNotMatch(q.ledtrad || '', /alltså|vågrät/, q.id);
  lika('2.142', ['-3', '1']); lika('2.310', [[-2, 4], 1]);
});
