'use strict';
// Påfyllnad 2026-12-07 (agent/PAFYLLNAD_EXP_SINUS_2026-12-07.md): 31 kort i Ma2 exponentialekvationer och Ma3
// sinussatsen_tva_fall och exp_tillampningar. Svaren räknas om här oberoende av byggskriptet.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const vm = require('vm');
const path = require('path');

const ladda = (fil) => { const c = { window: {} }; vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'), c); return Object.values(c.window)[0]; };
const MA2 = ladda('uppgifterma2.js'), MA3 = ladda('uppgiftermato1.js');
const nya = [...MA2, ...MA3].filter((q) => q.tillagd === 'påfyllnad 2026-12-07');
const E = (id) => MA2.find((q) => q.id === id && q.omr === 'exponentialekvationer');
const S = (id) => MA3.find((q) => q.id === id && q.omr === 'sinussatsen_tva_fall');
const X = (id) => MA3.find((q) => q.id === id && q.omr === 'exp_tillampningar');
const nara = (a, b, tol = 0.05) => assert.ok(Math.abs(a - b) <= tol, `${a} ≠ ${b}`);
const synlig = (h) => String(h || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ');
const rad = Math.PI / 180;
const lika = (a, b) => assert.equal(JSON.stringify(a), JSON.stringify(b));

test('31 kort med nivåfördelning 11/12/8 och unika ID:n', () => {
  assert.equal(nya.length, 31);
  const n = [1, 2, 3].map((k) => nya.filter((q) => q.traningsniva === k).length);
  lika(n, [11, 12, 8]);
  for (const bank of [MA2, MA3]) {
    const nyc = bank.map((q) => q.id + '|' + q.omr);
    assert.equal(new Set(bank.map((q) => q.id)).size, bank.length);
    assert.equal(new Set(nyc).size, nyc.length);
  }
  for (const q of nya) {
    assert.ok(MA2.concat(MA3).some((u) => u !== q && u.omr === q.omr && u.familj === q.familj), `${q.id}: delmomentet finns`);
    assert.equal(q.niva, q.traningsniva <= 2 ? 'E' : 'C', q.id);
  }
});

test('stil, facitmall och flerval', () => {
  for (const q of nya) {
    for (const t of [q.t, ...(q.alternativ || []).map((a) => a.txt)].map(synlig)) {
      assert.doesNotMatch(t, /Använd GeoGebra|\(Svara|[Ss]vara exakt|Avrunda|\bungefär\b|\balltså\b|[Vv]ågrät|[Ll]odrät|Markera/, q.id);
    }
    assert.equal((q.s.match(/<li>/g) || []).length, (q.s.match(/class="facit-rubrik"/g) || []).length, q.id);
    assert.match(q.s, /<p class="facit-rubrik">[^<]*\\\(/, `${q.id}: formel i rubrik`);
    assert.match(q.s, /<p class="facit-svar"><strong>Svar:<\/strong>/, q.id);
    assert.ok(synlig(q.ledtrad).length >= 25, q.id);
    assert.doesNotMatch(JSON.stringify(q), /#d7e0e7|abc-formeln|\bNaN\b|\bundefined\b/, q.id);
    if (q.alternativ) {
      assert.equal(q.alternativ.filter((a) => a.ratt).length, 1, q.id);
      assert.equal(q.alternativ.find((a) => a.ratt).txt, q.rättSvar, q.id);
      for (const a of q.alternativ) if (!a.ratt) assert.ok(a.kommentar.length >= 20, q.id);
    }
    // olikheter i formler skrivs med \lt och \gt (annars läses de som HTML)
    for (const m of (q.t + q.s).matchAll(/\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]/g)) assert.doesNotMatch(m[0], /[<>]/, q.id);
  }
});

test('Ma2 exponentialekvationer: svaren räknas om', () => {
  assert.equal(10 ** E('2.1237').rättSvar, 0.01);
  assert.equal(5 ** (E('2.1238').rättSvar - 1), 125);
  assert.equal(40 * 0.5 ** E('2.1239').rättSvar, 10);
  assert.equal(7 ** E('2.1240').rättSvar, 1);
  assert.match(E('2.1241').rättSvar, /2000\\cdot1\{,\}03\^x=3000/);
  assert.equal(4 ** E('2.1242').rättSvar, 2 ** (E('2.1242').rättSvar + 3));
  assert.equal(9 ** E('2.1243').rättSvar, 3);
  const hel = (f) => { let n = 0; while (!f(n)) n++; return n; };
  assert.equal(hel((n) => 5000 * 1.05 ** n > 8000), E('2.1244').rättSvar);
  assert.equal(hel((n) => 0.7 ** n <= 0.2), E('2.1245').rättSvar);
  assert.equal(hel((n) => 0.1 * 2 ** n > 1000), E('2.1246').rättSvar);
  nara(6 * Math.log2(400 / 30), E('2.1247').rättSvar);
  const x = E('2.1248').rättSvar; assert.equal(2 * 3 ** x, 3 * 2 ** x);
  assert.equal(3 * 2 ** E('2.1249').rättSvar, 96);
});

test('Ma3 sinussatsen med två fall: svaren räknas om', () => {
  lika(S('4.628').rättSvar.map((v) => Math.round(2 * Math.sin(v * rad) ** 2 * 1e9) / 1e9), [1.5, 1.5]);
  nara(10 * Math.sin(30 * rad), 5, 1e-12); assert.equal(S('4.629').rättSvar, 1);
  nara(180 - Math.asin(12 * Math.sin(38 * rad) / 9) / rad, S('4.631').rättSvar);
  assert.ok(10 * Math.sin(62 * rad) < 9 && 9 < 10); assert.equal(S('4.632').rättSvar, 2);
  // radarn: punkterna på kursen med avståndet 12,5 km till C
  const Cx = 15 * Math.cos(30 * rad), Cy = 15 * Math.sin(30 * rad), d = Math.sqrt(12.5 ** 2 - Cy ** 2);
  assert.ok(Cx - d > 0); nara(2 * d, S('4.633').rättSvar);
  // trubbig B: AB = c ur cosinussatsen 7² = 12² + c² − 2·12·c·cos30°, minsta roten
  const p = -24 * Math.cos(30 * rad), qq = 144 - 49;
  nara(-p / 2 - Math.sqrt((p / 2) ** 2 - qq), S('4.634').rättSvar);
  for (const id of ['4.627', '4.630']) assert.equal(S(id).svarstyp, 'alternativ');
});

test('Ma3 exp-tillämpningar: svaren räknas om', () => {
  nara(12000 * Math.exp(-0.75), X('2.1309').rättSvar, 1);
  nara(Math.log(2) / 4 * 2, X('2.1311').rättSvar * Math.log(2), 1e-12);
  nara(Math.log(90 / 40) / 0.04, X('2.1312').rättSvar);
  nara(Math.log(1.1), X('2.1313').rättSvar, 0.0005);
  nara(100 * (Math.exp(0.15) - 1), X('2.1314').rättSvar);
  nara(10 * Math.log(2.5), X('2.1315').rättSvar);
  nara(5 * Math.log(2) / Math.log(1.2), X('2.1316').rättSvar);
  const k = Math.log(0.25) / 5; nara(Math.log(4 / (-80 * k)) / k, X('2.1317').rättSvar);
  for (const id of ['2.1308', '2.1310']) assert.equal(X(id).svarstyp, 'alternativ');
});
