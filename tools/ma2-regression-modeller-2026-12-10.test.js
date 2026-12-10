'use strict';
/* Ma2 regressionsanalys med olika modeller, påfyllnad 2026-12-10 (agent/MA2_REGRESSION_MODELLER_2026-12-10.md):
   32 kort 2.1934–2.1965 (omgång 37). Kontrollerar metadata, nivåer, facit, flerval, figurer,
   GeoGebra-bilderna och varje svar. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const ROT = path.join(__dirname, '..');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(ROT, 'uppgifterma2.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMA2));
const OMR = 'regressionsanalys_olika_modeller';
const nya = B.filter((q) => q.tillagd === 'ma2 regression modeller 2026-12-10');
const Q = (id) => { const t = B.find((x) => x.id === id && x.omr === OMR); assert.ok(t, id); return t; };
const GG = ['2.1946', '2.1947', '2.1948', '2.1949', '2.1954', '2.1956', '2.1959', '2.1960', '2.1961', '2.1963', '2.1964'];

test('32 kort 2.1934–2.1965 med rätt metadata och nivåer', () => {
  assert.equal(nya.length, 32);
  assert.deepEqual(nya.map((q) => q.id), Array.from({ length: 32 }, (_, i) => '2.' + (1934 + i)));
  const niv = {};
  for (const q of nya) {
    assert.equal(q.omr, OMR, q.id); assert.equal(q.kap, 2, q.id); assert.deepEqual(q.kurs, ['2b', '2c'], q.id);
    assert.equal(typeof q.miniräknare, 'boolean', q.id);
    if (q.geogebra) assert.equal(q.miniräknare, true, q.id + ': GeoGebra innebär miniräknare');
    niv[q.traningsniva] = (niv[q.traningsniva] || 0) + 1;
    const np = { 3: ['C', '0/1/0'], 4: ['C', '0/2/0'], 5: ['A', '0/1/2'] }[q.traningsniva];
    if (np) assert.deepEqual([q.niva, q.poang], np, q.id);
  }
  assert.deepEqual(niv, { 1: 12, 2: 10, 3: 5, 4: 3, 5: 2 });
  assert.deepEqual(nya.filter((q) => q.geogebra).map((q) => q.id), GG);
});

test('facit, ledtrådar och flerval följer reglerna', () => {
  const FORBJUDET = /[Aa]lltså|ungefär|vågrät|lodrät|Avrunda|Svara exakt|Använd GeoGebra|[Dd]essutom|sammanlagd|mellanliggande|ges av|markera|Endast svar|abc-formeln|[Ii]nterpol|[Ee]xtrapol|[Rr]esidual/;
  for (const q of nya) {
    const synlig = q.t.replace(/<svg[\s\S]*?<\/svg>/g, '') + q.s.replace(/<img[^>]*>/g, '') + q.ledtrad + (q.alternativ || []).map((a) => a.txt + ' ' + (a.kommentar || '')).join(' ');
    assert.doesNotMatch(synlig, FORBJUDET, q.id);
    assert.doesNotMatch(q.t, /(Tabellen|Grafen|Punktdiagrammet|Diagrammet) visar/, q.id + ': stilguiden, ”I tabellen visas”');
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

test('GeoGebra-stegen: bilderna finns och ekvationerna stämmer med skärmbilderna', () => {
  const EKV = { '2.1946': 'y = 6.5429x + 18.2429', '2.1947': 'y = 120.2903 · 0.8079^x', '2.1948': 'y = 3.0923x^1.9876',
    '2.1949': 'y = 3.4476x − 9.2381', '2.1956': 'y = 2.0959 · 1.441^x', '2.1959': 'y = −1.9971x² + 93.82x − 437.7714',
    '2.1964': 'y = 1.0002x^1.4994' };
  for (const [id, ekv] of Object.entries(EKV)) {
    const s = Q(id).s;
    assert.ok(s.includes('visar ekvationen (2): ' + ekv), id);
    const bilder = [...s.matchAll(/<img[^>]*src="([^"]+)"/g)].map((m) => m[1]);
    assert.ok(bilder.length >= 5, id);
    for (const b of bilder) assert.ok(fs.existsSync(path.join(ROT, b)), `${id}: ${b} saknas`);
    if (/Potensfunktion/.test(s)) assert.match(s, /GeoGebras b är exponenten/, id + ': GeoGebras a•x^b förklaras');
  }
  assert.match(Q('2.1959').s, /Välj <strong>Polynom<\/strong> i listan Regressionsmodell \(1\) och grad 2 i listan bredvid\./);
  assert.match(Q('2.1964').s, /Kalkylbladet visar bara två decimaler/);
});

test('figurerna: texter inom bilden', () => {
  const medFigur = nya.filter((q) => /<svg/.test(q.t));
  assert.deepEqual(medFigur.map((q) => q.id), ['2.1940', '2.1941']);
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

/* Minsta kvadratmetoden: linjär, och exponentiell/potens via logaritmerade värden (som GeoGebra). */
const linreg = (x, y) => {
  const n = x.length, mx = x.reduce((a, b) => a + b) / n, my = y.reduce((a, b) => a + b) / n;
  const k = x.reduce((s, v, i) => s + (v - mx) * (y[i] - my), 0) / x.reduce((s, v) => s + (v - mx) ** 2, 0);
  return [k, my - k * mx];
};
const expreg = (x, y) => { const [k, m] = linreg(x, y.map(Math.log)); return [Math.exp(m), Math.exp(k)]; };
const potreg = (x, y) => { const [k, m] = linreg(x.map(Math.log), y.map(Math.log)); return [Math.exp(m), k]; };
const r2 = (y, f) => { const my = y.reduce((a, b) => a + b) / y.length; return 1 - y.reduce((s, v, i) => s + (v - f[i]) ** 2, 0) / y.reduce((s, v) => s + (v - my) ** 2, 0); };
const nara = (a, b, e, id) => assert.ok(Math.abs(a - b) <= e, `${id}: ${a} ≠ ${b}`);

