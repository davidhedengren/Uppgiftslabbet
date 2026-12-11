'use strict';
/* Ma2 faktorisering, påfyllnad 2026-12-10 (agent/MA2_FAKTORISERING_2026-12-10.md):
   32 kort 1.1433–1.1464 (omgång 27). Kontrollerar metadata, nivåer, facit, flerval, figurer och varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'faktorisering';
const nya = B.filter((q) => q.tillagd === 'ma2 faktorisering 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };

/* Enkelt uttryck i x, y, a, n → JS-funktion för att jämföra en faktorisering med originalet i några punkter. */
const fn = (s) => Function('x', 'y', 'a', 'n', 'return ' + s.replace(/\^/g, '**').replace(/(\d)([xyan(])/g, '$1*$2').replace(/\)\(/g, ')*(').replace(/([xyan])\(/g, '$1*('));
const lika = (u, v) => { for (const t of [-2.3, -0.7, 0.4, 1.9, 3.1]) assert.ok(Math.abs(fn(u)(t, t, t, t) - fn(v)(t, t, t, t)) < 1e-9, `${u} ≠ ${v}`); };

test('32 kort 1.1433–1.1464 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1433 + i)));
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
  assert.deepEqual(medFigur.map((q) => q.id), ['1.1443', '1.1459']);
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
  const fak = { '1.1433': '6x+18', '1.1434': 'x^2-5x', '1.1435': '9a^2+6a', '1.1436': 'x^2-49', '1.1437': '25-y^2', '1.1438': 'x^2+12x+36',
    '1.1445': '4x^2-20x+25', '1.1446': '5x^2-45', '1.1447': 'x^3-10x^2+25x', '1.1451': 'x^2-2x-15', '1.1455': 'x^2+7x+12',
    '1.1456': 'x^4-16', '1.1459': 'x^2-4', '1.1462': '3x^3-12x^2-15x' };
  for (const [id, orig] of Object.entries(fak)) {
    // 1.1435 bryter ut största gemensamma faktor och har formatet största_faktor sedan felrapporten 2026-12-11.
    assert.equal(Q(id).svarFormat, id === '1.1435' ? 'största_faktor' : 'faktoriserat', id);
    assert.match(Q(id).rättSvar, /\(/, id);
    lika(Q(id).rättSvar, orig);
  }
  assert.equal(Q('1.1443').rättSvar, 'x+3'); lika('x(x+3)', 'x^2+3x');
});

test('lösningar och talsvar stämmer', () => {
  const ekv = { '1.1439': 'x(x+4)', '1.1440': 'x^2+9x', '1.1441': 'x^2-100', '1.1449': '6x^2-30x', '1.1450': '9x^2-4', '1.1452': '(2x-1)(x+5)',
    '1.1457': 'x^3-6x^2+9x', '1.1458': '(x+1)^2-4(x+1)', '1.1460': 'x^3-x^2-4x+4', '1.1464': '(x^2-4)^2-(x+2)^2' };
  for (const [id, v] of Object.entries(ekv)) {
    assert.equal(Q(id).svarsstruktur, 'mängd', id);
    for (const r of Q(id).rättSvar) assert.ok(Math.abs(fn(v)(r, 0, 0, 0)) < 1e-9, id + ' ' + r);
  }
  assert.equal(fn('x^2-6x+9')(Q('1.1448').rättSvar), 0);
  assert.equal(Q('1.1444').rättSvar, 102 ** 2 - 98 ** 2); assert.equal(Q('1.1453').rättSvar, (88 ** 2 - 12 ** 2) / 100);
  assert.equal(7 ** 2 + 7 * Q('1.1461').rättSvar - 28, 0);
  const prim = (v) => v > 1 && Array.from({ length: Math.floor(Math.sqrt(v)) - 1 }, (_, i) => i + 2).every((d) => v % d);
  assert.deepEqual(Array.from({ length: 101 }, (_, i) => i - 50).filter((n) => prim(n * n + 2 * n - 8)), [...Q('1.1463').rättSvar].sort((a, b) => a - b));
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('1.1442'), '\\((x-4)(x+4)\\)'); assert.equal(ratt('1.1454'), '\\(4x(x+5)\\)');
});
