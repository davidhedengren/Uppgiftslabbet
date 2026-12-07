'use strict';
// Teckentabellskort 2026-12-07 (agent/TECKENTABELL_2026-12-07.md): 24 kort i Ma3 extrempunkter (3.1300–3.1323) med
// svarstypen teckentabell. Tecknen räknas om här numeriskt ur derivatan, oberoende av byggskriptet.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const vm = require('vm');
const path = require('path');

const ladda = (fil) => { const c = { window: {} }; vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'), c); return Object.values(c.window)[0]; };
const MA3 = ladda('uppgiftermato1.js');
const nya = MA3.filter((q) => q.tillagd === 'teckentabell 2026-12-07');
const synlig = (h) => String(h || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ');

// derivatan till varje kort (för de kort där funktionen är given: derivatan räknad för hand)
const D = {
  '3.1300': (x) => (x + 1) * (x - 2), '3.1301': (x) => 6 - 2 * x, '3.1302': (x) => -x * (x - 4),
  '3.1303': (x) => -(x + 3) * (x - 1) / 2, '3.1304': (x) => x - 1, '3.1305': (x) => (x + 2) * (x - 4),
  '3.1306': (x) => 2 * x - 8, '3.1307': (x) => 3 - x,
  '3.1308': (x) => 3 * x ** 2 - 3, '3.1309': (x) => -3 * x ** 2 + 12, '3.1310': (x) => 4 * x ** 3 - 16 * x,
  '3.1311': (x) => 6 * x ** 2 - 18 * x + 12, '3.1312': (x) => 3 * x ** 2 - 6 * x + 3, '3.1313': (x) => 4 * x ** 3 - 12 * x ** 2,
  '3.1314': (x) => -x * (x - 2) * (x + 4), '3.1315': (x) => 3 * x ** 2 + 6 * x - 9, '3.1316': (x) => -4 * x ** 3 + 12 * x ** 2,
  '3.1317': (x) => 3 * x ** 2 - 12 * x + 9, '3.1318': (x) => 4 * x ** 3 - 4 * x, '3.1319': (x) => 5 * x ** 4 - 20 * x ** 3,
  '3.1320': (x) => 12 * x ** 3 - 24 * x ** 2 + 12 * x, '3.1321': (x) => 6 * x ** 2 - 6 * x - 36,
  '3.1322': (x) => -4 * x ** 3 + 4 * x, '3.1323': (x) => 3 * x ** 2 - 27,
};
// funktionen för korten där den står i frågan: derivatan kontrolleras numeriskt mot den
const F = {
  '3.1306': (x) => x * x - 8 * x + 3, '3.1308': (x) => x ** 3 - 3 * x, '3.1309': (x) => -(x ** 3) + 12 * x + 5,
  '3.1310': (x) => x ** 4 - 8 * x * x, '3.1311': (x) => 2 * x ** 3 - 9 * x * x + 12 * x, '3.1312': (x) => x ** 3 - 3 * x * x + 3 * x,
  '3.1313': (x) => x ** 4 - 4 * x ** 3, '3.1315': (x) => x ** 3 + 3 * x * x - 9 * x, '3.1316': (x) => -(x ** 4) + 4 * x ** 3,
  '3.1317': (x) => x ** 3 - 6 * x * x + 9 * x + 1, '3.1318': (x) => x ** 4 - 2 * x * x + 3, '3.1319': (x) => x ** 5 - 5 * x ** 4,
  '3.1320': (x) => 3 * x ** 4 - 8 * x ** 3 + 6 * x * x, '3.1321': (x) => 2 * x ** 3 - 3 * x * x - 36 * x,
  '3.1322': (x) => -(x ** 4) + 2 * x * x, '3.1323': (x) => x ** 3 - 27 * x,
};

test('24 kort, nivå 1/2/3 = 8/9/7, unika ID:n och kända delmoment', () => {
  assert.equal(nya.length, 24);
  assert.deepEqual([1, 2, 3].map((k) => nya.filter((q) => q.traningsniva === k).length), [8, 9, 7]);
  assert.equal(new Set(MA3.map((q) => q.id)).size, MA3.length);
  for (const q of nya) {
    assert.equal(q.omr, 'extrempunkter');
    assert.ok(MA3.some((u) => u !== q && u.omr === q.omr && u.familj === q.familj), q.id);
    assert.equal(q.svarstyp, 'teckentabell');
    assert.equal(q.teckentabell.xFyll, q.traningsniva === 3, q.id);
  }
});

test('tecknen och förloppet stämmer med derivatan', () => {
  for (const q of nya) {
    const T = q.teckentabell, xs = T.xVarde, fp = D[q.id];
    assert.ok(fp, q.id);
    for (const x of xs) assert.ok(Math.abs(fp(x)) < 1e-12, `${q.id} f'(${x})`);
    for (let k = 1; k < xs.length; k++) assert.ok(xs[k] > xs[k - 1]);
    // derivatans nollställen: inga fler än tabellens (sök teckenbyten och nollor på ett fint rutnät)
    for (let x = -10; x <= 10; x += 0.001) {
      if (fp(x) * fp(x + 0.001) < 0) assert.ok(xs.some((z) => Math.abs(z - x) < 0.01), `${q.id} nollställe nära ${x}`);
    }
    const gr = [xs[0] - 5, ...xs, xs[xs.length - 1] + 5];
    const tk = [];
    for (let i = 0; i <= xs.length; i++) {
      const mitt = (gr[i] + gr[i + 1]) / 2;
      tk.push(fp(mitt) > 0 ? '+' : '−');
      if (i < xs.length) tk.push('0');
    }
    const fl = tk.map((s, k) => (k % 2 === 0 ? (s === '+' ? '↗' : '↘')
      : tk[k - 1] === tk[k + 1] ? 'terrass' : tk[k - 1] === '+' ? 'max' : 'min'));
    const rad = (typ) => T.rader.find((r) => r.typ === typ);
    if (rad('tecken')) assert.equal(JSON.stringify(rad('tecken').ratt), JSON.stringify(tk), q.id);
    if (rad('forlopp')) assert.equal(JSON.stringify(rad('forlopp').ratt), JSON.stringify(fl), q.id);
    if (F[q.id]) for (const x of [-2.3, 0.7, 3.1]) assert.ok(Math.abs((F[q.id](x + 1e-6) - F[q.id](x - 1e-6)) / 2e-6 - fp(x)) < 1e-3, q.id);
    // facit visar samma tabell och svarsraden nämner varje extrempunkt
    for (const v of fl.filter((_, k) => k % 2)) if (rad('forlopp')) assert.match(q.s, new RegExp(`${v === 'max' ? 'maximipunkt' : v === 'min' ? 'minimipunkt' : 'terrasspunkt'}`), q.id);
  }
});

test('rader: given rad bara på nivå 1, minst en rad att fylla i, rättSvar sammanfattar', () => {
  for (const q of nya) {
    const T = q.teckentabell;
    assert.ok(T.rader.some((r) => !r.given), q.id);
    if (T.rader.some((r) => r.given)) assert.equal(q.traningsniva, 1, q.id);
    for (const r of T.rader) assert.equal(r.ratt.length, 2 * T.x.length + 1, q.id);
    assert.ok(q.rättSvar.startsWith('x = '), q.id);
    assert.equal(q.tolerans, null);
  }
});

test('stil och facitmall', () => {
  for (const q of nya) {
    assert.doesNotMatch(synlig(q.t), /Använd GeoGebra|\(Svara|[Ss]vara exakt|Avrunda|\bungefär\b|\balltså\b|[Vv]ågrät|[Ll]odrät|Markera|Bestäm/, q.id);
    assert.equal((q.s.match(/<li>/g) || []).length, (q.s.match(/class="facit-rubrik"/g) || []).length, q.id);
    assert.match(q.s, /<p class="facit-rubrik">[^<]*\\\(/, q.id);
    assert.match(q.s, /<p class="facit-svar"><strong>Svar:<\/strong>/, q.id);
    assert.ok(synlig(q.ledtrad).length >= 25, q.id);
    assert.doesNotMatch(JSON.stringify(q), /#d7e0e7|abc-formeln|\bNaN\b|\bundefined\b/, q.id);
    for (const m of (q.t + q.s).matchAll(/\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]/g)) assert.doesNotMatch(m[0], /[<>]/, q.id);
  }
});