test('svaren räknas om från uppgifternas data', () => {
  const R = (id) => Q(id).rättSvar, x6 = [0, 1, 2, 3, 4, 5];
  const ratt = (id) => Q(id).alternativ.find((v) => v.ratt).txt;
  assert.equal(ratt('2.1934'), 'Linjär modell'); assert.equal(ratt('2.1935'), 'Exponentialmodell');
  assert.equal(ratt('2.1940'), 'Exponentialmodell'); assert.equal(ratt('2.1941'), 'Andragradsmodell');
  assert.equal(ratt('2.1944'), 'Potensmodell'); assert.equal(ratt('2.1950'), 'Andragradsmodell');
  assert.equal(ratt('2.1954'), 'Exponentialmodellen'); assert.equal(ratt('2.1955'), '15 år');
  assert.equal(R('2.1936'), 2.8 * 10 + 15);
  assert.equal(R('2.1942'), Math.round(200 * 0.9 ** 2));
  assert.equal(R('2.1945'), 19 - (3 * 4 + 5));
  nara(R('2.1946'), linreg(x6, [18.2, 24.9, 31.1, 38, 44.6, 50.8])[0], 0.001, '2.1946');
  nara(R('2.1947'), (1 - expreg(x6, [120, 97, 79, 63, 52, 41])[1]) * 100, Q('2.1947').tolerans, '2.1947');
  nara(R('2.1948'), potreg([1, 2, 3, 4, 5], [3.1, 12.2, 27.5, 48.6, 75.9])[1], 0.005, '2.1948');
  const [kg, mg] = linreg([15, 18, 21, 24, 27, 30], [42, 55, 61, 74, 83, 95]); nara(R('2.1949'), kg * 33 + mg, 0.01, '2.1949');
  assert.equal(R('2.1951'), 10); nara(532.4 / 484, 1.1, 1e-12, '2.1951');
  nara(R('2.1952'), 171 / 4.5, 1e-9, '2.1952');
  nara(R('2.1953'), 280000 * 0.86 ** 3, 0.01, '2.1953');
  const yc = [15, 21, 30, 42, 61, 85], [kc, mc] = linreg(x6, yc), [cc, ac] = expreg(x6, yc);
  assert.ok(r2(yc, x6.map((v) => cc * ac ** v)) > r2(yc, x6.map((v) => kc * v + mc)) + 0.05);
  const [ca, aa] = expreg(x6, [2.1, 3, 4.4, 6.2, 9.1, 13]); nara(R('2.1956'), Math.log(50 / ca) / Math.log(aa), 0.01, '2.1956');
  nara(R('2.1957'), 11 * 1.2 ** 15 - (12 + 3 * 15), 0.01, '2.1957');
  assert.deepEqual(R('2.1958'), [5, 3]); assert.equal(5 * 2 ** 3, 40);
  /* 2.1959: andragradsregression via normalekvationerna (x centrerat kring 22,5). */
  const xk = [10, 15, 20, 25, 30, 35], yk = [302, 517, 643, 656, 583, 398];
  const u = xk.map((v) => v - 22.5), S = (f) => u.reduce((s, v, i) => s + f(v, yk[i]), 0);
  const [s2, s4, ty, t1, t2] = [S((v) => v * v), S((v) => v ** 4), S((v, y) => y), S((v, y) => v * y), S((v, y) => v * v * y)];
  const A = (6 * t2 - s2 * ty) / (6 * s4 - s2 * s2), Bk = t1 / s2;
  nara(R('2.1959'), 22.5 - Bk / (2 * A), 0.01, '2.1959');
  nara(R('2.1960'), Math.log(2) / Math.log(1.15), 0.01, '2.1960');
  const yb = [3.2, 4.4, 6.5, 9.4, 13.6, 19.5], [cb, ab] = expreg(x6, yb), [kb, mb] = linreg(x6, yb);
  assert.ok(r2(yb, x6.map((v) => cb * ab ** v)) > r2(yb, x6.map((v) => kb * v + mb)));
  nara(R('2.1961'), cb * ab ** 8, 0.05, '2.1961');
  assert.deepEqual(R('2.1962'), [32, 1.5]); nara(32 * 1.5 ** 2, 72, 1e-9, '2.1962'); nara(32 * 1.5 ** 5, 243, 1e-9, '2.1962');
  const f63 = (t) => 40 * 1.1 ** t - 40 - 6 * t; assert.ok(f63(R('2.1963') - 0.01) < 0 && f63(R('2.1963') + 0.01) > 0);
  const [cp, ep] = potreg([0.387, 0.723, 1, 1.524, 5.203], [0.241, 0.615, 1, 1.881, 11.86]);
  nara(R('2.1964')[0], ep, 0.01, '2.1964'); nara(R('2.1964')[1], cp * 9.537 ** ep, 0.05, '2.1964');
  const y65 = (v) => -0.25 * v * v + 1.1 * v + 1.8;
  assert.equal(y65(0), 1.8); nara(y65(2), 3, 1e-12, '2.1965'); nara(y65(4), 2.2, 1e-12, '2.1965');
  nara(R('2.1965')[0], y65(2.2), 0.005, '2.1965'); nara(R('2.1965')[1], 2.2 + Math.sqrt(2.2 ** 2 + 7.2), 0.005, '2.1965');
  for (const id of ['2.1962', '2.1964', '2.1965']) assert.equal(Q(id).svarsstruktur, 'ordnad', id);
});
