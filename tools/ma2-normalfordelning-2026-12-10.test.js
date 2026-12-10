'use strict';
/* Ma2 normalfördelning med digitala verktyg, påfyllnad 2026-12-10 (agent/MA2_NORMALFORDELNING_2026-12-10.md):
   32 kort 4.2198–4.2229 (omgång 39). Kontrollerar metadata, nivåer, facit, flerval, figurer, GeoGebra-bilder och
   räknar om varje svar med en egen normalfördelning. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const ROOT = path.join(__dirname, '..');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(ROOT, 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'normalfordelning_digitala_verktyg';
const nya = B.filter((q) => q.tillagd === 'ma2 normalfordelning 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };

/* Normalfördelningens fördelningsfunktion (Simpsons regel på täthetsfunktionen) och dess invers (bisektion). */
const Phi = (z) => {
  if (z < 0) return 1 - Phi(-z);
  const n = 2000, h = z / n, f = (x) => Math.exp(-x * x / 2) / Math.sqrt(2 * Math.PI);
  let s = f(0) + f(z);
  for (let i = 1; i < n; i++) s += (i % 2 ? 4 : 2) * f(i * h);
  return 0.5 + s * h / 3;
};
const P = (mu, s, a = -Infinity, b = Infinity) => (b === Infinity ? 1 : Phi((b - mu) / s)) - (a === -Infinity ? 0 : Phi((a - mu) / s));
const zinv = (p) => { let lo = -8, hi = 8; for (let i = 0; i < 80; i++) { const m = (lo + hi) / 2; if (Phi(m) < p) lo = m; else hi = m; } return lo; };

