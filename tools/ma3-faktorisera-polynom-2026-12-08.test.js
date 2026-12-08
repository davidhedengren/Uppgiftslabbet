'use strict';
/* Ma3c/Ma3b faktorisera polynom, påfyllnad 2026-12-08 (agent/MA3_FAKTORISERA_POLYNOM_2026-12-08.md):
   32 kort 1.1304–1.1335 och två omskrivna äldre kort. Kontrollerar metadata, nivåer, facit och flerval. Faktoriserade
   svar jämförs numeriskt med det ursprungliga polynomet, och nollställen räknas om. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 faktorisera_polynom 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === 'faktorisera_polynom'); assert.ok(t, id); return t; };
/* Faktorform som JavaScript: 5x(x-3) → 5*x*(x-3), (x+5)^2 → (x+5)**2. */
const js = (s) => s.replace(/\^/g, '**').replace(/(\d|\))(?=[x(])/g, '$1*').replace(/x(?=[x(])/g, 'x*');
const f = (s) => Function('x', 'return ' + js(s));
const lika = (id, poly) => {
  const q = Q(id), g = f(q.rättSvar);
  for (const x of [-2.5, -1, 0.3, 1.7, 3.2]) assert.ok(Math.abs(g(x) - poly(x)) < 1e-9, id + ' x=' + x);
  assert.equal(q.svarFormat, 'faktoriserat', id);
  assert.equal(q.kgInstruktion, 'Svara som en produkt.', id);
};
const nollst = (id, poly) => {
  const q = Q(id);
  for (const x of q.rättSvar) assert.ok(Math.abs(poly(x)) < 1e-9, id + ' ' + x);
};

test('32 kort 1.1304–1.1335 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1304 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'faktorisera_polynom', q.id);
    assert.equal(q.kap, 1, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    assert.equal(q.miniräknare, false, q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Faktorisera polynom': 17, 'Faktorform och nollställen': 15 });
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
    assert.doesNotMatch(q.t, /decimal|Svara som|Ange med|svarsfält/i, q.id);
    for (const m of (q.t + q.s + q.ledtrad).matchAll(/\\\(([\s\S]*?)\\\)/g)) assert.doesNotMatch(m[1], /[<>]/, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar, q.id);
    }
  }
  assert.equal(new Set(nya.map((q) => q.s)).size, nya.length, 'inga identiska facit');
  assert.equal(nya.filter((q) => /<svg/.test(q.t)).length, 2, 'två kort med graf');
});

test('faktoriseringar och nollställen räknas om', () => {
  lika('1.1304', (x) => 5 * x * x - 15 * x); lika('1.1305', (x) => x * x - 49); lika('1.1306', (x) => x * x + 10 * x + 25);
  lika('1.1307', (x) => 4 * x ** 3 + 8 * x * x); lika('1.1308', (x) => 9 * x * x - 1); lika('1.1309', (x) => x * x - x - 6);
  lika('1.1310', (x) => (x - 1) * (x + 4)); lika('1.1315', (x) => (x + 2) * (x - 3));
  lika('1.1316', (x) => 2 * x * x - 8); lika('1.1317', (x) => 3 * x ** 3 - 12 * x * x + 12 * x); lika('1.1318', (x) => 3 * x * x - 3 * x - 18);
  lika('1.1320', (x) => x ** 4 - 9 * x * x); lika('1.1322', (x) => 2 * (x - 2) * (x - 5)); lika('1.1326', (x) => 4 * x * x - 12 * x + 9);
  lika('1.1327', (x) => x ** 3 - 7 * x + 6); lika('1.1328', (x) => x ** 3 - 3 * x * x - x + 3); lika('1.1330', (x) => x ** 3 + 5 * x * x + 6 * x);
  lika('1.1332', (x) => x ** 4 - 81); lika('1.1334', (x) => 2 * (x - 2) ** 2 * (x + 1));
  assert.equal(f(Q('1.1322').rättSvar)(0), 20); assert.equal(f(Q('1.1334').rättSvar)(0), 8);
  nollst('1.1311', (x) => (2 * x - 6) * (x + 1)); nollst('1.1321', (x) => x ** 3 - 9 * x); nollst('1.1324', (x) => x ** 3 + 6 * x * x + 9 * x);
  nollst('1.1333', (x) => x ** 3 - 2 * x * x - 5 * x + 6);
  assert.equal(Q('1.1312').rättSvar, 7); assert.equal(Q('1.1313').rättSvar, 5); assert.equal(Q('1.1314').rättSvar, 3 * -1 * 2);
  assert.equal(Q('1.1323').rättSvar, 5); assert.equal(Q('1.1331').rättSvar, 6);
  assert.deepEqual(Q('1.1329').rättSvar, [3, -10]);
  for (const x of [2, -5]) assert.equal(x ** 3 + 3 * x * x - 10 * x, 0);
  assert.equal(2 * (3 + 1) * (3 - 2) * (3 - 4), Q('1.1335').rättSvar);
  assert.equal(2 * (0 + 1) * (0 - 2) * (0 - 4), 16);
});

test('språkgenomläsningen av äldre kort', () => {
  assert.doesNotMatch(Q('1.900').t, /Svara med/);
  assert.equal(Q('1.900').kgInstruktion, 'Svara med ett förenklat uttryck för det som ska stå i rutan.');
  assert.doesNotMatch(Q('1.845').t, /Vilket alternativ/);
});
