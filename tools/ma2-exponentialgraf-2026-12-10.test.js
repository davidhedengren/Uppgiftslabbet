'use strict';
/* Ma2 exponentialgraf, påfyllnad 2026-12-10 (agent/MA2_EXPONENTIALGRAF_2026-12-10.md): 32 kort 2.1902–2.1933 (omgång 23).
   Kontrollerar metadata, nivåer, facit, flerval, att figurernas texter står inom bilden och att varje svar stämmer. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'exponentialgraf';
const nya = B.filter((q) => q.tillagd === 'ma2 exponentialgraf 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const ut = (s) => Function('x', 'return ' + s.replace(/,/g, '.').replace(/\^/g, '**'));

test('32 kort 2.1902–2.1933 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1902 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 2, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
  const mr = nya.filter((q) => q.miniräknare).map((q) => q.id);
  assert.deepEqual(mr, ['2.1920', '2.1925', '2.1928', '2.1931', '2.1933']);
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|Endast svar|abc-formeln/;
  for (const q of nya) {
    const synlig = (q.t.replace(/<svg[\s\S]*?<\/svg>/g, '') + q.s + q.ledtrad + (q.alternativ || []).map((a) => a.txt + ' ' + (a.kommentar || '')).join(' '));
    assert.doesNotMatch(synlig, FORBJUDET, q.id);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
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

test('figurerna: texter inom bilden och inga negativa tal på y-axeln', () => {
  const medFigur = nya.filter((q) => /<svg/.test(q.t));
  assert.equal(medFigur.length, 27);
  for (const q of medFigur) {
    const svg = q.t.match(/<svg[^>]*viewBox="0 0 ([\d.]+) ([\d.]+)"[\s\S]*?<\/svg>/);
    const [W, H] = [Number(svg[1]), Number(svg[2])];
    for (const m of svg[0].matchAll(/<text x="(-?[\d.]+)" y="(-?[\d.]+)"[^>]*text-anchor="(\w+)"[^>]*>([^<]*)</g)) {
      const [x, y, anc, s] = [Number(m[1]), Number(m[2]), m[3], m[4]];
      const w = 7.5 * s.length, xa = anc === 'end' ? x - w : anc === 'middle' ? x - w / 2 : x;
      assert.ok(xa >= 0 && xa + w <= W + 2 && y >= 10 && y <= H - 2, `${q.id}: ”${s}” utanför bilden`);
    }
    assert.match(svg[0], /role="img"|aria-label/, q.id);
  }
});

test('inga svar upprepar ett annat kort i området', () => {
  const omr = B.filter((q) => q.omr === OMR && q.svarstyp !== 'alternativ' && q.rättSvar != null);
  for (const q of nya.filter((x) => x.svarstyp !== 'alternativ')) {
    const krock = omr.filter((w) => w.id !== q.id && JSON.stringify(w.rättSvar) === JSON.stringify(q.rättSvar)).map((w) => w.id);
    assert.deepEqual(krock, [], q.id);
  }
});

test('varje svar stämmer', () => {
  const R = (id) => Q(id).rättSvar, nara = (a, b) => Math.abs(a - b) < 1e-9;
  assert.equal(R('2.1902'), 5 * 2 ** 3);
  assert.ok(nara(R('2.1903'), 10 / 25));
  assert.equal(R('2.1905'), 12000);
  assert.ok(nara(1 + R('2.1907') / 100, 1.35));
  assert.equal(R('2.1909'), 4 * 2 ** -2);
  assert.equal(R('2.1910'), 64 / 2);
  assert.equal(R('2.1911'), 2 * 3 ** 2);
  assert.ok(nara(R('2.1912'), 60 * 0.95));
  assert.equal(120 * 2 ** (R('2.1914') / 50), 240);
  assert.ok(nara(1 - R('2.1915') / 100, 90 / 120));
  for (const [id, f] of [['2.1916', (x) => 40 * 0.5 ** x], ['2.1924', (x) => 96 * 0.5 ** x]])
    for (const x of [0, 1, 2.5, -1]) assert.ok(nara(ut(R(id))(x), f(x)), id);
  assert.ok(nara(ut(R('2.1924'))(1), 48) && nara(ut(R('2.1924'))(3), 12));
  assert.ok(nara(8 * 2 ** R('2.1917'), 0.5));
  assert.ok(nara(R('2.1918'), 2 * 1.5 ** 2));
  assert.ok(nara(1 + R('2.1919') / 100, 85 / 50));
  assert.ok(nara(R('2.1920'), Math.round(1000 * 1.2 ** 5 * 100) / 100));
  assert.ok(nara(R('2.1922') * 1.5, 90) && nara(R('2.1922') * 1.5 ** 2, 135));
  const n = R('2.1925'), L = (x) => 1000 * 1.1 ** x, N = (x) => 2500 * 1.03 ** x;
  assert.ok(L(n) > N(n) && L(n - 1) < N(n - 1));
  assert.ok(nara(36 / (2 / 3), R('2.1926')));
  assert.equal(R('2.1927'), 4 * Math.sqrt(64 / 4));
  const k = R('2.1928'); assert.ok(0.96 ** k < 0.5 && 0.96 ** (k - 1) > 0.5);
  assert.ok(nara(R('2.1929'), 12 / (Math.sqrt(27 / 12)) ** 2));
  const [x0, y0] = R('2.1930'); assert.equal(3 * 2 ** x0, y0); assert.equal(192 * 0.5 ** x0, y0);
  assert.ok(nara(R('2.1931'), 200 * 0.5 ** (12.5 / 5)));
  const [C, a] = R('2.1932'); assert.ok(nara(C * a ** -1, 50) && nara(C * a ** 2, 3.2));
  const D = R('2.1933'); assert.ok(nara(10 * 1.2 ** 3, D * 0.8 ** 3));
  const ratt = (id) => Q(id).alternativ.find((x) => x.ratt).txt;
  assert.match(ratt('2.1904'), /0\{,\}95/); assert.equal(ratt('2.1906'), 'Graf C'); assert.match(ratt('2.1908'), /6\\cdot0\{,\}5/);
  assert.match(ratt('2.1913'), /16/); assert.match(ratt('2.1921'), /^Ämne A/); assert.match(ratt('2.1923'), /aldrig/);
});
