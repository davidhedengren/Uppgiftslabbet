'use strict';
/* Ma3c derivata_potens, påfyllnad 2026-12-08 (agent/MA3_DERIVATA_POTENS_2026-12-08.md):
   32 kort 2.1538–2.1569, 26 omskrivna uppgiftstexter och 34 ledtrådar i äldre kort. Kontrollerar metadata, nivåer,
   facit, flerval och att alla svar räknas om. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 derivata_potens 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && (x.omr === 'derivata_potens' || (x.omrTidigare || []).includes('derivata_potens'))); assert.ok(t, id); return t; }; /* 2026-12-17: kort flyttade dit andraderivata, primitiva och integraler gås igenom (tools/mato1-kap3-forkunskaper-2026-12-17.py) */
const nara = (id, v) => { const q = Q(id); assert.ok(Math.abs(q.rättSvar - v) <= Math.max(q.tolerans, 1e-6), `${id}: ${q.rättSvar} ≠ ${v}`); };
const d = (f, x, h = 1e-6) => (f(x + h) - f(x - h)) / (2 * h);
const sok = (f, a, b) => { let bx = a, by = f(a); for (let i = 1; i <= 200000; i++) { const x = a + (b - a) * i / 200000, y = f(x); if (y < by) { bx = x; by = y; } } return [bx, by]; };
// uttryckssvar jämförs numeriskt med en given derivata
const utr = (id, fp) => {
  const q = Q(id);
  assert.equal(q.svarstyp, 'uttryck', id);
  const g = new Function('x', 'return ' + q.rättSvar.replace(/(\d)([a-zA-Z(])/g, '$1*$2').replace(/\^/g, '**'));
  for (const x of [0.4, 1, 2.5, 7]) assert.ok(Math.abs(g(x) - fp(x)) < 1e-6, `${id}: uttrycket i ${x}`);
};

test('32 kort 2.1538–2.1569 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1538 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'derivata_potens', q.id);
    assert.equal(q.kap, 2, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Negativa exponenter': 13, 'Rötter och bråkexponenter': 12, 'Potensderivata – samband och parametrar': 7 });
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

test('svaren räknas om', () => {
  nara('2.1541', d((x) => 4 * Math.sqrt(x), 4)); nara('2.1542', d((x) => 8 / x, 2)); nara('2.1543', d((x) => 4 / x, 2));
  nara('2.1545', d((t) => 6 * Math.sqrt(t), 1)); nara('2.1548', d((x) => x ** -3, 1)); nara('2.1549', 5);
  assert.deepEqual(Q('2.1547').rättSvar, [5, -2]);
  utr('2.1540', (x) => -2 * x ** -3);
  nara('2.1550', d((x) => x * x + 2 / x, 2));
  { const x = Q('2.1551').rättSvar; assert.ok(Math.abs(d((x) => 6 * Math.sqrt(x) - x, x)) < 1e-6); }
  { const x = Q('2.1552').rättSvar; assert.ok(x > 0 && Math.abs(d((x) => 1 / x, x) + 4) < 1e-5); }
  utr('2.1553', (x) => 2 + (x - 4) / 4);
  utr('2.1554', (x) => d((x) => (x * x + 3) / x, x));
  nara('2.1555', d((x) => Math.cbrt(x), 8)); nara('2.1556', d((x) => 2000 / x + 5 * x, 10));
  { const a = Q('2.1558').rättSvar; assert.ok(Math.abs(d((x) => a / x, 2) - 3) < 1e-6); }
  nara('2.1559', d((x) => x * Math.sqrt(x), 4));
  { const [x, y] = Q('2.1560').rättSvar; assert.equal(y, 4 / x); assert.ok(Math.abs(d((x) => 4 / x, x) + 4) < 1e-6); }
  { const a = Q('2.1561').rättSvar, k = d(Math.sqrt, a); assert.ok(Math.abs(Math.sqrt(a) - k * a - 3) < 1e-6); }
  nara('2.1562', Math.round(sok((x) => 3200 / x + 2 * x, 1, 200)[1]));
  { const n = Q('2.1563').rättSvar; assert.equal(n * 4 ** (n - 1), 4 ** n); }
  { const x = Q('2.1564').rättSvar; assert.ok(Math.abs(d((x) => 4 * Math.sqrt(x), x) - d((x) => -16 / x, x)) < 1e-6); }
  nara('2.1565', d((x) => 1 / Math.sqrt(x), 4));
  nara('2.1566', Math.round(sok((x) => x * x + 128 / x, 1, 20)[1]));
  { const [a, b] = Q('2.1567').rättSvar, f = (x) => a * Math.sqrt(x) + b * x; assert.ok(Math.abs(f(4) - 4) < 1e-12 && Math.abs(d(f, 4)) < 1e-6); }
  nara('2.1568', Math.sqrt(sok((x) => x * x + 1 / (x * x), 0.1, 5)[1]));
  { const k = 2 * 27; assert.ok(Math.abs(d((x) => x * x + k / x, 3)) < 1e-6); nara('2.1569', 9 + k / 3); }
});

test('flervalens rätta svar', () => {
  assert.equal(Q('2.1538').alternativ.find((a) => a.ratt).txt, '\\(x^{-3}\\)');
  assert.equal(Q('2.1539').alternativ.find((a) => a.ratt).txt, '\\(x^{1/3}\\)');
  assert.match(Q('2.1544').alternativ.find((a) => a.ratt).txt, /x\^\{-2\/3\}/);
  assert.match(Q('2.1546').alternativ.find((a) => a.ratt).txt, /frac1x/);
  assert.match(Q('2.1557').alternativ.find((a) => a.ratt).txt, /alltid positiv/);
});

test('språkgenomläsningen av äldre kort', () => {
  for (const id of ['2.10', '2.393', '2.394', '2.395']) assert.doesNotMatch(Q(id).t, /Skriv gärna/, id);
  for (const id of ['2.1221', '2.1231']) assert.doesNotMatch(Q(id).t, /<table/, id);
  for (let n = 1221; n <= 1240; n++) assert.doesNotMatch(Q('2.' + n).t.replace(/<svg[\s\S]*?<\/svg>/g, ''), / x &gt; 0| x = \d|x-värde|Bestäm [abckn]\b| ges av/, '2.' + n);
  for (const id of ['2.1231', '2.1232', '2.1233', '2.1236']) assert.doesNotMatch(Q(id).kgInstruktion || '', /Avrunda|Svara exakt/, id);
  const mall = /Tänk så här|Viktigt steg|Det centrala steget|Behandla termerna|exponenten flyttas fram som faktor och minskas|Kontrollera särskilt tecken/;
  for (const q of B.filter((x) => x.omr === 'derivata_potens')) assert.doesNotMatch(q.ledtrad || '', mall, q.id);
  // svaren är oförändrade
  assert.deepEqual(Q('2.1221').rättSvar, [6, 1.5]); assert.equal(Q('2.1231').rättSvar, 1.25); assert.equal(Q('2.1233').rättSvar, 7.5);
  assert.deepEqual(Q('2.1239').rättSvar, [-1, 1]);
});
