'use strict';
/* Ma2 normalfördelning med digitala verktyg på nivå 2–3, påfyllnad 2026-12-10 (agent/MA2_NORMALFORDELNING_NIVA23_2026-12-10.md):
   32 kort 4.2294–4.2325 (omgång 43). Användaren ville ha fler kort på nivå 2–3. Kontrollerar metadata, nivåer, facit,
   GeoGebra-bilder och räknar om varje svar med normalfördelningen. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const ROT = path.join(__dirname, '..');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(ROT, 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'normalfordelning_digitala_verktyg';
const nya = B.filter((q) => q.tillagd === 'ma2 normalfördelning nivå 2-3 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };

/* Normalfördelningens fördelningsfunktion via erfc (Numerical Recipes, relativt fel < 1,2e-7). */
function Phi(z) {
  const x = Math.abs(z) / Math.SQRT2, t = 1 / (1 + 0.5 * x);
  const erfc = t * Math.exp(-x * x - 1.26551223 + t * (1.00002368 + t * (0.37409196 + t * (0.09678418 + t * (-0.18628806
    + t * (0.27886807 + t * (-1.13520398 + t * (1.48851587 + t * (-0.82215223 + t * 0.17087277)))))))));
  return z >= 0 ? 1 - erfc / 2 : erfc / 2;
}
const F = (mu, s, x) => Phi((x - mu) / s);
const inv = (mu, s, p) => { let lo = mu - 10 * s, hi = mu + 10 * s; for (let i = 0; i < 200; i++) { const m = (lo + hi) / 2; if (F(mu, s, m) < p) lo = m; else hi = m; } return (lo + hi) / 2; };
const nara = (a, b, e, id) => assert.ok(Math.abs(a - b) <= e, `${id}: ${a} ≠ ${b}`);

test('32 kort 4.2294–4.2325 på nivå 2 och 3', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '4.' + (2294 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 4, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    assert.equal(q.geogebra, true, q.id); assert.equal(q.miniräknare, true, q.id);
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    if (q.traningsniva === 3) assert.deepEqual([q.niva, q.poang], ['C', '0/1/0'], q.id);
  }
  assert.deepEqual(niv, { 2: 18, 3: 14 });
});

