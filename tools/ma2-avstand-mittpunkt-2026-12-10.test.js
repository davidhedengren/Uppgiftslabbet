'use strict';
/* Ma2 avståndsformeln och mittpunktsformeln, påfyllnad 2026-12-10 (agent/MA2_AVSTAND_MITTPUNKT_2026-12-10.md):
   32 kort 3.2210–3.2241 (omgång 41). Kontrollerar metadata, nivåer, facit, flerval, figurer och varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const ROT = path.join(__dirname, '..');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(ROT, 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'avstandsformeln_mittpunktsformeln';
const nya = B.filter((q) => q.tillagd === 'ma2 avstånd mittpunkt 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };

test('32 kort 3.2210–3.2241 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '3.' + (2210 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 3, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    assert.equal(q.geogebra, false, q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
  /* Miniräknare bara där roten inte går jämnt upp eller talen är stora. */
  assert.deepEqual(nya.filter((q) => q.miniräknare).map((q) => q.id), ['3.2212', '3.2216', '3.2218', '3.2226', '3.2228', '3.2229', '3.2241']);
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
  assert.deepEqual(medFigur.map((q) => q.id), ['3.2210', '3.2211', '3.2217', '3.2218', '3.2221', '3.2222', '3.2224', '3.2226',
    '3.2228', '3.2233', '3.2235', '3.2239']);
  for (const q of medFigur) {
    const svg = q.t.match(/<svg[^>]*viewBox="0 0 ([\d.]+) ([\d.]+)"[\s\S]*?<\/svg>/);
    const [W, H] = [Number(svg[1]), Number(svg[2])];
    assert.match(svg[0], /aria-label="[^"]{20,}"/, q.id);
    for (const m of svg[0].matchAll(/<text x="(-?[\d.]+)" y="(-?[\d.]+)"[^>]*>([^<]*)</g)) {
      const [x, y, s] = [Number(m[1]), Number(m[2]), m[3]];
      const anc = (m[0].match(/text-anchor="(\w+)"/) || [, 'start'])[1];
      const w = 7.5 * s.length, xa = anc === 'end' ? x - w : anc === 'middle' ? x - w / 2 : x;
      assert.ok(xa >= 0 && xa + w <= W && y >= 10 && y <= H - 2, `${q.id}: ”${s}” utanför bilden`);
    }
  }
});

test('inga svar och inga frågetexter upprepar ett annat kort i området', () => {
  const omr = B.filter((q) => q.omr === OMR);
  const text = (t) => t.replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, '').trim();
  const nyckel = (v) => JSON.stringify(Array.isArray(v) ? v.map((x) => (Array.isArray(x) ? x.map(Number) : Number(x))) : Number.isFinite(Number(v)) ? Number(v) : v);
  for (const q of nya) {
    if (q.svarstyp !== 'alternativ') {
      const krock = omr.filter((w) => w.id !== q.id && w.svarstyp !== 'alternativ' && w.rättSvar != null && nyckel(w.rättSvar) === nyckel(q.rättSvar));
      assert.deepEqual(krock.map((w) => w.id), [], q.id);
    }
    assert.deepEqual(omr.filter((w) => w.id !== q.id && text(w.t) === text(q.t)).map((w) => w.id), [], q.id);
  }
});

const avst = (a, b) => Math.hypot(b[0] - a[0], b[1] - a[1]);
const mitt = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
const nara = (a, b, e, id) => assert.ok(Math.abs(a - b) <= e, `${id}: ${a} ≠ ${b}`);

