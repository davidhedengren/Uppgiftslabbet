'use strict';
/* Ma2 geometriska_begrepp_definitioner, påfyllnad 2026-12-10 (agent/MA2_GEOMETRISKA_BEGREPP_2026-12-10.md):
   32 kort 3.2178–3.2209 (omgång 24). Kontrollerar metadata, nivåer, facit, flerval, figurernas texter och varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'geometriska_begrepp_definitioner';
const nya = B.filter((q) => q.tillagd === 'ma2 geometriska begrepp 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };

test('32 kort 3.2178–3.2209 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '3.' + (2178 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 3, q.id); assert.deepEqual(q.kurs, ['2b', '2c'], q.id);
    assert.equal(q.miniräknare, false, q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
    if (q.svarstyp === 'numeriskt' && !['3.2191', '3.2200', '3.2207'].includes(q.id)) assert.equal(q.svarEnhet, '°', q.id);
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
    assert.doesNotMatch(q.s, /\. [a-zåäö][a-zåäö]+vinklar vid/, q.id + ': liten bokstav efter punkt');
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

test('figurerna: texter inom bilden och med vit kant', () => {
  const medFigur = nya.filter((q) => /<svg/.test(q.t));
  assert.equal(medFigur.length, 17);
  for (const q of medFigur) {
    const svg = q.t.match(/<svg[^>]*viewBox="0 0 ([\d.]+) ([\d.]+)"[\s\S]*?<\/svg>/);
    const [W, H] = [Number(svg[1]), Number(svg[2])];
    for (const m of svg[0].matchAll(/<text x="(-?[\d.]+)" y="(-?[\d.]+)"[^>]*text-anchor="(\w+)"([^>]*)>([^<]*)</g)) {
      const [x, y, anc, attr, s] = [Number(m[1]), Number(m[2]), m[3], m[4], m[5]];
      const w = 7.5 * s.length, xa = anc === 'end' ? x - w : anc === 'middle' ? x - w / 2 : x;
      assert.ok(xa >= 0 && xa + w <= W && y >= 12 && y <= H - 2, `${q.id}: ”${s}” utanför bilden`);
      assert.match(attr, /stroke="#fff"/, `${q.id}: ”${s}” saknar vit kant`);
    }
    for (const m of svg[0].matchAll(/<line x1="(-?[\d.]+)" y1="(-?[\d.]+)" x2="(-?[\d.]+)" y2="(-?[\d.]+)"/g))
      for (const v of m.slice(1, 5).map(Number)) assert.ok(v >= 0 && v <= Math.max(W, H), `${q.id}: linje utanför bilden`);
    for (const m of svg[0].matchAll(/<line x1="(-?[\d.]+)" y1="(-?[\d.]+)" x2="(-?[\d.]+)" y2="(-?[\d.]+)"/g)) {
      const [x1, y1, x2, y2] = m.slice(1, 5).map(Number);
      assert.ok(Math.min(x1, x2) >= 0 && Math.max(x1, x2) <= W && Math.min(y1, y2) >= 0 && Math.max(y1, y2) <= H, `${q.id}: linje utanför bilden`);
    }
  }
});

test('inga svar och inga frågetexter upprepar ett annat kort i området', () => {
  const omr = B.filter((q) => q.omr === OMR);
  for (const q of nya) {
    if (q.svarstyp !== 'alternativ') {
      const krock = omr.filter((w) => w.id !== q.id && w.svarstyp !== 'alternativ' && JSON.stringify(w.rättSvar) === JSON.stringify(q.rättSvar));
      assert.deepEqual(krock.map((w) => w.id), [], q.id);
    }
    const text = (t) => t.replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, '').trim();
    const lika = omr.filter((w) => w.id !== q.id && text(w.t) === text(q.t));
    assert.deepEqual(lika.map((w) => w.id), [], q.id);
  }
});

test('varje svar stämmer', () => {
  const R = (id) => Q(id).rättSvar;
  assert.equal(R('3.2178'), 180 - 38); assert.equal(R('3.2179'), 64); assert.equal(R('3.2181'), 90 - 27); assert.equal(R('3.2182'), 180 - 49);
  assert.equal(R('3.2183'), 180 - 90 - 37); assert.equal(R('3.2186'), 90 - 34); assert.equal(R('3.2187'), 74); assert.equal(R('3.2189'), 118 / 2);
  assert.equal(R('3.2190'), 180 - 71);
  const x = R('3.2191'); assert.equal(2 * x + 16 + 4 * x - 4, 180);
  const v = R('3.2192'); assert.equal(v + v + 2 * v, 180);
  assert.equal(R('3.2193'), (8 - 2) * 180 / 8); assert.equal(R('3.2194'), (10 - 2) * 180); assert.equal(R('3.2195'), 180 - 63);
  assert.equal(R('3.2196') * 2 + 40, 180); assert.equal(R('3.2197') * 6, 180); assert.equal(R('3.2198'), 32 + 46);
  const n = R('3.2200'); assert.equal((n - 2) * 180 / n, 156);
  assert.equal(R('3.2201'), 180 - 52 - 61);
  const w = R('3.2202'); assert.equal((90 - w) + (180 - w), 200);
  assert.equal(R('3.2203'), 6 * 360 / 15); assert.equal(R('3.2204'), (180 - 80) / 2);
  const t = 18; assert.equal(2 * t + 8 + 3 * t - 4 + 5 * t - 4, 180); assert.equal(R('3.2205'), Math.max(2 * t + 8, 3 * t - 4, 5 * t - 4));
  assert.equal(R('3.2206') - 46 + R('3.2206'), 180);
  assert.equal((R('3.2207') - 2) * 180, 3240);
  const A = R('3.2208'); assert.equal(A + 2 * A + 2 * A, 180);
  assert.equal(90 + R('3.2209') / 2, 130);
  const ratt = (id) => Q(id).alternativ.find((a) => a.ratt).txt;
  assert.equal(ratt('3.2180'), 'Trubbig vinkel'); assert.equal(ratt('3.2184'), 'Romb'); assert.equal(ratt('3.2185'), '\\(BC\\)');
  assert.equal(ratt('3.2188'), 'Trubbvinklig'); assert.equal(ratt('3.2199'), 'En kvadrat är alltid en romb.');
});