test('facit, ledtrådar och GeoGebra-bilder', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|[Uu]ngefär|vågrät|lodrät|[Aa]vrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|[Mm]arkera|Endast svar|abc-formeln/;
  for (const q of nya) {
    const synlig = q.t + q.s.replace(/<img[^>]*>/g, '') + q.ledtrad + (q.alternativ || []).map((a) => a.txt + ' ' + (a.kommentar || '')).join(' ');
    assert.doesNotMatch(synlig, FORBJUDET, q.id);
    assert.match(q.s, /facit-steglista/, q.id);
    assert.match(q.s, /facit-rubrik[^>]*>[^<]*\\\(/, q.id + ': minst en rubrik med formel');
    assert.equal((q.s.match(/<div/g) || []).length, (q.s.match(/<\/div>/g) || []).length, q.id);
    assert.match(q.s, /facit-svar/, q.id);
    assert.equal(q.kgInstruktion, undefined, q.id);
    assert.ok(q.ledtrad.replace(/<[^>]+>/g, '').length >= 20, q.id);
    const bilder = [...q.s.matchAll(/src="(bilder\/geogebra-ma2-nf2-[\w-]+\.png)"/g)].map((m) => m[1]);
    assert.ok(bilder.length >= 1, q.id + ': skärmbild');
    for (const b of bilder) assert.ok(fs.existsSync(path.join(ROT, b)), b);
    if (q.svarstyp === 'alternativ') {
      assert.ok(!q.alternativ[0].ratt, q.id);
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar && a.kommentar.length >= 20, q.id);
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

test('svaren räknas om med normalfördelningen', () => {
  const R = (id) => Q(id).rättSvar;
  const over = (mu, s, a) => 1 - F(mu, s, a), under = (mu, s, b) => F(mu, s, b), mellan = (mu, s, a, b) => F(mu, s, b) - F(mu, s, a);
  nara(R('4.2294'), 100 * mellan(150, 20, 130, 180), 0.02, '4.2294');
  nara(R('4.2295'), 100 * over(95, 12, 110), 0.02, '4.2295');
  nara(R('4.2296'), 1200 * under(28, 4, 22), 0.2, '4.2296');
  nara(R('4.2297'), inv(4.2, 0.4, 0.9), 0.01, '4.2297');
  nara(R('4.2298'), inv(38, 7, 0.9), 0.1, '4.2298');
  nara(R('4.2299'), 100 * under(250, 45, 200), 0.02, '4.2299');
  nara(R('4.2300'), 100 * over(3, 1.5, 6), 0.02, '4.2300');
  nara(R('4.2301'), 100 * over(1000, 80, 900), 0.02, '4.2301');
  nara(R('4.2302'), inv(180, 7, 0.95), 0.1, '4.2302');
  nara(R('4.2303'), 100 * under(205, 3, 200), 0.02, '4.2303');
  nara(R('4.2304'), 5000 * over(331, 2, 335), 1, '4.2304');
  nara(R('4.2305'), inv(4.5, 0.6, 0.25), 0.01, '4.2305');
  nara(R('4.2306'), inv(7.6, 0.8, 0.75), 0.01, '4.2306');
  nara(R('4.2307'), mellan(48, 3, 45, 50), 0.001, '4.2307');
  nara(R('4.2308'), inv(4.8, 0.7, 0.7), 0.01, '4.2308');
  nara(R('4.2309'), 300 * mellan(85, 9, 80, 100), 0.2, '4.2309');
  nara(R('4.2310'), 100 * over(4, 0.7, 5.5), 0.02, '4.2310');
  nara(R('4.2311'), 100 * mellan(140, 25, 100, 150), 0.02, '4.2311');
  nara(R('4.2312')[0], 100 * under(250, 3, 245), 0.02, '4.2312'); nara(R('4.2312')[1], 100 * under(252, 5, 245), 0.02, '4.2312');
  nara(R('4.2313')[0], inv(58, 14, 0.85), 0.02, '4.2313'); nara(R('4.2313')[1], inv(58, 14, 0.25), 0.02, '4.2313');
  const l = 2000 * under(60, 4, 54); nara(R('4.2314'), 5 * l + 10 * (2000 - l), 5, '4.2314');
  nara(R('4.2315'), Math.round(10000 * under(3.2, 0.6, 2)) * 800, 800, '4.2315');
  nara(R('4.2316'), over(62, 4, 65) ** 2, 0.0002, '4.2316');
  nara(R('4.2317')[0], 100 * (1 - mellan(1002, 5, 990, 1010)), 0.02, '4.2317'); nara(R('4.2317')[1], 100 * (1 - mellan(1000, 5, 990, 1010)), 0.02, '4.2317');
  nara(R('4.2318'), inv(70, 10, 0.75) - inv(70, 10, 0.25), 0.02, '4.2318');
  nara(R('4.2319'), 100 * (over(56, 9, 40) - over(52, 10, 40)), 0.02, '4.2319');
  nara(R('4.2320'), inv(210, 30, 1 - 500 / 4000), 0.1, '4.2320');
  nara(R('4.2321'), 100 * (1 - mellan(0, 1, -1.5, 1.5)), 0.02, '4.2321');
  nara(R('4.2322')[0], 100 * mellan(45, 8, 40, 50), 0.02, '4.2322'); nara(R('4.2322')[1], 100 * mellan(45, 8, 50, 60), 0.02, '4.2322');
  nara(R('4.2323'), 300 * over(165, 6, 180) + 280 * over(178, 7, 180), 1, '4.2323');
  assert.ok(under(14, 0.8, 12.8) < under(15.2, 1, 13.9)); assert.match(R('4.2324'), /^Ali/);
  const T = Math.ceil(inv(32, 6, 0.98)); assert.equal(R('4.2325')[0], T); nara(R('4.2325')[1], 3000 * over(32, 6, T), 0.2, '4.2325');
  for (const id of ['4.2312', '4.2313', '4.2317', '4.2322', '4.2325']) assert.equal(Q(id).svarsstruktur, 'ordnad', id);
});
