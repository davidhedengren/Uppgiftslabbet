'use strict';
// Max och min 2026-12-07 (agent/MAXMIN_2026-12-07.md): 24 kort i Ma3 (3.1324–3.1347) i extrempunkter, storsta_minsta,
// fler_extremvarde och extremvarde_modellering. Svaren räknas om här numeriskt, oberoende av byggskriptet.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const vm = require('vm');
const path = require('path');

const ladda = (fil) => { const c = { window: {} }; vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'), c); return Object.values(c.window)[0]; };
const MA3 = ladda('uppgiftermato1.js');
const nya = MA3.filter((q) => q.tillagd === 'max och min 2026-12-07');
const Q = (id) => MA3.find((q) => q.id === id && q.tillagd === 'max och min 2026-12-07');
const R = (id) => JSON.parse(JSON.stringify(Q(id).rättSvar));
const synlig = (h) => String(h || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ');
const nara = (a, b, tol = 1e-6) => assert.ok(Math.abs(a - b) <= tol, `${a} ≠ ${b}`);

// största och minsta värde på [a, b] genom tät sampling, och läget för det största/minsta värdet
function extrem(f, a, b) {
  let max = -Infinity, min = Infinity, xmax = a, xmin = a;
  for (let i = 0; i <= 200000; i++) {
    const x = a + (b - a) * i / 200000, y = f(x);
    if (y > max) { max = y; xmax = x; }
    if (y < min) { min = y; xmin = x; }
  }
  return { max, min, xmax, xmin };
}
// lokal extrempunkt nära x0
const lokal = (f, x0, typ) => { const e = extrem(f, x0 - 0.5, x0 + 0.5); return typ === 'max' ? [e.xmax, e.max] : [e.xmin, e.min]; };

test('24 kort, nivå 1/2/3 = 10/10/4, fyra områden, kända delmoment', () => {
  assert.equal(nya.length, 24);
  assert.deepEqual([1, 2, 3].map((k) => nya.filter((q) => q.traningsniva === k).length), [10, 10, 4]);
  const per = {}; for (const q of nya) per[q.omr] = (per[q.omr] || 0) + 1;
  assert.deepEqual(JSON.parse(JSON.stringify(per)), { extrempunkter: 6, storsta_minsta: 7, fler_extremvarde: 5, extremvarde_modellering: 6 });
  assert.equal(new Set(MA3.map((q) => q.id)).size, MA3.length);
  for (const q of nya) assert.ok(MA3.some((u) => u !== q && u.omr === q.omr && u.familj === q.familj), q.id);
});

test('extrempunkter: koordinaterna räknas om', () => {
  const chk = (id, f, x0, typ) => { const [x, y] = lokal(f, x0, typ); const [rx, ry] = R(id); nara(x, rx, 1e-4); nara(y, ry, 1e-6); };
  chk('3.1324', (x) => x ** 3 - 3 * x + 1, -1, 'max');
  chk('3.1326', (x) => x * x - 4 * x + 7, 2, 'min');
  chk('3.1327', (x) => x ** 3 - 12 * x, -2, 'max');
  chk('3.1328', (x) => -(x ** 3) + 3 * x * x + 2, 0, 'min');
  chk('3.1329', (x) => x ** 4 - 2 * x ** 3, 1.5, 'min');
  assert.deepEqual(R('3.1325'), [3, -4]);
  for (const id of ['3.1324', '3.1325', '3.1326', '3.1327', '3.1328', '3.1329']) {
    assert.equal(Q(id).svarsstruktur, 'ordnad'); assert.deepEqual(JSON.parse(JSON.stringify(Q(id).svarEtiketter)), ['x', 'y']);
  }
});

test('största och minsta värde räknas om', () => {
  let e = extrem((x) => x * x - 4 * x + 3, 0, 5); assert.deepEqual(R('3.1330'), [e.max, e.min]);
  assert.equal(R('3.1331'), 4 ** 3 + 4);
  e = extrem((x) => x ** 3 - 3 * x * x, -1, 4); nara(R('3.1333')[0], e.max); nara(R('3.1333')[1], e.min);
  e = extrem((x) => 12 * x - x ** 3, 0, 3); nara(R('3.1334')[0], e.max); nara(R('3.1334')[1], e.min);
  e = extrem((x) => x * x + 2 * x - 3, -3, 2); nara(R('3.1335')[0], e.min); nara(R('3.1335')[1], e.max);
  e = extrem((x) => x ** 4 - 8 * x * x + 3, -1, 3); nara(R('3.1336')[0], e.max); nara(R('3.1336')[1], e.min);
  assert.equal(R('3.1332'), -5);
});

test('tillämpningar räknas om', () => {
  nara(extrem((x) => -2 * x * x + 100 * x - 400, 0, 40).xmax, R('3.1337'), 1e-3);
  nara(extrem((t) => 15 * t - 5 * t * t, 0, 4).xmax, R('3.1338'), 1e-3);
  nara(extrem((t) => -0.5 * t * t + 6 * t + 4, 0, 12).max, R('3.1339'));
  nara(extrem((x) => 200 * x - 0.5 * x * x - (40 * x + 3000), 0, 400).max, R('3.1340'));
  nara(extrem((t) => t ** 3 - 12 * t * t + 36 * t, 0, 7).max, R('3.1341'));
  nara(extrem((x) => x * (10 - x), 0, 10).xmax, R('3.1342'), 1e-3);
  nara(extrem((x) => x * (60 - 2 * x), 0, 30).xmax, R('3.1343'), 1e-3);
  nara(extrem((x) => x * (12 - 2 * x) ** 2, 0, 6).xmax, R('3.1344'), 1e-3);
  nara(extrem((I) => 12 * I - 2 * I * I, 0, 6).max, R('3.1345'));
  nara(extrem((p) => p * (600 - 4 * p), 0, 150).xmax, R('3.1346'), 1e-3);
  nara(extrem((x) => x * (12 - 4 * x), 0, 3).max, R('3.1347'));
});

test('stil och facitmall', () => {
  for (const q of nya) {
    assert.doesNotMatch(synlig(q.t), /Använd GeoGebra|\(Svara|[Ss]vara exakt|Avrunda|\bungefär\b|\balltså\b|[Vv]ågrät|[Ll]odrät|Markera|Bestäm/, q.id);
    assert.equal((q.s.match(/<li>/g) || []).length, (q.s.match(/class="facit-rubrik"/g) || []).length, q.id);
    assert.match(q.s, /<p class="facit-rubrik">[^<]*\\\(/, q.id);
    assert.match(q.s, /<p class="facit-svar"><strong>Svar:<\/strong>/, q.id);
    assert.ok(synlig(q.ledtrad).length >= 25, q.id);
    assert.doesNotMatch(JSON.stringify(q), /#d7e0e7|abc-formeln|\bNaN\b|\bundefined\b|\balltså\b/, q.id);
    for (const m of (q.t + q.s).matchAll(/\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]/g)) assert.doesNotMatch(m[0], /[<>]/, q.id);
  }
});
