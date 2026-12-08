'use strict';
/* Ma3c/Ma3b derivatan av a^x, påfyllnad 2026-12-08 (agent/MA3_DERIVATA_A_X_2026-12-08.md):
   32 kort 2.1410–2.1441 och åtta omskrivna äldre kort. Kontrollerar metadata, nivåer, facit och flerval. Derivator
   jämförs numeriskt med en differenskvot, och alla talsvar räknas om. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 derivata_a_x 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === 'derivata_a_x'); assert.ok(t, id); return t; };
const js = (s) => s.replace(/\^/g, '**').replace(/ln\(/g, 'Math.log(').replace(/\be\b/g, 'Math.E')
  .replace(/(\d|\))(?=[x(M])/g, '$1*').replace(/x(?=[(M])/g, 'x*');
const f = (s) => Function('x', 'return ' + js(s));
const { log: ln, exp } = Math;
const derivata = (id, F) => {
  const g = f(Q(id).rättSvar), h = 1e-6;
  for (const x of [-1.3, 0, 0.7, 2.1]) {
    const d = (F(x + h) - F(x - h)) / (2 * h);
    assert.ok(Math.abs(g(x) - d) < 1e-5 * Math.max(1, Math.abs(d)), id + ' x=' + x);
  }
};
const varde = (id, v, d) => assert.ok(Math.abs(Q(id).rättSvar - v) <= 0.5 * 10 ** -d + 1e-12, id + ': ' + v);

test('32 kort 2.1410–2.1441 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1410 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'derivata_a_x', q.id);
    assert.equal(q.kap, 2, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    if (q.svarstyp === 'uttryck' || q.svarstyp === 'alternativ') assert.equal(q.miniräknare, false, q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Derivera a^x': 23, 'Skriva a^x med basen e': 9 });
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
    if (q.svarstyp === 'numeriskt' && q.miniräknare) assert.ok(q.kgInstruktion, q.id + ': precision i kgInstruktion');
  }
  assert.equal(new Set(nya.map((q) => q.s)).size, nya.length, 'inga identiska facit');
  assert.equal(nya.filter((q) => /<svg/.test(q.t)).length, 1, 'ett kort med graf');
});

test('derivator, omskrivningar och talsvar räknas om', () => {
  derivata('2.1410', (x) => 6 ** x); derivata('2.1411', (x) => 7 * 4 ** x); derivata('2.1421', (x) => 0.5 ** x);
  derivata('2.1422', (x) => 3 * 2 ** x + x * x); derivata('2.1428', (x) => 3 ** (x + 1)); derivata('2.1429', (x) => 3 * 2 ** x);
  derivata('2.1431', (x) => 2 ** x * 2 ** x);
  const lika = (id, F) => { const g = f(Q(id).rättSvar); for (const x of [-1.3, 0.7, 2.1]) assert.ok(Math.abs(g(x) - F(x)) < 1e-9, id); };
  lika('2.1414', (x) => 10 ** x); lika('2.1416', (x) => 4 * exp(x * ln(3)));
  assert.ok(Math.abs(f(Q('2.1413').rättSvar)(0) - ln(8)) < 1e-12);
  assert.ok(Math.abs(f(Q('2.1423').rättSvar)(0) - 25 * ln(5)) < 1e-9);
  assert.ok(Math.abs(f(Q('2.1426').rättSvar)(0) - ln(2)) < 1e-12);
  assert.ok(Math.abs(f(Q('2.1430').rättSvar)(0) - ln(2)) < 1e-12);
  assert.ok(Math.abs(f(Q('2.1432').rättSvar)(0) - exp(3)) < 1e-9);
  assert.ok(Math.abs(f(Q('2.1441').rättSvar)(0) - exp(2)) < 1e-9);
  assert.equal(Q('2.1415').rättSvar, 2);
  varde('2.1417', 8 * ln(2), 2); varde('2.1419', 200 * ln(2), 0);
  assert.equal(Q('2.1424').rättSvar % 10, 0); assert.ok(Math.abs(Q('2.1424').rättSvar - 80000 * 1.05 ** 8 * ln(1.05)) <= 5);
  varde('2.1425', (exp(0.095) - 1) * 100, 1);
  varde('2.1433', -ln(ln(2)) / ln(2), 2); varde('2.1434', ln(2 / ln(3)) / ln(3), 2);
  assert.equal(Q('2.1435').rättSvar, 0); assert.equal(4 ** 0 * ln(4), 2 * 2 ** 0 * ln(2));
  varde('2.1436', ln(0.5) / 8, 4); assert.deepEqual(Q('2.1437').rättSvar, [5, 3]);
  const a = 1 / ln(2); assert.ok(Math.abs(2 ** a - a * 2 ** a * ln(2)) < 1e-12); varde('2.1438', a, 2);
  varde('2.1439', ln(4 / ln(3)) / ln(3), 2);
  varde('2.1440', 7 * exp(0.7) - 100 * 1.07 ** 10 * ln(1.07), 2);
});

test('språkgenomläsningen av äldre kort', () => {
  for (const id of ['2.28', '2.32', '2.36', '2.40', '2.503', '2.824', '2.04']) {
    assert.doesNotMatch(Q(id).t, /decimal|Avrunda/, id);
    assert.ok(Q(id).kgInstruktion, id);
  }
  assert.doesNotMatch(Q('2.04').t, /alltså/);
  assert.doesNotMatch(Q('2.154').t, /&gt;/);
  assert.match(Q('2.154').t, /Bestäm \\\(a\\\)\./);
  for (const id of ['2.04', '2.154', '2.409', '2.425', '2.503', '2.508'])
    assert.doesNotMatch(Q(id).ledtrad, /Viktigt steg|Tänk så här|Tänk i två steg|evaluera|basen\/faktorn/, id);
});