test('svaren räknas om från uppgifternas data', () => {
  const R = (id) => Q(id).rättSvar;
  const ratt = (id) => Q(id).alternativ.find((v) => v.ratt).txt;
  assert.deepEqual(R('3.2210'), mitt([3, -4], [9, 2]));
  assert.equal(R('3.2211'), avst([-5, -3], [-5, 6]));
  assert.equal(R('3.2212'), avst([0, 0], [-20, 21]));
  assert.equal(ratt('3.2213'), '\\(\\dfrac{2+10}{2}\\)'); assert.equal(ratt('3.2214'), '\\(\\sqrt{(4-1)^2+(6-2)^2}\\)');
  assert.deepEqual(R('3.2215'), mitt([-6, 3], [4, -5]));
  assert.equal(R('3.2216'), avst([2, 3], [26, 13]));
  assert.deepEqual(R('3.2217'), mitt([-3, 5], [-3, -9]));
  nara(R('3.2218'), avst([-2, -1], [4, 3]), 0.005, '3.2218');
  assert.deepEqual(R('3.2219'), mitt([1, 4], [6, -3]));
  assert.equal(R('3.2220'), avst([-7, -2], [5, -2]));
  assert.deepEqual(R('3.2221'), mitt([0, 0], [100, 64]));
  assert.equal(R('3.2222'), 5 + 12 + avst([0, 0], [5, 12]));
  const naermast = [[6, 3], [-2, 7], [5, -5], [-7, 0]].sort((a, b) => avst([0, 0], a) - avst([0, 0], b))[0];
  assert.deepEqual(naermast, [6, 3]); assert.equal(ratt('3.2223'), '\\(P=(6,\\ 3)\\)');
  assert.deepEqual(mitt([-3, 6], R('3.2224')), [1, 2]);
  assert.deepEqual(R('3.2225'), [...mitt([-1, -4], [7, 2]), avst([-1, -4], [7, 2]) / 2]);
  nara(R('3.2226')[0], avst([-2, 0], [1, 5]), 0.005, '3.2226'); nara(R('3.2226')[1], avst([4, 0], [1, 5]), 0.005, '3.2226');
  assert.equal(R('3.2227'), avst([2, 1], [10, 7]) * 50);
  nara(R('3.2228'), avst(mitt([-4, -2], [6, 4]), [6, 3]), 0.005, '3.2228');
  nara(R('3.2229'), avst([-1, -2], [7, 3]), 0.005, '3.2229');
  assert.deepEqual(mitt([-5, 3], R('3.2230')), [2, 0]);
  const pa = [[4, 6], [5, 6], [3, 7], [6, 3]].filter((v) => avst([1, 2], v) === 5);
  assert.deepEqual(pa, [[4, 6]]); assert.equal(ratt('3.2231'), '\\((4,\\ 6)\\)');
  assert.equal(R('3.2232'), -10); assert.equal(avst([1, -2], [7, -10]), 10);
  assert.deepEqual(mitt([6, 2], R('3.2233')), mitt([1, 1], [9, 7]));
  assert.equal(avst([0, R('3.2234')], [4, 1]), avst([0, R('3.2234')], [-2, 5]));
  const s2 = (a, b) => avst(a, b) ** 2;
  nara(s2([1, 1], [5, 3]) + s2([5, 3], [3, 7]), s2([1, 1], [3, 7]), 1e-9, '3.2235'); assert.equal(ratt('3.2235'), 'Vid \\(B\\)');
  assert.deepEqual(R('3.2236'), mitt([-4, 8], mitt([-4, 8], [12, 0])));
  nara(R('3.2237'), s2([1, 2], [9, 6]) / 2, 1e-9, '3.2237');
  const P = R('3.2238'); assert.equal(P[1], 2 * P[0]); nara(avst(P, [-1, 3]), avst(P, [5, -1]), 1e-9, '3.2238');
  nara(avst([-3, -1], [1, 5]), avst([5, -1], [1, 5]), 1e-9, '3.2239'); assert.equal(R('3.2239'), 8 * 6 / 2);
  assert.equal(avst([-5, 0], [3, 6]), 10); assert.equal(avst([11, 0], [3, 6]), 10); assert.equal(R('3.2240'), 16 * 6 / 2);
  const c = R('3.2241')[0]; assert.equal(avst([0, c], [2, 7]), avst([0, c], [6, 3])); nara(R('3.2241')[1], avst([0, c], [2, 7]), 0.005, '3.2241');
  for (const id of ['3.2210', '3.2215', '3.2219', '3.2224', '3.2225', '3.2226', '3.2233', '3.2238', '3.2241']) assert.equal(Q(id).svarsstruktur, 'ordnad', id);
});
