'use strict';
// Påfyllnad 2026-12-07 omgång 2 (agent/PAFYLLNAD_EXP_SINUS_2026-12-07.md): 24 kort i Ma3 derivatan_och_grafen
// (3.1288–3.1299) och Ma2 potensekvationer (2.1250–2.1261). Svaren räknas om här oberoende av byggskriptet.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const vm = require('vm');
const path = require('path');

const ladda = (fil) => { const c = { window: {} }; vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'), c); return Object.values(c.window)[0]; };
const MA2 = ladda('uppgifterma2.js'), MA3 = ladda('uppgiftermato1.js');
const nya = [...MA2, ...MA3].filter((q) => q.tillagd === 'påfyllnad 2026-12-07 omgång 2');
const P = (id) => MA2.find((q) => q.id === id && q.omr === 'potensekvationer');
const D = (id) => MA3.find((q) => q.id === id && q.omr === 'derivatan_och_grafen');
const synlig = (h) => String(h || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ');
const nara = (a, b, tol = 0.05) => assert.ok(Math.abs(a - b) <= tol, `${a} ≠ ${b}`);
const lika = (a, b) => assert.equal(JSON.stringify(a), JSON.stringify(b));

test('24 kort, nivå 1/2/3 = 10/9/5, rätt område och delmoment', () => {
  assert.equal(nya.length, 24);
  lika([1, 2, 3].map((k) => nya.filter((q) => q.traningsniva === k).length), [10, 9, 5]);
  assert.equal(nya.filter((q) => q.omr === 'potensekvationer').length, 12);
  assert.equal(nya.filter((q) => q.omr === 'derivatan_och_grafen').length, 12);
  for (const q of nya) assert.ok([...MA2, ...MA3].some((u) => u !== q && u.omr === q.omr && u.familj === q.familj), q.id);
  for (const bank of [MA2, MA3]) assert.equal(new Set(bank.map((q) => q.id)).size, bank.length);
});

test('stil, facitmall, flerval och olikheter i formler', () => {
  for (const q of nya) {
    for (const t of [q.t, ...(q.alternativ || []).map((a) => a.txt)].map(synlig)) {
      assert.doesNotMatch(t, /Använd GeoGebra|\(Svara|[Ss]vara exakt|Avrunda|\bungefär\b|\balltså\b|[Vv]ågrät|[Ll]odrät|Markera/, q.id);
    }
    assert.equal((q.s.match(/<li>/g) || []).length, (q.s.match(/class="facit-rubrik"/g) || []).length, q.id);
    assert.match(q.s, /<p class="facit-rubrik">[^<]*\\\(/, q.id);
    assert.match(q.s, /<p class="facit-svar"><strong>Svar:<\/strong>/, q.id);
    assert.doesNotMatch(JSON.stringify(q), /#d7e0e7|abc-formeln|\bNaN\b|\bundefined\b/, q.id);
    if (q.alternativ) {
      assert.equal(q.alternativ.find((a) => a.ratt).txt, q.rättSvar, q.id);
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar.length >= 20, q.id);
    }
    for (const m of (q.t + q.s).matchAll(/\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]/g)) assert.doesNotMatch(m[0], /[<>]/, q.id);
  }
  assert.match(D('3.1295').s, /pq-formeln/);
});

test('Ma3 derivatan och grafen: svaren räknas om', () => {
  const d = (f, x, h = 1e-6) => (f(x + h) - f(x - h)) / (2 * h);
  const f1 = (x) => -((x - 2) ** 2) + 4;
  assert.ok(d(f1, 1.9) > 0 && d(f1, 2.1) < 0); assert.match(D('3.1288').rättSvar, /x\\lt 2/);
  assert.equal(D('3.1290').rättSvar, -1);
  nara(d((x) => x * x - 6 * x, D('3.1291').rättSvar), 0, 1e-6);
  assert.equal(D('3.1292').rättSvar, 3 - 1);
  const f6 = (x) => x ** 3 - 3 * x; assert.ok(d(f6, 0) < 0 && d(f6, -1.1) > 0 && d(f6, 1.1) > 0);
  lika(D('3.1295').rättSvar, [1, 2]);
  for (const x of [1, 2]) nara(d((t) => 2 * t ** 3 - 9 * t ** 2 + 12 * t, x), 0, 1e-5);
  const hp = (t) => 0.2 * (5 - t) * (t + 1); assert.ok(hp(4.9) > 0 && hp(5.1) < 0); assert.equal(D('3.1297').rättSvar, 5);
  // (x − 1)²(x + 2): teckenbyte bara vid −2
  const fp = (x) => (x - 1) ** 2 * (x + 2);
  const byten = [-2, 1].filter((x) => Math.sign(fp(x - 0.01)) !== Math.sign(fp(x + 0.01)));
  assert.equal(byten.length, D('3.1298').rättSvar);
  const a = D('3.1299').rättSvar; nara(3 * 16 + 2 * a * 4, 0, 1e-12);
});

test('Ma2 potensekvationer: svaren räknas om', () => {
  assert.equal(P('2.1250').rättSvar ** 2, 49);
  assert.equal(P('2.1251').rättSvar ** 3, -27);
  assert.equal(P('2.1252').rättSvar ** 3, 8);
  assert.equal(P('2.1253').rättSvar, '2');
  assert.equal(P('2.1254').rättSvar ** 3, 125);
  nara(Math.cbrt(P('2.1255').rättSvar), 4, 1e-12);
  nara(Math.cbrt(2000) / 10, P('2.1256').rättSvar, 0.005);
  for (const x of P('2.1257').rättSvar) assert.equal(5 * x ** 4 - 80, 0);
  nara(100 * (1.3 ** (1 / 6) - 1), P('2.1258').rättSvar);
  for (const x of P('2.1259').rättSvar) nara((3 * x + 1) ** 4, 16, 1e-9);
  nara(2 * Math.cbrt(1000 / (2 * Math.PI)), P('2.1260').rättSvar);
  assert.equal(P('2.1261').rättSvar, 0);
});
