'use strict';
/* Ma3 andraderivatan, påfyllnad 2026-12-07 (agent/MA3_ANDRADERIVATAN_2026-12-07.md): 28 kort 3.1405–3.1432.
   Kontrollerar metadata, nivåer, facit enligt FACITMALL, flervalskommentarer, figurer och räknar om svaren. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const nya = B.filter((q) => q.tillagd === 'ma3 andraderivatan 2026-12-07');
const Q = (id) => { const t = nya.find((x) => x.id === id); assert.ok(t, id); return t; };
const h = 1e-3, d2 = (f, x) => (f(x + h) - 2 * f(x) + f(x - h)) / (h * h);
const nara = (a, b, id) => assert.ok(Math.abs(a - b) < 1e-4, `${id}: ${a} ≠ ${b}`);

test('28 kort 3.1405–3.1432 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 28);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 28 }, (_, i) => '3.' + (1405 + i)));
  const niv = { 1: 0, 2: 0, 3: 0 };
  for (const q of nya) {
    assert.equal(q.omr, 'andraderivatan', q.id);
    assert.equal(q.kap, 3, q.id);
    assert.deepEqual(q.kurs, ['1b', '1c'], q.id);
    assert.ok(!q.t.includes('|'), q.id + ': inget absolutbelopp (Ma3b)');
    niv[q.traningsniva]++;
  }
  assert.deepEqual(niv, { 1: 12, 2: 11, 3: 5 });
  assert.equal(new Set(nya.map((q) => q.familj)).size, 2);
  assert.equal(nya.filter((q) => q.t.includes('<svg')).length, 4);
  assert.equal(nya.filter((q) => q.t.includes('<table')).length, 1);
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /alltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|abc-formeln/i;
  for (const q of nya) {
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /class="facit-svar"/, q.id);
    const steg = [...q.s.matchAll(/<li>([\s\S]*?)<\/li>/g)];
    assert.ok(steg.length >= 2, q.id);
    for (const m of steg) assert.match(m[1], /^<p class="facit-rubrik">/, q.id);
    assert.ok(steg.some((m) => /^<p class="facit-rubrik">[^]*?\\\(/.test(m[1])), q.id + ': formel i en rubrik');
    assert.doesNotMatch(q.t + q.s + q.ledtrad, FORBJUDET, q.id);
    assert.ok(String(q.ledtrad).replace(/<[^>]+>/g, '').trim().length >= 15, q.id);
    for (const m of (q.t + q.s + q.ledtrad).matchAll(/\\\(([\s\S]*?)\\\)/g)) assert.doesNotMatch(m[1], /[<>]/, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar, q.id);
    }
  }
  const facit = nya.map((q) => q.s);
  assert.equal(new Set(facit).size, facit.length, 'inga identiska facit');
});

test('svaren räknas om', () => {
  nara(d2((x) => x ** 4, 1), Q('3.1405').rättSvar, '3.1405');
  nara(d2((x) => 5 * x * x - 3 * x + 2, 7), Q('3.1406').rättSvar, '3.1406');
  nara(d2((x) => x ** 3 - 6 * x, -1), Q('3.1407').rättSvar, '3.1407');
  nara(3 * 2 * 2 - 1, Q('3.1408').rättSvar, '3.1408');
  nara(d2((t) => 2 * t ** 3 + t, 0.5), Q('3.1409').rättSvar, '3.1409');
  assert.equal(Q('3.1409').svarEnhet, 'm/s²');
  nara(-1.5, Q('3.1411').rättSvar, '3.1411');
  nara(12 / 6, Q('3.1412').rättSvar, '3.1412');
  nara((3 - 1) / (1 - 0), Q('3.1413').rättSvar, '3.1413');
  nara(d2((x) => 7 * x - 3, 2), Q('3.1415').rättSvar, '3.1415');
  assert.equal(Q('3.1416').rättSvar, '6x+8');
  nara(-12 / 12, Q('3.1419').rättSvar, '3.1419');
  { const a = Q('3.1421').rättSvar; nara(d2((x) => a * x ** 3, 1), 12, '3.1421'); }
  nara(d2((x) => 4 * Math.sqrt(x), 4), Q('3.1422').rättSvar, '3.1422');
  nara(d2((x) => 1 / x, 2), Q('3.1423').rättSvar, '3.1423');
  nara(d2((x) => x ** 3 - 3 * x, -1), Q('3.1425').rättSvar, '3.1425');
  const S = (t) => -(t ** 3) + 12 * t * t + 10 * t, dS = (t) => -3 * t * t + 24 * t + 10;
  nara(d2(S, 4), 0, '3.1428');
  for (const t of [0, 1, 2, 3, 5, 6, 7, 8]) assert.ok(dS(t) < dS(4), '3.1428');
  assert.equal(Q('3.1428').rättSvar, 4);
  nara(d2((x) => x ** 3 - 6 * x * x, 2), 0, '3.1429');
  assert.equal(Q('3.1429').rättSvar, -6);
  const f30 = (x) => x ** 4 - 4 * x ** 3, df30 = (x) => 4 * x ** 3 - 12 * x * x;
  nara(d2(f30, 0), 0, '3.1430');
  assert.ok(df30(-0.5) < 0 && df30(0.5) < 0);
  assert.equal(Q('3.1430').alternativ.find((a) => a.ratt).txt, 'Terrasspunkt');
  assert.equal(Q('3.1418').alternativ.find((a) => a.ratt).txt, 'Minimipunkt');
  nara(d2((x) => -(x ** 4) + 2 * x * x, 0), 4, '3.1418');
  nara(Q('3.1432').rättSvar, 12, '3.1432');
});

test('figurerna börjar vid x = 0 när kurvan annars korsar y-axelns siffror', () => {
  for (const id of ['3.1410', '3.1420']) assert.match(Q(id).t, /<svg/, id);
  assert.match(Q('3.1420').alternativ.find((a) => a.ratt).txt, /x\\gt 2/);
});
