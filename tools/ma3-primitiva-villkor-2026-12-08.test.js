'use strict';
/* Ma3c primitiva funktioner med villkor, påfyllnad 2026-12-08 (agent/MA3_PRIMITIVA_VILLKOR_2026-12-08.md):
   32 kort 3.1465–3.1496, 9 omskrivna uppgiftstexter och 34 ledtrådar i äldre kort. Kontrollerar metadata, nivåer,
   facit, flerval och att alla svar räknas om från villkoren. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 primitiva_villkor 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && (x.omr === 'primitiva_villkor' || (x.omrTidigare || []).includes('primitiva_villkor'))); assert.ok(t, id); return t; }; /* 2026-12-17: kort flyttade dit andraderivata, primitiva och integraler gås igenom (tools/mato1-kap3-forkunskaper-2026-12-17.py) */
const nara = (id, v) => { const q = Q(id); assert.ok(Math.abs(q.rättSvar - v) <= Math.max(q.tolerans, 1e-9) + 1e-9, `${id}: ${q.rättSvar} ≠ ${v}`); };
const d = (f, x, h = 1e-5) => (f(x + h) - f(x - h)) / (2 * h);
// uttryckssvar: derivatan ska vara den givna och villkoret ska stämma
const utr = (id, F, fp, x0, y0) => {
  const q = Q(id);
  assert.equal(q.svarstyp, 'uttryck', id);
  const g = new Function('x', 'return ' + q.rättSvar.replace(/e\^\(([^)]*)\)/g, 'Math.exp($1)').replace(/(\d)([a-zA-Z(])/g, '$1*$2').replace(/\^/g, '**'));
  for (const x of [-1.5, 0, 0.7, 2]) { assert.ok(Math.abs(g(x) - F(x)) < 1e-9, `${id}: uttrycket`); assert.ok(Math.abs(d(F, x) - fp(x)) < 1e-4, `${id}: derivatan`); }
  assert.ok(Math.abs(F(x0) - y0) < 1e-9, `${id}: villkoret`);
};

test('32 kort 3.1465–3.1496 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '3.' + (1465 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'primitiva_villkor', q.id);
    assert.equal(q.kap, 3, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Primitiv funktion genom en given punkt': 16, 'Återskapa funktion från derivata': 16 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera/;
  for (const q of nya) {
    assert.doesNotMatch(q.t + q.s, FORBJUDET, q.id);
    assert.doesNotMatch(q.ledtrad, FORBJUDET, q.id);
    assert.doesNotMatch(q.t + q.s + q.ledtrad, /\\,\\'|\\\\\(/, q.id + ': felaktigt primtecken eller dubbelt bakstreck');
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

test('svaren räknas om från villkoren', () => {
  nara('3.1465', 10 - 8); nara('3.1466', 5 - 1); nara('3.1468', 5); nara('3.1472', 3); nara('3.1474', -3 - 2);
  nara('3.1471', 20 - 0.5 * 8); nara('3.1476', 60 / 3);
  utr('3.1470', (x) => 2 * x + 1, () => 2, 0, 1);
  utr('3.1475', (x) => x ** 3 + x + 6, (x) => 3 * x * x + 1, 0, 6);
  utr('3.1477', (x) => x ** 4 - 3 * x * x + 4, (x) => 4 * x ** 3 - 6 * x, 1, 2);
  utr('3.1478', (x) => 2 * Math.exp(3 * x) + 3, (x) => 6 * Math.exp(3 * x), 0, 5);
  utr('3.1479', (x) => x ** 3 / 3 - x + 4, (x) => x * x - 1, 3, 10);
  utr('3.1482', (x) => x * x - 3, (x) => 2 * x, 2, 1);
  const F80 = (x) => x * x + x + 2; assert.equal(F80(1), 4); nara('3.1480', F80(2));
  const s81 = (t) => t ** 3 + 2 * t + 5; nara('3.1481', s81(2));
  nara('3.1483', 3 * Math.E + 7);
  const F84 = (x) => x ** 3 - 4 * x + 1; assert.equal(F84(2), 1); nara('3.1484', F84(0));
  const V86 = (t) => 12 * t - t * t + 40; nara('3.1486', V86(4));
  const K87 = (x) => 40 * x - 0.01 * x * x + 5000; nara('3.1487', K87(100));
  utr('3.1488', (x) => 3 * x * x - 6 * x + 5, (x) => 6 * x - 6, 1, 2);
  utr('3.1489', (x) => x * x - 2 * x + 9, (x) => 2 * x - 2, 3, 12);
  { const F = (x) => x * x - 2 * x + 9; assert.ok(Math.abs(F(3) - 3 * d(F, 3)) < 1e-6, 'tangenten genom origo'); }
  nara('3.1490', 13.25); nara('3.1491', 10 + (5 - 2)); nara('3.1492', 2 * 2 - 2 + 3);
  utr('3.1493', (x) => x ** 3 - 3 * x + 1, (x) => 3 * x * x - 3, 1, -1);
  { const a = Q('3.1494').rättSvar; assert.equal(20 * (20 / a) - a * (20 / a) ** 2 / 2, 40); }
  { const F = (x) => x ** 3 - 12 * x; assert.equal(F(0), 0); assert.ok(Math.abs(d(F, 2)) < 1e-6); nara('3.1495', F(2)); }
  { const t = Q('3.1496').rättSvar; assert.equal(24 + 10 * t - t * t, 0); assert.ok(t > 0); }
});

test('flervalens rätta svar', () => {
  assert.equal(Q('3.1467').alternativ.find((a) => a.ratt).txt, '\\(2x^2\\)');
  assert.match(Q('3.1469').alternativ.find((a) => a.ratt).txt, /\(1,\\,4\)/);
  assert.equal(Q('3.1473').alternativ.find((a) => a.ratt).txt, 'Exakt en');
  assert.match(Q('3.1485').alternativ.find((a) => a.ratt).txt, /prime/);
});

test('språkgenomläsningen av äldre kort', () => {
  for (const id of ['3.186', '3.1196', '3.1258']) assert.doesNotMatch(Q(id).t, /Dessutom|alltså/, id);
  assert.doesNotMatch(Q('3.1011').t, /decimaler/);
  assert.match(Q('3.1011').kgInstruktion, /två decimaler/);
  assert.match(Q('3.1261').t, /<p>När är volymen störst, och hur stor är den då\?<\/p>$/);
  assert.doesNotMatch((Q('3.353').t + Q('3.354').t).replace(/<svg[\s\S]*?<\/svg>/g, ''), /\(1;/);
  assert.doesNotMatch(Q('3.1147').kgInstruktion, /Svara exakt/);
  const mall = ['3.22', '3.28', '3.34', '3.154', '3.166', '3.310', '3.354'].map((id) => Q(id).ledtrad);
  assert.equal(new Set(mall).size, mall.length);
  for (const id of ['3.832', '3.861', '3.1074', '3.862', '3.875', '3.945']) assert.doesNotMatch(Q(id).ledtrad, /Höj exponenten|Integrera potensfunktionen/, id);
  // svaren är oförändrade
  assert.equal(Q('3.186').rättSvar, 11); assert.equal(Q('3.1258').rättSvar, 9); assert.deepEqual(Q('3.1261').rättSvar, [5, 100]);
});
