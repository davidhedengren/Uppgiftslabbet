'use strict';
/* Ma2 symmetrilinje_extrempunkt, påfyllnad 2026-12-08 (agent/MA2_SYMMETRILINJE_2026-12-08.md):
   32 kort 2.1454–2.1485, omskrivna texter i nio äldre uppgifter och 17 ledtrådar.
   Kontrollerar metadata, nivåer, facit, flerval och att alla svar räknas om. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'symmetrilinje_extrempunkt';
const nya = B.filter((q) => q.tillagd === 'ma2 symmetrilinje 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const lika = (id, v) => assert.deepEqual(Q(id).rättSvar, v, id);
/* Extrempunkt genom att söka i ett tätt rutnät. */
const extrem = (f, a, b, max = false) => {
  let bx = a;
  for (let i = 0; i <= 200000; i++) { const x = a + (b - a) * i / 200000; if (max ? f(x) > f(bx) : f(x) < f(bx)) bx = x; }
  return [Math.round(bx * 1000) / 1000, Math.round(f(bx) * 1e6) / 1e6];
};

test('32 kort 2.1454–2.1485 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1454 + i)));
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
  assert.deepEqual(fam, { 'Extrempunkt från nollställen': 15, 'Extrempunkt från funktionsformel': 17 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|abc-formeln|2a\)/;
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
  /* Kastfiguren har ingen skala på höjdaxeln, annars kan svaret läsas av. */
  assert.match(Q('2.1477').t, /Höjdaxeln har ingen skala/);
  assert.doesNotMatch(Q('2.1477').t, /font-size="13" text-anchor="end"/, '2.1477: inga siffror på höjdaxeln');
});

test('svaren räknas om', () => {
  lika('2.1454', (-8 + 2) / 2);
  lika('2.1455', extrem((x) => (x - 5) ** 2 + 1, 0, 10));
  lika('2.1456', extrem((x) => 6 - (x + 1) ** 2, -5, 5, true));
  lika('2.1457', (1 + 9) / 2); lika('2.1458', -14 / 2); lika('2.1460', extrem((x) => (x - 4) ** 2 - 2, 0, 8)[1]);
  lika('2.1461', (4 + 16) / 2); lika('2.1462', extrem((t) => 21 - 5 * (t - 2) ** 2, 0, 5, true)[1]);
  lika('2.1463', extrem((x) => (x + 4) ** 2, -8, 0)); lika('2.1465', extrem((x) => x * x + 4 * x, -6, 2));
  lika('2.1466', extrem((x) => x * x + 2 * x + 9, -5, 5)[1]);
  lika('2.1467', extrem((x) => -x * x + 6 * x - 4, -2, 8, true)); lika('2.1468', extrem((x) => 2 * x * x - 8 * x + 1, -2, 6));
  lika('2.1469', extrem((x) => (x + 3) * (x - 5), -5, 7)[1]); lika('2.1470', extrem((x) => -2 * (x - 1) * (x - 7), 0, 8, true)[1]);
  lika('2.1471', extrem((x) => x * (10 - x), 0, 10, true)[1]);
  lika('2.1472', -2 * 5); lika('2.1473', extrem((x) => -2 * x * x + 40 * x - 160, 0, 20, true)[1]);
  lika('2.1474', [3, -12]);
  lika('2.1476', extrem((x) => x * x - 8 * x + 7, 0, 8)[1]);
  lika('2.1477', extrem((x) => -0.05 * x * (x - 40), 0, 40, true)[1]);
  lika('2.1478', extrem((x) => 3 * (x + 1) * (x - 5), -2, 6)[1]);
  lika('2.1479', 3 + 4); assert.equal(extrem((x) => x * x - 4 * x + 7, -2, 6)[1], 3);
  lika('2.1480', extrem((x) => x * (40 - 2 * x), 0, 20, true)[1]);
  lika('2.1481', 16); assert.equal(extrem((x) => x * x + 8 * x + 16, -8, 0)[1], 0);
  lika('2.1482', 'f(x)=(x-2)^2-2'); for (const [x, y] of [[-1, 7], [5, 7], [2, -2]]) assert.equal((x - 2) ** 2 - 2, y);
  lika('2.1483', extrem((pr) => pr * (600 - 4 * pr), 0, 150, true)[0]);
  lika('2.1484', extrem((x) => x * x + (10 - x) ** 2, 0, 10)[1]);
  lika('2.1485', -6); assert.equal(0.5 * 6 * 9, 27); assert.deepEqual(extrem((x) => x * x - 6 * x, 0, 6), [3, -9]);
});

test('inget kort har samma svar som ett annat kort i området (som ma2-omgang-6)', () => {
  const v = (x) => JSON.stringify(x.rättSvar);
  const ovr = B.filter((x) => x.omr === OMR && x.svarstyp !== 'alternativ' && x.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ'))
    assert.deepEqual(ovr.filter((w) => w.id !== q.id && v(w) === v(q)).map((w) => w.id), [], q.id);
});

test('flervalens rätta svar', () => {
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('2.1459'), 'Ett största värde, 5.');
  assert.equal(ratt('2.1464'), '\\(y\\)-axeln');
  assert.equal(ratt('2.1475'), '\\(f(x)=x^2-4\\)');
});

test('språkgenomläsningen av äldre kort', () => {
  for (const id of ['2.157', '2.247', '2.319', '2.547', '2.566', '2.1065']) assert.match(Q(id).t, /^<p>Funktionen är \\\(f\(x\)=/, id);
  assert.doesNotMatch(JSON.stringify(Q('2.319')), /ges av/);
  for (const id of ['2.317', '2.504', '2.505']) assert.doesNotMatch(Q(id).t, /[Dd]essutom/, id);
  for (const q of B.filter((x) => x.omr === OMR)) assert.doesNotMatch(q.ledtrad || '', /2a\)|alltså|lodrät/, q.id);
  lika('2.317', 'f(x)=2(x-2)^2-3'); lika('2.505', -5.6);
});
