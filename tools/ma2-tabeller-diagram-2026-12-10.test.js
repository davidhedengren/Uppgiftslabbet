'use strict';
/* Ma2 tabeller och diagram, påfyllnad 2026-12-10 (agent/MA2_TABELLER_DIAGRAM_2026-12-10.md):
   32 kort 4.2166–4.2197 (omgång 36). Kontrollerar metadata, nivåer, facit, flerval, figurer och varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'tabeller_diagram';
const nya = B.filter((q) => q.tillagd === 'ma2 tabeller diagram 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };

test('32 kort 4.2166–4.2197 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '4.' + (2166 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 4, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    assert.equal(typeof q.miniräknare, 'boolean', q.id); assert.equal(q.geogebra, false, q.id);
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
    assert.doesNotMatch(q.t, /^<p>(Tabellen|Grafen) visar/, q.id + ': stilguiden, ”I tabellen visas”');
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
  assert.deepEqual(medFigur.map((q) => q.id), ['4.2166', '4.2167', '4.2169', '4.2171', '4.2173', '4.2174', '4.2177', '4.2178', '4.2179', '4.2180',
    '4.2183', '4.2185', '4.2187', '4.2188', '4.2190', '4.2192', '4.2193', '4.2194', '4.2195', '4.2197']);
  for (const q of medFigur) {
    const svg = q.t.match(/<svg[^>]*viewBox="0 0 ([\d.]+) ([\d.]+)"[\s\S]*?<\/svg>/);
    const [W, H] = [Number(svg[1]), Number(svg[2])];
    assert.match(svg[0], /aria-label="[^"]{20,}"/, q.id);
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
  const nyckel = (v) => JSON.stringify(Array.isArray(v) ? v.map(Number) : Number.isFinite(Number(v)) ? Number(v) : v);
  for (const q of nya) {
    if (q.svarstyp !== 'alternativ') {
      const krock = omr.filter((w) => w.id !== q.id && w.svarstyp !== 'alternativ' && w.rättSvar != null && nyckel(w.rättSvar) === nyckel(q.rättSvar));
      assert.deepEqual(krock.map((w) => w.id), [], q.id);
    }
    assert.deepEqual(omr.filter((w) => w.id !== q.id && text(w.t) === text(q.t)).map((w) => w.id), [], q.id);
  }
});

test('svaren räknas om från uppgifternas data', () => {
  const R = (id) => Q(id).rättSvar;
  assert.equal(R('4.2166'), 17 - 10);
  assert.equal(R('4.2167'), Math.max(12, 18, 26, 31, 27, 19, 15));
  assert.equal(R('4.2168'), (8 * 60 + 8) - (7 * 60 + 49));
  assert.equal(R('4.2169'), 0.06 * 800);
  assert.equal(R('4.2170'), 4 + 11);
  assert.equal(R('4.2172'), 156 / (156 + 84) * 100);
  /* 4.2173: A = 10 + 0,75v och B = 2 + 1,75v möts vid v = 8. */
  assert.equal(10 + 0.75 * R('4.2173'), 2 + 1.75 * R('4.2173'));
  assert.equal(R('4.2174'), 3 + 7);
  assert.equal(R('4.2175'), 63 / 360 * 100);
  assert.equal(R('4.2176'), 27 + 12);
  assert.equal(R('4.2177'), Math.round(0.62 * 650));
  assert.equal(R('4.2178'), (660 - 500) / 500 * 100);
  assert.deepEqual(R('4.2179'), [69 - 60, (69 - 60) / 60 * 100]);
  assert.equal(R('4.2180'), (10 + 7 + 14) - (10 + 7));
  assert.ok(Math.abs(R('4.2181') - 72 / 170 * 100) < 0.05);
  assert.equal(R('4.2182'), 117 + 129);
  assert.equal(R('4.2183'), Math.round(54 / 0.36));
  assert.equal(R('4.2184'), (0 * 3 + 1 * 5 + 2 * 6 + 3 * 4 + 4 * 2) / 20);
  assert.ok(Math.abs(R('4.2187') - Math.max((160 - 125) / 125, (492 - 400) / 400) * 100) < 1e-9);
  assert.equal(R('4.2188'), (0.3 * 300 + 0.4 * 450) / 750 * 100);
  assert.equal(R('4.2189'), 142 * 5 - (128 + 135 + 150 + 141));
  assert.equal(R('4.2191'), Math.max(84 / 56, 42 / 24));
  assert.equal(R('4.2192'), (15 * 6 + 25 * 14 + 35 * 12 + 45 * 8) / 40);
  assert.ok(Math.abs(R('4.2193') - 0.45 * 200 / (0.35 * 240 + 0.45 * 200) * 100) < 0.05);
  assert.equal(Math.round(R('4.2194')), Math.round(400 * 1.25 * 0.8 * 1.15));
  assert.equal(R('4.2195'), (0.5 * 12000 + 3000) / 15000 * 360);
  const x = R('4.2196') / 100; assert.ok(Math.abs(0.25 * x + 0.55 * (1 - x) - 0.34) < 1e-12);
  assert.equal(R('4.2197')[0], 18900 * 126 / 168 * 0.8); assert.equal(R('4.2197')[1], 40);
  /* Medianen i 4.2185: resultat nummer 13 av 25 ligger i tredje klassen (2 + 5 < 13 ≤ 2 + 5 + 9). */
  assert.ok(2 + 5 < 13 && 13 <= 2 + 5 + 9);
  const ratt = (id) => Q(id).alternativ.find((v) => v.ratt).txt;
  assert.equal(ratt('4.2171'), 'Schack'); assert.equal(ratt('4.2185'), '20–30 poäng'); assert.equal(ratt('4.2186'), '1,5 kg');
  assert.match(ratt('4.2190'), /12,5 %/); assert.equal((48 - 42) / 48, 0.125);
  for (const [id, v] of [['4.2179', ['procentenheter', '%']], ['4.2197', ['kr', '%']]]) {
    assert.equal(Q(id).svarsstruktur, 'ordnad', id); assert.deepEqual(Q(id).svarEnhet, v, id);
  }
});

test('miniräknare där det behövs för division och procent, inte för ren avläsning', () => {
  assert.deepEqual(nya.filter((q) => q.miniräknare).map((q) => q.id), ['4.2172', '4.2175', '4.2177', '4.2178', '4.2179', '4.2181', '4.2183',
    '4.2184', '4.2186', '4.2187', '4.2188', '4.2189', '4.2190', '4.2191', '4.2192', '4.2193', '4.2194', '4.2195', '4.2196', '4.2197']);
});