test('32 kort 4.2198–4.2229 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '4.' + (2198 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 4, q.id); assert.deepEqual(q.kurs, ['2a', '2b', '2c'], q.id);
    if (q.geogebra) assert.equal(q.miniräknare, true, q.id + ': GeoGebra innebär miniräknare');
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|Endast svar|abc-formeln|i stället|standardiserad/;
  for (const q of nya) {
    const synlig = q.t.replace(/<svg[\s\S]*?<\/svg>/g, '') + q.s.replace(/<img[^>]*>/g, '') + q.ledtrad
      + (q.alternativ || []).map((a) => a.txt + ' ' + (a.kommentar || '')).join(' ');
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

test('GeoGebra-stegen har skärmbilder som finns och visar rätt värde', () => {
  let antal = 0;
  for (const q of nya) {
    const bilder = [...q.s.matchAll(/<img src="([^"]+)" alt="([^"]+)"/g)];
    assert.equal(q.geogebra, bilder.length > 0, q.id);
    for (const [, src, alt] of bilder) {
      assert.ok(fs.existsSync(path.join(ROOT, src)), `${q.id}: ${src} saknas`);
      antal++;
      const m = alt.match(/μ = ([\d,−-]+) och σ = ([\d,]+) och knappen ([^.]+)\. Inringat: .* 5 svaret (-?[\d.]+)\.$/);
      if (!m) continue;
      const tal = (s) => Number(s.replace(',', '.').replace('−', '-'));
      const [mu, s, knapp, visat] = [tal(m[1]), tal(m[2]), m[3], Number(m[4])];
      const p = alt.match(/sannolikheten ([\d,]+)/), g = alt.match(/gräns(?:en|erna) ([\d,]+)(?: och ([\d,]+))?/);
      let v;
      if (p) v = mu + s * zinv(knapp === 'Öppet åt höger' ? 1 - tal(p[1]) : tal(p[1]));
      else if (knapp === 'Intervall') v = P(mu, s, tal(g[1]), tal(g[2]));
      else if (knapp === 'Öppet åt vänster') v = P(mu, s, -Infinity, tal(g[1]));
      else v = P(mu, s, tal(g[1]));
      assert.ok(Math.abs(v - visat) < 6e-5, `${q.id}: GeoGebra visar ${visat}, räknat ${v}`);
      assert.match(q.s, new RegExp(`står ${visat.toFixed(4).replace('.', '\\.')}`), q.id);
    }
  }
  assert.equal(antal, 30 + nya.filter((q) => q.geogebra).length, 'en bild per GeoGebra-körning och en menybild per kort');
});

test('figurerna: texter inom bilden', () => {
  const medFigur = nya.filter((q) => /<svg/.test(q.t));
  assert.deepEqual(medFigur.map((q) => q.id), ['4.2198', '4.2202', '4.2203', '4.2208']);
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
  const R = (id) => Q(id).rättSvar;
  const nara = (id, b) => { const tol = [].concat(Q(id).tolerans); const sv = [].concat(R(id));
    [].concat(b).forEach((x, i) => assert.ok(Math.abs(sv[i] - x) <= (tol[i] ?? tol[0]) + 1e-9, `${id}[${i}]: ${sv[i]} ≠ ${x}`)); };
  const ratt = (id) => Q(id).alternativ.find((x) => x.ratt).txt;
  assert.equal(ratt('4.2198'), 'Kurva C');
  assert.equal(ratt('4.2199'), 'Mellan 32 kg och 48 kg');
  assert.equal(R('4.2200'), 50); assert.equal(R('4.2201'), 12);
  assert.equal(R('4.2202'), 34 + 34 + 13.5);
  nara('4.2203', 100 * P(180, 20, 210));
  nara('4.2204', 100 * P(1010, 6, 1000, 1020));
  nara('4.2205', 100 * P(4, 1.2, -Infinity, 5));
  nara('4.2206', 40 + 5 * zinv(0.2));
  assert.equal(R('4.2207'), 320); assert.equal(R('4.2208'), 84);
  assert.equal(ratt('4.2209'), 'Öppet åt höger');
  nara('4.2210', 800 * P(12.5, 1.5, -Infinity, 10)); assert.equal(Math.round(800 * P(12.5, 1.5, -Infinity, 10)), 38);
  nara('4.2211', 100 * (1 - P(12, 0.15, 11.7, 12.3)));
  nara('4.2212', 52 + 4 * zinv(0.05));
  nara('4.2213', [170 + 8 * zinv(0.05), 170 + 8 * zinv(0.95)]);
  assert.ok(P(50, 8, 60) > P(54, 4, 60)); assert.equal(ratt('4.2214'), 'Klass A');
  nara('4.2215', 2000 * P(180, 25, 150, 210));
  nara('4.2216', 100 * P(9.5, 0.8, 10.8));
  nara('4.2217', 100 * P(62, 9, -Infinity, 74));
  nara('4.2218', 6 + 1.2 * zinv(0.02));
  assert.equal(R('4.2219'), 90 - 50);
  nara('4.2220', 180 - 5 * zinv(0.03));
  nara('4.2221', 5 / zinv(0.95));
  assert.ok(Math.abs(P(3, 4, -Infinity, 0) - 0.2266) < 1e-4); assert.match(ratt('4.2222'), /^Nej.*22,7 %/);
  nara('4.2223', 1000 * (P(500, 4, -Infinity, 495) - P(503, 3, -Infinity, 495)));
  nara('4.2224', [48 + 12 * zinv(0.4), 48 + 12 * zinv(0.7)]);
  const z10 = zinv(0.1), z75 = zinv(0.75), s4 = 15 / (z75 - z10);
  nara('4.2225', [100 - z10 * s4, s4]);
  nara('4.2226', [250 - 2 * zinv(0.01), 262 - 2 * zinv(0.99)]);
  nara('4.2227', 10000 * (P(500, 4, -Infinity, 492) - P(500, 3, -Infinity, 492)));
  const z15 = zinv(0.15), z90 = zinv(0.9), s5 = 50 / (z90 - z15), m5 = 30 - z15 * s5;
  nara('4.2228', [m5, s5, 100 * P(m5, s5, 50, 60)]);
  assert.deepEqual(Q('4.2228').svarEnhet, [null, null, '%']);
  nara('4.2229', [1000 + 3 * zinv(0.98), 1000 + 6 * zinv(0.98)]);
});
