'use strict';
/* Ma3c/Ma3b ändringskvoter, påfyllnad 2026-12-08 (agent/MA3_ANDRINGSKVOTER_2026-12-08.md):
   32 kort 2.1442–2.1473 och tio omskrivna äldre kort. Kontrollerar metadata, nivåer, facit och flerval, och alla
   talsvar räknas om från uppgiftens egna data. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 andringskvoter 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === 'andringskvoter'); assert.ok(t, id); return t; };
const kvot = (F, a, b) => (F(b) - F(a)) / (b - a);
const nara = (id, v) => assert.ok(Math.abs(Q(id).rättSvar - v) < 1e-9, id + ': ' + Q(id).rättSvar + ' ≠ ' + v);

test('32 kort 2.1442–2.1473 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1442 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'andringskvoter', q.id);
    assert.equal(q.kap, 2, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    if (q.svarstyp === 'alternativ') assert.equal(q.miniräknare, false, q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Förändringskvot och sekantens lutning': 13, 'Förändring ur grafer, tabeller och sammanhang': 8,
    'Genomsnittlig förändringshastighet i sammanhang': 11 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|abc-formeln/;
  for (const q of nya) {
    assert.match(q.s, /facit-steglista/, q.id);
    const steg = [...q.s.matchAll(/<li>([\s\S]*?)<\/li>/g)];
    assert.ok(steg.length >= 2, q.id);
    for (const m of steg) assert.match(m[1], /^<p class="facit-rubrik">/, q.id);
    assert.ok(steg.some((m) => /^<p class="facit-rubrik">[^]*?\\\(/.test(m[1])), q.id + ': formel i en rubrik');
    assert.doesNotMatch(q.t + q.s + q.ledtrad, FORBJUDET, q.id);
    assert.doesNotMatch(q.t, /decimal|Svara som|Svara med|Ange med|svarsfält/i, q.id);
    for (const m of (q.t + q.s + q.ledtrad).matchAll(/\\\(([\s\S]*?)\\\)/g)) assert.doesNotMatch(m[1], /[<>]/, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar, q.id);
    }
  }
  assert.equal(new Set(nya.map((q) => q.s)).size, nya.length, 'inga identiska facit');
  assert.equal(nya.filter((q) => /<svg/.test(q.t)).length, 5, 'fem kort med graf');
  assert.equal(nya.filter((q) => /<table/.test(q.t)).length, 3, 'tre kort med tabell');
});

test('talsvaren räknas om', () => {
  nara('2.1442', kvot((x) => 12 - 3 * x, -2, 2));
  nara('2.1443', kvot((x) => x * x - 3 * x + 8, 1, 4));
  nara('2.1444', (6.0 - 3.6) / 12); nara('2.1445', (61 - 85) / 6); nara('2.1446', (1 - 7) / 3);
  nara('2.1448', kvot((x) => 2 * x * x, 1, 4)); nara('2.1449', -(35 - 80) / 3); nara('2.1450', (150 - 60) / 3);
  nara('2.1451', (-4 - 4) / (3 + 1)); nara('2.1452', (52 - 92) / 20);
  nara('2.1454', kvot((x) => x ** 3 - 2 * x, -1, 2)); nara('2.1455', kvot((x) => 4 / x, 1, 4));
  nara('2.1456', kvot(Math.sqrt, 4, 9)); nara('2.1457', kvot((t) => 4.9 * t * t, 1, 2));
  nara('2.1458', kvot((t) => 1200 + 80 * t - 2 * t * t, 5, 10)); nara('2.1459', (19 - 4) / 30 * 60);
  nara('2.1460', 7 - 3 * 3); nara('2.1462', (100000 - 240000) / 7);
  assert.deepEqual(Q('2.1463').rättSvar, [(140 - 180) / 4, (20 - 140) / 6]);
  nara('2.1464', kvot((t) => 1.5 + 12 * t - 4.9 * t * t, 0, 2));
  assert.equal(kvot((x) => x * x, 4, 6), 10); nara('2.1465', 4);
  nara('2.1466', 60 / (30 / 60 + 30 / 90));
  const g = (x) => 16 - (x - 4) ** 2; assert.equal(kvot(g, 1, 5), 2); nara('2.1467', 5);
  const V = (x) => -x * x + 40 * x - 100; assert.equal(kvot(V, 17.5, 22.5), 0); nara('2.1468', 17.5);
  assert.equal(kvot((x) => x ** 3, 0, 3), 9); nara('2.1469', 3);
  assert.deepEqual(Q('2.1470').rättSvar, [3, 6]);
  assert.equal(kvot((x) => x * x, 3, 6), 9); assert.equal(kvot((x) => x * x, 3, 12), 15);
  nara('2.1471', 400 / (1200 / 4.8 - 80 - 90));
  const f = (x) => x * x - 6 * x + 11; assert.equal(kvot(f, 3, 5), kvot(f, 1, 7)); nara('2.1472', 3);
  const N = (t) => 200 * 1.5 ** t; assert.ok(N(6) - N(5) < 1000 && N(7) - N(6) > 1000); nara('2.1473', 6);
});

test('flervalens rätta svar räknas om', () => {
  const f = (x) => x * x - 4 * x;
  const iv = [[0, 1], [1, 4], [2, 5], [-1, 2]], k = iv.map(([a, b]) => kvot(f, a, b));
  assert.equal(Math.max(...k), kvot(f, 2, 5));
  assert.equal(Q('2.1461').rättSvar, '\\(2\\le x\\le5\\)');
  const p = { 0: 2, 2: 5, 4: 4, 6: 6 };
  assert.deepEqual([[0, 2], [2, 4], [4, 6], [0, 6]].filter(([a, b]) => p[b] < p[a]), [[2, 4]]);
  assert.equal(Q('2.1453').rättSvar, '\\(2\\le x\\le4\\)');
  assert.equal(Q('2.1447').rättSvar, '\\(f(1)=f(3)\\)');
});

test('språkgenomläsningen av äldre kort', () => {
  for (const id of ['2.37', '2.41', '2.45', '2.384', '2.615', '2.619']) assert.doesNotMatch(Q(id).t, /<p>För (funktionen )?\\\(f\(x\)|x\^\{2\}| 2 x|ges av/, id);
  assert.match(Q('2.81').t, /meter efter \\\(t\\\) sekunder/);
  assert.match(Q('2.96').t, /meter efter \\\(t\\\) sekunder/);
  assert.doesNotMatch(Q('2.1184').t, /börjar ett intervall/);
  assert.doesNotMatch(Q('2.05').t, /grafens utveckling/);
  assert.match(Q('2.05').spelDelar[2].t, /är den \\\(-2\\\)/);
  for (const id of ['2.49', '2.81', '2.96', '2.166', '2.225', '2.1182'])
    assert.doesNotMatch(Q(id).ledtrad, /alltså|Tänk så här|sammanlagd|kontrollera sedan att tecknet|:<\/p>$|just det ögonblicket/, id);
  for (const d of Q('2.05').spelDelar) assert.doesNotMatch(d.ledtrad, /alltså|håll ordningen konsekvent/);
  assert.match(Q('2.578').ledtrad, /^<p>/);
  // svaren är oförändrade
  assert.equal(Q('2.37').rättSvar, 6); assert.equal(Q('2.41').rättSvar, 4); assert.equal(Q('2.45').rättSvar, 17);
  assert.equal(Q('2.384').rättSvar, 4); assert.equal(Q('2.615').rättSvar, 8); assert.equal(Q('2.1184').rättSvar, 5);
});
