'use strict';
/* Ma3c optimering (fler_extremvarde), påfyllnad 2026-12-08 (agent/MA3_FLER_EXTREMVARDE_2026-12-08.md):
   32 kort 3.1497–3.1528, 9 omskrivna uppgiftstexter och 14 ledtrådar i äldre kort. Kontrollerar metadata, nivåer,
   facit, flerval och att alla svar räknas om från modellerna. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 fler_extremvarde 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === 'fler_extremvarde'); assert.ok(t, id); return t; };
const nara = (id, v) => { const q = Q(id); assert.ok(Math.abs(q.rättSvar - v) <= Math.max(q.tolerans, 1e-9) + 1e-9, `${id}: ${q.rättSvar} ≠ ${v}`); };
// största eller minsta värde på ett intervall, sökt numeriskt med fint steg
const sok = (f, a, b, max = true) => { let bx = a, by = f(a); for (let i = 1; i <= 200000; i++) { const x = a + (b - a) * i / 200000, y = f(x); if (max ? y > by : y < by) { bx = x; by = y; } } return [bx, by]; };

test('32 kort 3.1497–3.1528 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '3.' + (1497 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'fler_extremvarde', q.id);
    assert.equal(q.kap, 3, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Ekonomisk optimering': 13, 'Optimering i givna modeller': 19 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera/;
  for (const q of nya) {
    assert.doesNotMatch(q.t + q.s, FORBJUDET, q.id);
    assert.doesNotMatch(q.ledtrad, FORBJUDET, q.id);
    assert.doesNotMatch(q.t + q.s + q.ledtrad, /\\,\\'|\\\\\(/, q.id + ': felaktigt primtecken eller dubbelt bakstreck');
    assert.doesNotMatch(q.t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /värde på x\b| x \?/, q.id + ': x utan LaTeX');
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

test('svaren räknas om från modellerna', () => {
  nara('3.1497', 60 / 4); nara('3.1501', 40 / 2); nara('3.1505', 100 / 2); nara('3.1506', 10 * (20 - 10));
  nara('3.1498', sok((x) => -0.05 * (x - 40) ** 2 + 90, 0, 80)[0]);
  nara('3.1502', sok((t) => -((t - 4) ** 2) + 25, 0, 10)[1]);
  nara('3.1507', sok((x) => 45 + (x - 300) ** 2 / 2000, 0, 600, false)[1]);
  nara('3.1509', sok((x) => -x * x + 50 * x - 400, 0, 50)[1]);
  nara('3.1510', sok((t) => -4.9 * t * t + 19.6 * t + 1.5, 0, 4)[1]);
  nara('3.1511', sok((p) => p * (600 - 2 * p), 0, 300)[0]);
  nara('3.1512', sok((x) => x * x - 4 * x + 1, 0, 5)[1]);
  nara('3.1513', Math.round(sok((x) => x ** 3 - 3 * x, -2, 3, false)[1] * 1e6) / 1e6);
  nara('3.1514', sok((x) => x * (40 - 2 * x), 0, 20)[1]);
  nara('3.1515', sok((x) => 0.5 * x * x - 30 * x + 800, 0, 100, false)[1]);
  { const x = sok((x) => (200 + 10 * x) * (80 - 2 * x), 0, 40)[0]; nara('3.1516', 200 + 10 * x); }
  nara('3.1517', sok((t) => -0.5 * t * t + 4 * t, 0, 8)[1]);
  nara('3.1519', sok((y) => (40 - 4 * y) * y, 0, 10)[1]);
  nara('3.1520', Math.round(sok((x) => x * (24 - 2 * x) ** 2, 0, 12)[1]));
  nara('3.1521', sok((x) => x * (60 - 1.5 * x), 0, 40)[1]);
  { const x = Math.round(sok((x) => (200 + 10 * x) * (300 - 10 * x), 0, 30)[0]); nara('3.1522', 200 + 10 * x); }
  { const [x] = sok((x) => -((x - 5) ** 2 + 4 * x * x), -5, 5); assert.deepEqual(Q('3.1523').rättSvar, [Math.round(x), 2 * Math.round(x)]); }
  nara('3.1524', sok((x) => 2 * x ** 3 - 9 * x * x + 12 * x, 0, 3)[1]);
  nara('3.1525', Math.round(sok((x) => 0.02 * x + 10 + 800 / x, 1, 1000, false)[1] * 1e6) / 1e6);
  { const a = 3 * 2 * 2; assert.deepEqual(Q('3.1526').rättSvar, [a, 8 - 2 * a]); assert.equal(Q('3.1526').svarsstruktur, 'ordnad'); }
  nara('3.1527', Math.round(sok((x) => 2 * x * (12 - x * x), 0, Math.sqrt(12))[1] * 1e6) / 1e6);
  nara('3.1528', sok((x) => x * (100 - 0.5 * x) - (20 * x + 1000), 0, 60)[1]);
  nara('3.1500', 7); nara('3.1504', 15);
});

test('flervalens rätta svar', () => {
  assert.equal(Q('3.1499').alternativ.find((a) => a.ratt).txt, 'En lokal maximipunkt');
  assert.equal(Q('3.1503').alternativ.find((a) => a.ratt).txt, 'En maximipunkt');
  assert.match(Q('3.1508').alternativ.find((a) => a.ratt).txt, /nollställen i intervallet samt \\\(a\\\) och \\\(b\\\)/);
  assert.match(Q('3.1518').alternativ.find((a) => a.ratt).txt, /terrasspunkt/);
});

test('språkgenomläsningen av äldre kort', () => {
  assert.doesNotMatch(Q('3.98').t, /med derivata/);
  assert.match(Q('3.129').t, /omkretsen 52 cm/);
  assert.doesNotMatch(Q('3.161').t, /diskutera|alla x\./);
  assert.doesNotMatch(Q('3.68').t, /överstiger/);
  assert.doesNotMatch(Q('3.276').t, /Antag/);
  assert.doesNotMatch(Q('3.383').t, /Använd en teckentabell/);
  assert.doesNotMatch(Q('3.460').t, /decimaler/);
  assert.match(Q('3.460').kgInstruktion, /två decimaler/);
  assert.doesNotMatch(Q('3.821').t, /x-värde/);
  assert.doesNotMatch(Q('3.400').t, /modellerar/);
  for (const id of ['3.98', '3.129', '3.222', '3.377']) assert.doesNotMatch(Q(id).ledtrad, /redan given/, id);
  assert.doesNotMatch(Q('3.157').ledtrad, /Viktigt steg/);
  assert.doesNotMatch(Q('3.161').ledtrad, /nollna/);
  for (const id of ['3.1339', '3.1341']) assert.doesNotMatch(Q(id).ledtrad, / [TC]\(t\)/, id);
  // svaren är oförändrade
  assert.equal(Q('3.129').rättSvar, 13); assert.equal(Q('3.400').rättSvar, 300); assert.equal(Q('3.821').rättSvar, 3);
  assert.deepEqual(Q('3.460').rättSvar, [20, 57.93]); assert.deepEqual(Q('3.276').rättSvar, [7.89, 2.11]);
});
