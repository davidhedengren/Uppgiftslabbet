'use strict';
/* Ma2 faktorisering, påfyllnad 2026-12-10 (agent/MA2_FAKTORISERING_2_2026-12-10.md):
   32 kort 1.1465–1.1496 (omgång 28). Kontrollerar metadata, nivåer, facit, flerval, figurer och varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'faktorisering';
const nya = B.filter((q) => q.tillagd === 'ma2 faktorisering 2 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };

/* Enkelt uttryck i x, y, a, n → JS-funktion för att jämföra en faktorisering med originalet i några punkter. */
const fn = (s) => Function('x', 'y', 'a', 'b', 'n', 'return ' + s.replace(/\^/g, '**').replace(/(\d)([xyabn(])/g, '$1*$2').replace(/([xyabn])([xyabn])/g, '$1*$2').replace(/\)\(/g, ')*(').replace(/([xyabn])\(/g, '$1*('));
const lika = (u, v) => { for (const t of [-2.3, -0.7, 0.4, 1.9, 3.1]) assert.ok(Math.abs(fn(u)(t, t + 0.3, t - 0.6, t + 1.1, t) - fn(v)(t, t + 0.3, t - 0.6, t + 1.1, t)) < 1e-9, `${u} ≠ ${v}`); };

test('32 kort 1.1465–1.1496 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1465 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 1, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    assert.equal(q.miniräknare, false, q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|Endast svar|abc-formeln/;
  for (const q of nya) {
    const synlig = q.t.replace(/<svg[\s\S]*?<\/svg>/g, '') + q.s + q.ledtrad + (q.alternativ || []).map((a) => a.txt + ' ' + (a.kommentar || '')).join(' ');
    assert.doesNotMatch(synlig, FORBJUDET, q.id);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.equal((q.s.match(/<div/g) || []).length, (q.s.match(/<\/div>/g) || []).length, q.id + ': balanserade div');
    assert.doesNotMatch(q.s, /<p><\/p>/, q.id);
    assert.match(q.s, /facit-svar/, q.id);
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 20, q.id);
    assert.equal(q.kgInstruktion, undefined, q.id);
    if (q.svarstyp === 'alternativ') {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.ok(!q.alternativ[0].ratt, q.id);
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
    }
  }
});

test('figurerna: texter inom bilden', () => {
  const medFigur = nya.filter((q) => /<svg/.test(q.t));
  assert.deepEqual(medFigur.map((q) => q.id), ['1.1483']);
  for (const q of medFigur) {
    const svg = q.t.match(/<svg[^>]*viewBox="0 0 ([\d.]+) ([\d.]+)"[\s\S]*?<\/svg>/);
    const [W, H] = [Number(svg[1]), Number(svg[2])];
    for (const m of svg[0].matchAll(/<text x="(-?[\d.]+)" y="(-?[\d.]+)"[^>]*text-anchor="(\w+)"[^>]*>([^<]*)</g)) {
      const [x, y, anc, s] = [Number(m[1]), Number(m[2]), m[3], m[4]];
      const w = 7.5 * s.length, xa = anc === 'end' ? x - w : anc === 'middle' ? x - w / 2 : x;
      assert.ok(xa >= 0 && xa + w <= W && y >= 12 && y <= H - 2, `${q.id}: ”${s}” utanför bilden`);
    }
  }
});

test('inga svar och inga frågetexter upprepar ett annat kort i området', () => {
  const omr = B.filter((q) => q.omr === OMR);
  const text = (t) => t.replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, '').trim();
  for (const q of nya) {
    if (q.svarstyp !== 'alternativ') {
      const krock = omr.filter((w) => w.id !== q.id && w.svarstyp !== 'alternativ' && JSON.stringify(w.rättSvar) === JSON.stringify(q.rättSvar));
      assert.deepEqual(krock.map((w) => w.id), [], q.id);
    }
    assert.deepEqual(omr.filter((w) => w.id !== q.id && text(w.t) === text(q.t)).map((w) => w.id), [], q.id);
  }
});


test('faktoriseringarna är lika med originaluttrycken', () => {
  const fak = { '1.1465': '8x-12', '1.1466': '3x^2+x', '1.1467': '10ab-15b', '1.1468': '25x^2-9', '1.1469': 'x^2-8x+16', '1.1470': '81-x^2',
    '1.1477': '9x^2+30x+25', '1.1478': '2x^3-50x', '1.1479': 'x^2y-xy^2', '1.1483': 'x^2+x-12', '1.1484': '2x^2-8x+8',
    '1.1487': 'x^2-x-20', '1.1488': '16x^4-1', '1.1494': 'x^4-5x^2+4' };
  for (const [id, orig] of Object.entries(fak)) {
    // 1.1467 och 1.1479 bryter ut största gemensamma faktor och har formatet största_faktor sedan felrapporten 2026-12-11.
    assert.equal(Q(id).svarFormat, ['1.1467', '1.1479'].includes(id) ? 'största_faktor' : 'faktoriserat', id);
    assert.match(Q(id).rättSvar, /\(/, id);
    lika(Q(id).rättSvar, orig);
  }
  assert.equal(Q('1.1475').rättSvar, 'x+5'); lika('(x-5)(x+5)', 'x^2-25');
  assert.equal(Q('1.1491').rättSvar, 'x+7'); lika('(x+2)(x+7)', 'x^2+9x+14');
});

test('lösningar och talsvar stämmer', () => {
  const ekv = { '1.1471': '(x-6)(x+1)', '1.1472': 'x^2-11x', '1.1473': 'x^2-64', '1.1481': '16x^2-25', '1.1482': '4x^2+20x',
    '1.1489': 'x^3-49x', '1.1490': 'x(x-3)-2(x-3)', '1.1492': 'x^3+2x^2-9x-18' };
  for (const [id, v] of Object.entries(ekv)) {
    assert.equal(Q(id).svarsstruktur, 'mängd', id);
    for (const r of Q(id).rättSvar) assert.ok(Math.abs(fn(v)(r, 0, 0, 0, 0)) < 1e-9, id + ' ' + r);
  }
  assert.equal(fn('x^2+14x+49')(Q('1.1480').rättSvar), 0);
  assert.equal(Q('1.1476').rättSvar, 75 ** 2 - 25 ** 2); assert.equal(Q('1.1485').rättSvar, 1001 ** 2 - 999 ** 2);
  const b = Q('1.1493').rättSvar; assert.equal(9 - 3 * b - 12, 0);
  const [a2, b2] = Q('1.1495').rättSvar;
  for (const r of [2, -5]) assert.equal(r ** 3 + a2 * r * r + b2 * r, 0);
  for (const k of Q('1.1496').rättSvar) assert.equal(k * k - 4 * 36, 0, 'diskriminanten är noll');
  const ratt = (id) => Q(id).alternativ.find((x) => x.ratt).txt;
  assert.equal(ratt('1.1474'), '\\((x+3)^2\\)'); assert.match(ratt('1.1486'), /x=0/);
});
