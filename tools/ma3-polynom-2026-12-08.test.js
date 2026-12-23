'use strict';
/* Ma3c/Ma3b polynom, påfyllnad 2026-12-08 (agent/MA3_POLYNOM_2026-12-08.md):
   32 kort 1.1400–1.1431, femton omskrivna uppgiftstexter (”För polynomet p gäller att …”) och nya ledtrådar.
   Kontrollerar metadata, nivåer, facit, flerval och räknar om alla svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 polynom 2026-12-08');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === 'polynom'); assert.ok(t, id); return t; };
const lika = (id, v) => { const q = Q(id); assert.ok(Math.abs(q.rättSvar - v) <= Math.max(q.tolerans || 0, 1e-9), `${id}: ${q.rättSvar} ≠ ${v}`); };
const f = (s) => Function('x', 'return ' + s.replace(/(\d)x/g, '$1*x').replace(/\^/g, '**'));
const sammaPolynom = (id, F) => { const g = f(Q(id).rättSvar); for (const x of [-2, -0.5, 0, 1.3, 3]) assert.ok(Math.abs(g(x) - F(x)) < 1e-9, id + ' x=' + x); };

test('32 kort 1.1400–1.1431 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1400 + i)));
  const niv = { 1: 0, 2: 0, 3: 0, 4: 0 }, fam = {};
  for (const q of nya) {
    assert.equal(q.omr, 'polynom', q.id);
    assert.equal(q.kap, 1, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    niv[q.traningsniva]++;
    fam[q.familj] = (fam[q.familj] || 0) + 1;
    if (q.traningsniva === 4) { assert.equal(q.niva, 'C', q.id); assert.equal(q.poang, '0/2/0', q.id); }
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5, 4: 4 });
  assert.deepEqual(fam, { 'Polynombegrepp, grad och värden': 20, 'Polynom och deras grafer': 12 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|ges av|abc-formeln/;
  for (const q of nya) {
    assert.doesNotMatch(q.t, FORBJUDET, q.id);
    assert.doesNotMatch(q.ledtrad, FORBJUDET, q.id);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 25, q.id + ': för kort ledtråd');
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id + ': rätt svar står inte först');
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar, q.id);
    }
  }
});

test('talsvaren räknas om', () => {
  const p = (x) => x * x - 2 * x - 3, q2 = (x) => x * x - 4 * x + 3, r = (x) => -((x - 1) ** 2) + 3;
  lika('1.1400', 5); lika('1.1401', 0 ** 4 - 5 * 0 + 8); lika('1.1402', 16 - 20 + 3); lika('1.1403', -1);
  lika('1.1404', p(-2)); lika('1.1405', 1); lika('1.1407', -2 * 100 + 1200 - 500); lika('1.1408', 5);
  lika('1.1409', 2); lika('1.1410', 2); lika('1.1411', 2 * 3);
  lika('1.1413', (1 - 4 - 3) / 2); assert.deepEqual(Q('1.1414').rättSvar.filter((x) => q2(x) === 3).length, 2);
  lika('1.1415', (4 - 1) + (3 - 2)); lika('1.1416', 6); lika('1.1417', -(-7 + 1 + 2));
  lika('1.1418', 1.8 + 24 - 4.9 * 4); lika('1.1421', r(r(1)));
  assert.deepEqual(Q('1.1422').rättSvar, [3, 1]);
  lika('1.1423', 3); lika('1.1424', 2 * (3 - 1) * (3 - 5)); lika('1.1425', 2 * (1 + 1) * (1 - 2) * (1 - 3)); lika('1.1426', -100);
  lika('1.1427', 2 - (7 - 2));
  lika('1.1428', 26); lika('1.1429', (0 - 2) ** 2 - 2); lika('1.1430', (2 + 1) ** 2); lika('1.1431', 3 * -1 * 2 * 2);
  // 1.1426: V(x) = x(20 − 2x)(30 − 2x) har x²-koefficienten −100
  const V = (x) => x * (20 - 2 * x) * (30 - 2 * x), W = (x) => 4 * x ** 3 - 100 * x ** 2 + 600 * x;
  for (const x of [1, 2.5, 7]) assert.ok(Math.abs(V(x) - W(x)) < 1e-9);
  // 1.1431: koefficienten framför x i (x² − x + 2)³ via derivatan i 0
  const h = 1e-6, P3 = (x) => (x * x - x + 2) ** 3;
  assert.ok(Math.abs((P3(h) - P3(-h)) / (2 * h) - Q('1.1431').rättSvar) < 1e-4);
});

test('uttryckssvaren är rätt polynom', () => {
  sammaPolynom('1.1406', (x) => 2 * x * x + 3 * x + x * x - 5 * x + 4);
  sammaPolynom('1.1412', (x) => (x + 1) ** 2 - 3 * (x + 1));
  sammaPolynom('1.1420', (x) => 3 * x ** 3 - x + 4 - (x ** 3 + 2 * x * x - x - 1));
});

test('flervalets rätta svar', () => {
  assert.match(Q('1.1419').alternativ.find((a) => a.ratt).txt, /\(x\+2\)\(x-1\)\(x-3\)/);
});

test('språkgenomläsningen av äldre kort', () => {
  for (const q of B.filter((x) => x.omr === 'polynom')) {
    assert.doesNotMatch(q.t + (q.spelIntro || ''), /ges av/, q.id);
  }
  for (const id of ['1.1018', '1.1024', '1.1029']) {
    assert.match(Q(id).t, /^<p>För polynomet \\\(p\\\) gäller att \\\(p\(x\)=/, id);
    assert.match(Q(id).spelIntro, /^<p>För polynomet \\\(p\\\) gäller att/, id);
  }
  assert.match(Q('1.284').t, /gäller att \\\(p\(x\)=2x\^3-x\^2\+4\\\)\.<\/p><p>Bestäm/);
  for (const d of Q('1.284').spelDelar) assert.doesNotMatch(d.t, /, bestäm/);
  const huvud = ['1.1018', '1.1019', '1.1020', '1.1021', '1.1022', '1.1023', '1.1024', '1.1025', '1.1026', '1.1027', '1.1028', '1.1029']
    .map((id) => Q(id).ledtrad);
  assert.equal(new Set(huvud).size, 12);
  assert.doesNotMatch(Q('1.284').ledtrad, /Tänk så här/);
  assert.doesNotMatch(Q('1.01').ledtrad, /alltså/);
});
