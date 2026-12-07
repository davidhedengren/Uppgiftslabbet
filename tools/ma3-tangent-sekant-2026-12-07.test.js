'use strict';
/* Ma3c tangent och sekant, påfyllnad och språkgenomläsning 2026-12-07 (agent/MA3_TANGENT_SEKANT_2026-12-07.md):
   32 kort 1.1208–1.1239 och omskrivna texter i äldre kort. Kontrollerar metadata, nivåer, facit, flerval och räknar om svaren. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 tangent_sekant 2026-12-07');
const Q = (id) => { const t = B.find((x) => x.id === id); assert.ok(t, id); return t; };
const k = (f, a, b) => (f(b) - f(a)) / (b - a);
const tangent = (f, a) => k(f, a - 1e-6, a + 1e-6);
const lika = (id, v, tol = 1e-6) => assert.ok(Math.abs(Q(id).rättSvar - v) <= tol, `${id}: ${Q(id).rättSvar} ≠ ${v}`);

test('32 kort 1.1208–1.1239 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1208 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 };
  for (const q of nya) {
    assert.equal(q.omr, 'tangent_sekant', q.id);
    assert.equal(q.kap, 1, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    niv[q.traningsniva]++;
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|abc-formeln|[Dd]essutom|sammanlagd|derivera/i;
  for (const q of nya) {
    assert.match(q.s, /facit-steglista/, q.id);
    const steg = [...q.s.matchAll(/<li>([\s\S]*?)<\/li>/g)];
    assert.ok(steg.length >= 2, q.id);
    for (const m of steg) assert.match(m[1], /^<p class="facit-rubrik">/, q.id);
    assert.ok(steg.some((m) => /^<p class="facit-rubrik">[^]*?\\\(/.test(m[1])), q.id + ': formel i en rubrik');
    assert.doesNotMatch(q.t + q.s + q.ledtrad, FORBJUDET, q.id);
    for (const m of (q.t + q.s + q.ledtrad).matchAll(/\\\(([\s\S]*?)\\\)/g)) assert.doesNotMatch(m[1], /[<>]/, q.id);
    const svarsrad = q.s.slice(q.s.indexOf('facit-svar'));
    if (!svarsrad.includes('\\(')) assert.doesNotMatch(svarsrad, /\{,\}/, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar, q.id);
    }
  }
  assert.equal(new Set(nya.map((q) => q.s)).size, nya.length, 'inga identiska facit');
});

test('svaren räknas om självständigt', () => {
  lika('1.1208', k((x) => 0.5 * x * x + 1.5, 1, 3));
  lika('1.1209', (32 - 12) / 10);
  lika('1.1211', tangent((x) => 0.25 * x * x + 1, 2));
  lika('1.1212', k((x) => x * x, 1, 4));
  lika('1.1213', (7.2 - 1.6) / 20);
  const s = (x) => 0.004 * x * x + 0.12 * x; assert.ok(Math.abs(s(10) - 1.6) < 1e-9 && Math.abs(s(30) - 7.2) < 1e-9);
  lika('1.1214', tangent((x) => -((x - 2) ** 2) + 4, 2));
  lika('1.1215', (-2 - 7) / 3);
  lika('1.1217', k((x) => 3 * x + 2, 0, 5));
  lika('1.1218', (140 - 200) / 4);
  lika('1.1219', k((x) => 2 ** x, 1, 3));
  lika('1.1220', k((x) => x * x - 2 * x, -1, 3));
  lika('1.1221', tangent((x) => x * x / 4 + 1, 4));
  lika('1.1222', k((x) => x * x, 3, 3.1), 1e-9);
  lika('1.1224', k((t) => 20 * t - 5 * t * t, 1, 3));
  lika('1.1225', (14900 - 12400) / 10);
  const a = Q('1.1226').rättSvar; lika('1.1226', a); assert.equal(k((x) => x * x + a * x, 0, 2), 5);
  lika('1.1227', tangent((x) => -0.5 * x * x + 4, 2));
  assert.equal(Q('1.1229').rättSvar, '2+h');
  for (const h of [0.5, 2, -3]) assert.ok(Math.abs(k((x) => x * x + 3, 1, 1 + h) - (2 + h)) < 1e-9);
  lika('1.1230', k(Math.sqrt, 1, 9));
  lika('1.1231', tangent((t) => 4.9 * t * t, 2));
  lika('1.1232', (5 - -1) / 2);
  const h = Q('1.1233').rättSvar; assert.equal(k((x) => x * x - 4 * x, 1, 1 + h), 0);
  lika('1.1234', (50 - 18) / 2);
  lika('1.1236', k((x) => x * x - x, 1, 3)); lika('1.1236', tangent((x) => x * x - x, 2));
  assert.deepEqual(Q('1.1237').rättSvar, [3, 6]); assert.ok(Math.abs(tangent((x) => 3 * x * x, 1) - 6) < 1e-6);
  lika('1.1238', -tangent((t) => 500 - 40 * t + 0.8 * t * t, 10));
  const h32 = Q('1.1239').rättSvar; assert.ok(Math.abs(k((x) => x ** 3, 1, 1 + h32) - 4) < 0.005);
});

test('språkgenomläsningen av äldre kort', () => {
  for (const q of B.filter((x) => x.omr === 'tangent_sekant')) assert.doesNotMatch(q.t, /betraktas punkterna|bildas en sekant|samt två linjer|som är derivatans värde|exakt eller med tre decimaler/, q.id);
  assert.equal(Q('1.579').kgInstruktion, 'Svara exakt eller med tre decimaler.');
});
