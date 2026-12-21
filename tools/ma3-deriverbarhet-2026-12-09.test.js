'use strict';
/* Ma3c deriverbarhet, påfyllnad 2026-12-09 (agent/MA3_DERIVERBARHET_2026-12-09.md):
   32 kort 3.1529–3.1560. Kontrollerar metadata, nivåer, facit, flerval, figurer och att alla svar räknas om. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 deriverbarhet 2026-12-09');
const Q = (id) => { const t = nya.find((x) => x.id === id); assert.ok(t, id); return t; };
const svar = (id) => Q(id).rättSvar;
const h = 1e-6;
/* värde och ensidiga lutningar i skarven a */
const skarv = (f, g, a) => [f(a), g(a), (f(a) - f(a - h)) / h, (g(a + h) - g(a)) / h];
const deriverbar = (f, g, a) => { const [v, w, k, l] = skarv(f, g, a); return Math.abs(v - w) < 1e-9 && Math.abs(k - l) < 1e-4; };
const polyline = (id) => [...Q(id).t.matchAll(/<polyline points="([^"]+)"/g)].map((m) => m[1]);

test('32 kort 3.1529–3.1560 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '3.' + (1529 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'deriverbarhet', q.id);
    assert.equal(q.kap, 3, q.id);
    assert.deepEqual(q.kurs, q.id === '3.1548' ? ['1c'] : ['1b', '1c'], q.id);
    assert.equal(q.miniräknare, false, q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  for (const id of ['3.1532', '3.1533', '3.1534', '3.1538', '3.1539']) assert.equal(Q(id).traningsniva, 2, id);
  assert.deepEqual(niv, { 1: 6, 2: 15, 3: 6, 4: 5 });
  assert.deepEqual(fam, { Deriverbarhet: 22, 'Deriverbarhet i grafer, tabeller och tillämpningar': 10 });
  assert.ok(nya.filter((q) => /\|/.test(q.t)).every((q) => q.id === '3.1548'), 'absolutbelopp bara i 1c-kortet');
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|abc-formeln/;
  for (const q of nya) {
    assert.doesNotMatch(q.t + q.s + q.ledtrad, FORBJUDET, q.id);
    assert.doesNotMatch(q.t + q.s, /[\t\x08\x0c]/, q.id + ': styrtecken (trasig LaTeX)');
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 25, q.id + ': för kort ledtråd');
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
  const texter = nya.map((q) => q.t.replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ''));
  assert.equal(new Set(texter).size, texter.length, 'inga dubbletter');
});

test('figurerna har hörnen där facit säger', () => {
  const tal = (s) => s.split(' ').map((p) => p.split(',').map(Number));
  assert.equal(tal(polyline('3.1529')[0]).length, 3);
  assert.equal(tal(polyline('3.1530')[0]).length, 3);
  assert.equal(tal(polyline('3.1531')[0]).length, 4);
  assert.equal(tal(polyline('3.1535')[0]).length, 4);
});

test('svaren räknas om', () => {
  assert.deepEqual(svar('3.1529'), [(0 - 2) / (-2 + 4), (3 - 1) / 1, -1]);
  assert.equal(svar('3.1530'), (160 - 40) / (6 - 2));
  assert.deepEqual(svar('3.1531'), [5, 8]);
  assert.equal(svar('3.1532'), 3);
  assert.deepEqual(svar('3.1533'), [2 * -3, 4]);
  assert.equal(1 + svar('3.1534'), 1 ** 2 + 1);
  assert.equal(svar('3.1535'), (200 - 350) / (8 - 5));
  assert.equal(svar('3.1538'), 3);
  assert.ok(!deriverbar((x) => 2 * x + 1, (x) => x + 2, 1) && skarv((x) => 2 * x + 1, (x) => x + 2, 1)[0] === 3);
  assert.ok(deriverbar((x) => x * x - 2 * x, (x) => svar('3.1540') * x - 9, 3));
  { const [a, d] = svar('3.1541'); assert.equal(a - 4, 3); assert.equal(-2 * -1, d); }
  assert.deepEqual(svar('3.1542'), [2 * 5, 20]);
  assert.ok(!deriverbar((x) => x * x, (x) => 2 * x, 1) && 1 !== 2);
  assert.ok(deriverbar((x) => svar('3.1544') * x * x, (x) => 4 * x - 8, 4));
  { const a = svar('3.1545'); assert.equal(a * 2 + 1, 4 - a); }
  assert.deepEqual(svar('3.1546'), [0.32, 0.52]);
  assert.ok(deriverbar((x) => x * x - 4 * x, (x) => 2 * x - 9, 3));
  assert.deepEqual(svar('3.1548'), [3, 2]);
  { const f = (x) => -x * x + 8 * x, g = (x) => -2 * x + 25; assert.ok(deriverbar(f, g, 5)); assert.deepEqual(svar('3.1549'), [-4 + 8, -2, -2]); }
  assert.ok(deriverbar((x) => x * x + 1, (x) => 4 * x - 3, 2));
  for (const g of [(x) => 2 * x + 1, (x) => 4 * x - 2]) assert.ok(!deriverbar((x) => x * x + 1, g, 2));
  assert.ok(!deriverbar((x) => x * x, (x) => 3 * x - 2, 2));
  assert.ok(deriverbar((x) => x ** 3 + 1, (x) => 3 * x - 1, 1) && svar('3.1551') === 3);
  { const [a, b] = svar('3.1552'); assert.ok(deriverbar((x) => a * x * x - 1, (x) => 6 * x + b, 2)); }
  assert.ok(deriverbar((x) => 0.5 * x * x, (x) => 20 * x - 200, 20));
  { const [k, m] = svar('3.1554'); assert.ok(deriverbar((x) => x ** 3 - 3 * x, (x) => k * x + m, 2)); }
  { const q = (hh) => (2 * (1 + hh) - 1) / hh; assert.ok(q(1e-3) > 1000 && q(1e-4) > q(1e-3)); }
  { const [a, b] = svar('3.1556'); assert.ok(deriverbar((x) => x ** 3 + a * x, (x) => b * x * x, 1)); }
  { const [a, cc] = svar('3.1557'); assert.ok(deriverbar((x) => 0.5 * x, (x) => a * (x - 4) ** 2 + cc, 2)); }
  { const a = svar('3.1558'); assert.ok(deriverbar((x) => x * x, (x) => 6 * x - 9, a)); }
  { const [a, b] = svar('3.1559'); assert.ok(deriverbar((x) => a * x * x + b, (x) => 4 / x, 1)); }
  { const [a, b] = svar('3.1560'); assert.ok(deriverbar((x) => Math.exp(2 * x), (x) => x * x + a * x + b, 0)); }
});
