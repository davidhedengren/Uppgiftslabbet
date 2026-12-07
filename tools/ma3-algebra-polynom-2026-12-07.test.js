'use strict';
/* Ma3c algebra med polynom, påfyllnad och språkgenomläsning 2026-12-07 (agent/MA3_ALGEBRA_POLYNOM_2026-12-07.md):
   32 kort 1.1240–1.1271 och omskrivna texter i äldre kort. Kontrollerar metadata, nivåer, facit, flerval och räknar om
   svaren, uttrycken numeriskt i flera punkter. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 algebra_polynom 2026-12-07');
const Q = (id) => { const t = B.find((x) => x.id === id); assert.ok(t, id); return t; };
const js = (s) => s.replace(/(\d)([a-z(])/g, '$1*$2').replace(/\^/g, '**');
/* Uttrycket i rättSvar ska vara lika med f i flera punkter. */
const lika = (id, f, v = 'x') => {
  const g = Function(v, 'return ' + js(Q(id).rättSvar));
  for (const x of [-2.5, -1, 0, 0.5, 3, 7]) assert.ok(Math.abs(g(x) - f(x)) < 1e-9, `${id}: x = ${x}`);
};

test('32 kort 1.1240–1.1271 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1240 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 };
  for (const q of nya) {
    assert.equal(q.omr, 'algebra_polynom', q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    assert.equal(q.miniräknare, false, q.id);
    niv[q.traningsniva]++;
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|abc-formeln|[Dd]essutom|sammanlagd/;
  for (const q of nya) {
    assert.match(q.s, /facit-steglista/, q.id);
    const steg = [...q.s.matchAll(/<li>([\s\S]*?)<\/li>/g)];
    assert.ok(steg.length >= 2, q.id);
    for (const m of steg) assert.match(m[1], /^<p class="facit-rubrik">/, q.id);
    assert.ok(steg.some((m) => /^<p class="facit-rubrik">[^]*?\\\(/.test(m[1])), q.id + ': formel i en rubrik');
    assert.doesNotMatch(q.t + q.s + q.ledtrad, FORBJUDET, q.id);
    for (const m of (q.t + q.s + q.ledtrad).matchAll(/\\\(([\s\S]*?)\\\)/g)) assert.doesNotMatch(m[1], /[<>]/, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar, q.id);
    }
  }
  assert.equal(new Set(nya.map((q) => q.s)).size, nya.length, 'inga identiska facit');
});

test('svaren räknas om självständigt', () => {
  const p1 = (x) => 4 * x ** 3 - 2 * x + 7; assert.equal(Q('1.1240').rättSvar, 3); assert.equal(p1(0), 7);
  assert.equal(Q('1.1241').rättSvar, 5 * 0 - 3 * 0 - 8);
  assert.equal(Q('1.1243').rättSvar, 9 - 12 + 1);
  lika('1.1244', (x) => (3 * x * x + 2 * x) - (x * x - 5 * x));
  lika('1.1245', (x) => x * (x + 5));
  lika('1.1246', (x) => 3 * x * (2 * x - 4));
  assert.equal(Q('1.1247').rättSvar, 45 + 12 * 10);
  assert.equal(Q('1.1248').rättSvar, 5 + 2);
  assert.equal(Q('1.1249').rättSvar, 2 + 3);
  lika('1.1250', (x) => (x + 6) ** 2);
  lika('1.1251', (x) => (2 * x - 3) * (2 * x + 3));
  lika('1.1252', (x) => x * (x + 2) - (x - 1) * (x + 1));
  lika('1.1253', (x) => (x + 3) ** 2 - 9);
  assert.equal(8 + 2 * Q('1.1254').rättSvar - 4, 6);
  lika('1.1255', (x) => x * (x + 1) * (x + 2));
  lika('1.1257', (x) => 2 * (x + 1) ** 2 - 3 * (x + 1));
  lika('1.1258', (x) => 2 * (2 * x + 1) + 2 * (x - 3));
  /* x²-koefficienten i (x² + 2x − 1)(x + 3): f(1) − 2f(0) + f(−1) är två gånger koefficienten (x³- och x-termerna tar ut varandra). */
  const f20 = (x) => (x * x + 2 * x - 1) * (x + 3); assert.equal(f20(1) - f20(0) - (f20(0) - f20(-1)) - 0, 2 * Q('1.1259').rättSvar);
  assert.deepEqual(Q('1.1260').rättSvar, [3, 8]);
  for (const x of [-3, 0, 4]) assert.equal((x + 5) ** 2 - x * (x + 10), Q('1.1261').rättSvar);
  assert.equal(-2 * 25 + 40 * 5 - 50, Q('1.1262').rättSvar);
  const a = Q('1.1263').rättSvar; for (const x of [-1, 0, 2, 5]) assert.equal((x + a) * (x - 2), x * x + 3 * x - 10);
  lika('1.1264', (x) => (x + 3) ** 2 - x * x);
  lika('1.1265', (n) => (n - 1) * n * (n + 1) - n ** 3, 'n');
  lika('1.1266', (x) => ((x + 2) ** 2 - 3 * (x + 2)) - (x * x - 3 * x));
  const [b, cc] = Q('1.1267').rättSvar; for (const x of [1, 2]) assert.equal(x ** 3 + b * x * x + cc * x, 0);
  const k = Q('1.1268').rättSvar; for (const x of [-1, 2, 5]) assert.equal((x + k) ** 2 - (x - k) ** 2, 24 * x);
  lika('1.1269', (x) => x * (30 - 2 * x) ** 2);
  assert.equal(Q('1.1270').rättSvar, 9 - 2 * 3 + 5); assert.equal(1 - 2 + 5, 4); assert.equal(1 + 2 + 5, 8);
  const x = Q('1.1271').rättSvar; assert.equal((2 * x + 1) * (x + 3) - (x + 1) ** 2, 26); assert.ok(x > 0);
});

test('språkgenomläsningen av äldre kort', () => {
  for (const q of B.filter((x) => x.omr === 'algebra_polynom')) assert.doesNotMatch(q.t, /Förenkla uttrycket:|Utveckla och förenkla:|möjligt:|polynomuttrycket|ges av/, q.id);
  assert.notEqual(Q('1.537').t.replace(/\d/g, ''), Q('1.555').t.replace(/\d/g, ''));
});
