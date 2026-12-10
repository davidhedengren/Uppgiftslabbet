'use strict';
/* Ma2 ekvationssystem i tillämpningar, påfyllnad 2026-12-10 (agent/MA2_EKVATIONSSYSTEM_TILLAMPNINGAR_2026-12-10.md):
   32 kort 1.1657–1.1688 (omgång 38). Kontrollerar metadata, nivåer, facit, flerval, figurer och varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'ekvationssystem_tillampningar';
const nya = B.filter((q) => q.tillagd === 'ma2 ekvationssystem tillampningar 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };

test('32 kort 1.1657–1.1688 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '1.' + (1657 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 1, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    assert.equal(typeof q.miniräknare, 'boolean', q.id); assert.equal(q.geogebra, false, q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|Endast svar|abc-formeln|i stället/;
  for (const q of nya) {
    const synlig = q.t.replace(/<svg[\s\S]*?<\/svg>/g, '') + q.s + q.ledtrad + (q.alternativ || []).map((a) => a.txt + ' ' + (a.kommentar || '')).join(' ');
    assert.doesNotMatch(synlig, FORBJUDET, q.id);
    assert.doesNotMatch(q.t, /(Tabellen|Grafen|Figuren|Diagrammet) visar/, q.id + ': stilguiden, ”I figuren visas”');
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
  assert.deepEqual(medFigur.map((q) => q.id), ['1.1659', '1.1660', '1.1664', '1.1667', '1.1670', '1.1672', '1.1681', '1.1683']);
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
  const R = (id) => Q(id).rättSvar, nara = (a, b, id) => assert.ok(Math.abs(a - b) < 1e-9, `${id}: ${a} ≠ ${b}`);
  /* Löser a1x+b1y=c1, a2x+b2y=c2. */
  const los = ([a1, b1, c1], [a2, b2, c2]) => { const d = a1 * b2 - a2 * b1; return [(c1 * b2 - c2 * b1) / d, (a1 * c2 - a2 * c1) / d]; };
  const lika = (id, e1, e2) => { const [x, y] = los(e1, e2); nara(R(id)[0], x, id); nara(R(id)[1], y, id); };
  lika('1.1658', [2, 1, 130], [5, 1, 250]);             // pris per timme k, fast avgift m
  lika('1.1659', [1, 1, 31], [1, -1, 7]);
  lika('1.1660', [-10, 1, 200], [-15, 1, 100]);         // sträcka och kostnad
  lika('1.1661', [1, 1, 60], [-4, 1, 0]);
  lika('1.1663', [2, 1, 41], [1, 1, 29]);
  lika('1.1664', [1, 1, 8], [1, -1, 4]);
  lika('1.1665', [1, 1, 18], [2, 4, 50]);
  lika('1.1667', [2, 2, 42], [1, -1, 5]);
  lika('1.1668', [2, 1, 170], [3, 1, 235]);
  lika('1.1669', [1, 1, 30], [120, 180, 4560]);
  lika('1.1670', [1, 1, 6], [0.03, 0.15, 0.3]);
  lika('1.1671', [1, 1, 1800 / 2], [1, -1, 1800 / 2.5]);
  assert.equal(R('1.1672'), Math.floor(600 / (50 - 20)) + 1);
  const t = R('1.1673'), a = Math.floor(t / 10), b = t % 10; assert.equal(a + b, 11); assert.equal(10 * b + a - t, 27);
  lika('1.1674', [1, 1, 64], [35, 15, 1640]);
  lika('1.1676', [300, 1, 640], [450, 1, 880]);
  lika('1.1677', [1, 1, 15], [6, 12, 150]);
  lika('1.1678', [-4, 1, -15], [-2, 1, 7]);             // s − 5 = 4(n − 5) och s + 7 = 2(n + 7)
  lika('1.1679', [2, 1, 470], [1.6, 0.9, 387]);
  lika('1.1680', [1, 1, 540], [0.45, 0.3, 207]);
  const [ts, tg] = los([1, 1, 1.5], [10, 5, 12]); nara(R('1.1681')[0], ts * 60, '1.1681'); nara(R('1.1681')[1], tg * 60, '1.1681');
  const k = (212 - 32) / 100; nara(R('1.1682'), 32 / (1 - k), '1.1682');
  assert.equal(R('1.1683'), Math.floor(1200 / (79 - 31)) + 1);
  const [pm, ps] = los([120, 80, 196], [90, 150, 192]);
  nara(R('1.1684')[0], pm, '1.1684'); nara(R('1.1684')[1], ps, '1.1684'); nara(R('1.1684')[2], 60 * pm + 40 * ps, '1.1684');
  const x5 = (0.15 * 1.5 - 0.2 * 1.5) / (0.05 - 0.15); nara(R('1.1685'), x5 + 1.5, '1.1685');
  const [v, u] = los([1, 1, 24], [1, -1, 24 / 1.5]); nara(R('1.1686'), 24 / v * 60, '1.1686'); assert.equal(u, 4);
  const [kA, mA] = los([6, 1, 186], [15, 1, 375]);
  nara(R('1.1687')[0], 60 / 3, '1.1687'); nara(R('1.1687')[1], (mA + kA * 40) - (mA + 60 + (kA - 3) * 40), '1.1687');
  const Lt = 120, vL = Lt / 40, uT = Lt / 24 - vL; nara(R('1.1688')[0], Lt / uT, '1.1688'); nara(R('1.1688')[1], Lt / (vL - uT), '1.1688');
  const ratt = (id) => Q(id).alternativ.find((x) => x.ratt).txt;
  assert.match(ratt('1.1657'), /x\+y=12\\\\160x\+110y=1\\,620/);
  assert.equal(ratt('1.1662'), 'Laget fick 22 poäng på dessa korgar.');
  assert.equal(2 * 95 + 70, 260); assert.equal(95 + 2 * 70, 235); assert.match(ratt('1.1666'), /^Ja/);
  assert.equal(40 * 18.4 + 15 * 11.6, 910); assert.match(ratt('1.1675'), /heltal/);
  assert.deepEqual(Q('1.1660').svarEnhet, ['mil', 'kr']); assert.deepEqual(Q('1.1687').svarEnhet, ['km', 'kr']);
});

test('miniräknare där talen kräver det', () => {
  assert.deepEqual(nya.filter((q) => q.miniräknare).map((q) => q.id), ['1.1669', '1.1670', '1.1671', '1.1674', '1.1676',
    '1.1679', '1.1680', '1.1681', '1.1682', '1.1683', '1.1684', '1.1685', '1.1686', '1.1687', '1.1688']);
});
