'use strict';
// Ma2c: tolv nya A-uppgifter i de tunnaste områdena (agent/A_UPPGIFTER_MA2C_2026-12-07.md).
// Svaren räknas om här oberoende av byggskriptet tools/bygg-a-uppgifter-ma2c-2026-12-07.py.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const vm = require('vm');
const path = require('path');

const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma2.js'), 'utf8'), c);
const bank = c.window.BANKMA2;
const q = (id) => bank.find((t) => t.id === id);
const IDS = ['2.1235', '2.1236', '3.2174', '3.2175', '3.2176', '3.2177', '4.2160', '4.2161', '4.2162', '4.2163', '4.2164', '4.2165'];
const OMR = {
  '2.1235': 'nollproduktmetoden', '2.1236': 'nollproduktmetoden', '3.2174': 'topptriangel_transversal',
  '3.2175': 'topptriangel_transversal', '3.2176': 'avstandsformeln_mittpunktsformeln',
  '3.2177': 'avstandsformeln_mittpunktsformeln', '4.2160': 'tabeller_diagram', '4.2161': 'tabeller_diagram',
  '4.2162': 'linjar_regression', '4.2163': 'standardavvikelse', '4.2164': 'standardavvikelse', '4.2165': 'kvartiler_percentiler',
};
const synlig = (h) => String(h || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ');
const sx = (v) => { const m = v.reduce((a, b) => a + b, 0) / v.length; return Math.sqrt(v.reduce((a, b) => a + (b - m) ** 2, 0) / (v.length - 1)); };
const lika = (a, b, m) => assert.equal(JSON.stringify(a), JSON.stringify(b), m); // banken ligger i ett eget vm-sammanhang
const nara = (a, b, tol = 1e-9) => assert.ok(Math.abs(a - b) <= tol, `${a} ≠ ${b}`);

test('tolv A-uppgifter på nivå 4–5 i rätt område och befintligt delmoment', () => {
  for (const id of IDS) {
    const t = q(id);
    assert.ok(t, id);
    assert.equal(t.omr, OMR[id], id);
    assert.equal(t.niva, 'A', id);
    assert.ok(t.traningsniva >= 4, id);
    assert.match(t.poang, /^0\/\d\/[12]$/, id);
    assert.equal(t.spel, true, id);
    assert.ok(bank.some((u) => u.id !== id && u.omr === t.omr && u.familj === t.familj), `${id}: delmomentet finns`);
    assert.ok(t.kurs.includes('2c'), id);
    if (t.spelDelar) {
      assert.equal(t.spelDelar[t.spelDelar.length - 1].niva, 'A', id);
      assert.equal(t.spelDelar[t.spelDelar.length - 1].traningsniva, 5, id);
      for (const d of t.spelDelar) assert.ok(!d.t, `${id}: delkorten delar spelIntro`);
    }
  }
  assert.equal(new Set(bank.map((t) => t.id)).size, bank.length);
});

test('texten följer stilguiden och rättningsinstruktioner står bara i kgInstruktion', () => {
  for (const id of IDS) {
    const t = q(id);
    for (const txt of [t.t, t.spelIntro, ...(t.spelDelar || []).map((d) => d.fraga)].map(synlig)) {
      assert.doesNotMatch(txt, /Använd GeoGebra|digitalt verktyg|\(Svara|[Ss]vara exakt|Avrunda|\bungefär\b|\balltså\b|Välj ett alternativ|Markera/, id);
    }
  }
  assert.equal(q('4.2164').kgInstruktion, 'Avrunda till två decimaler.');
  assert.equal(q('4.2162').spelDelar[0].kgInstruktion, 'Avrunda till en decimal.');
  for (const id of ['2.1235', '3.2177']) assert.match(q(id).kgInstruktion, /Ordningen spelar ingen roll\./, id);
  assert.match(q('4.2165').kgInstruktion, /tredje och det femte värdet/);
});

test('facit följer mallen: rubrik i varje steg, formel i någon rubrik, svarsrad och pq-formeln', () => {
  for (const id of IDS) {
    const t = q(id);
    const delar = t.spelDelar ? t.spelDelar.map((d) => d.s) : [t.s];
    for (const s of delar) {
      assert.equal((s.match(/<li>/g) || []).length, (s.match(/class="facit-rubrik"/g) || []).length, id);
      assert.match(s, /<p class="facit-rubrik">[^<]*\\\(/, `${id}: ingen rubrik med formel`);
      assert.match(s, /<p class="facit-svar"><strong>Svar:<\/strong>/, id);
      assert.doesNotMatch(s, /abc-formeln|\bNone\b|\bnull\b|\bundefined\b|\bNaN\b/, id);
    }
    assert.ok(synlig(t.ledtrad).length >= 30, `${id}: ledtråd`);
  }
  for (const id of ['2.1235', '3.2175', '3.2177']) assert.match(q(id).s, /pq-formeln/, id);
  for (const id of ['3.2174', '3.2175', '3.2176', '3.2177', '4.2162', '4.2165']) assert.match(q(id).t, /<svg/, `${id}: figur i frågan`);
});

test('nollproduktmetoden: svaren räknas om', () => {
  // 2.1235: x = −2 måste nolla andra faktorn.
  const p = (4 + 8) / 2;
  const los = [];
  for (let x = -20; x <= 20; x++) if ((x - 3) * (x * x + p * x + 8) === 0) los.push(x);
  lika(los.sort((a, b) => a - b), [...q('2.1235').rättSvar].sort((a, b) => a - b));
  assert.equal(q('2.1235').svarsstruktur, 'mängd');
  // 2.1236: rötterna 2 och 6 ger summan 8, och 6 = 3 · 2.
  const qq = q('2.1236').rättSvar;
  const r = [4 - Math.sqrt(16 - qq), 4 + Math.sqrt(16 - qq)];
  nara(r[1], 3 * r[0]);
});

test('geometri: svaren räknas om', () => {
  // 3.2174 a: kvadratens sida s med s/12 = (8 − s)/8. b: största arean b·h med b = 12 − 1,5h, numeriskt.
  const [s, A] = q('3.2174').rättSvar;
  nara(s / 12, (8 - s) / 8);
  let max = 0;
  for (let i = 0; i <= 8000; i++) { const h = i / 1000; max = Math.max(max, h * (12 - 1.5 * h)); }
  nara(max, A, 1e-6);
  // 3.2175: transversalsatsen x/6 = 4/(x + 2).
  const x = q('3.2175').rättSvar;
  nara(x / 6, 4 / (x + 2));
  assert.ok(x > 0);
  // 3.2176: sök C på linjen så att AC = BC, och räkna arean med koordinaterna.
  let C = null;
  for (let t = -50; t <= 50; t += 0.5) if (Math.abs(Math.hypot(t + 2, t + 2) - Math.hypot(t - 4, t + 4)) < 1e-12) C = [t, t + 3];
  assert.deepEqual(C, [3, 6]);
  nara(Math.abs((-2) * (-1 - C[1]) + 4 * (C[1] - 1) + C[0] * (1 + 1)) / 2, q('3.2176').rättSvar);
  // 3.2177: P på x-axeln med PA = 2 · PB.
  const P = [];
  for (let t = -40; t <= 40; t++) if (Math.abs(Math.hypot(t - 2, 6) - 2 * Math.hypot(t - 5, 3)) < 1e-12) P.push(t);
  lika(P, q('3.2177').rättSvar);
});

test('statistik: svaren räknas om', () => {
  // 4.2160: andelen yrkeselever bland dem med körkort.
  nara(100 * (0.4 * 0.75) / (0.4 * 0.75 + 0.6 * 0.3), q('4.2160').rättSvar);
  // 4.2161: medelvärdet för alla blir 16,0.
  const n = q('4.2161').rättSvar;
  nara((25 * 14.8 + 30 * 16.4 + n * 17) / (55 + n), 16);
  // 4.2162: regressionslinjerna (minsta kvadratmetoden).
  const xs = [0, 1, 2, 3, 4, 5], el = [12, 19, 25, 33, 38, 46], be = [95, 88, 84, 75, 70, 63];
  const reg = (ys) => { const mx = 2.5, my = ys.reduce((a, b) => a + b) / 6; const k = xs.reduce((a, v, i) => a + (v - mx) * (ys[i] - my), 0) / 17.5; return [k, my - k * mx]; };
  const [k1, m1] = reg(el), [k2, m2] = reg(be);
  nara(Math.round((k1 * 8 + m1) * 10) / 10, q('4.2162').rättSvar[0]);
  let ar = 2020;
  while (k1 * (ar - 2020) + m1 <= k2 * (ar - 2020) + m2) ar++;
  assert.equal(ar, q('4.2162').rättSvar[1]);
  // 4.2163: det heltal som ger minst Sx tillsammans med 3, 7 och 9.
  const bast = [...Array(13).keys()].reduce((a, v) => (sx([3, 7, 9, v]) < sx([3, 7, 9, a]) ? v : a), 0);
  assert.equal(bast, q('4.2163').rättSvar);
  // 4.2164: största Sx för fyra heltal 1–10 med summan 20.
  let storst = 0;
  for (let a = 1; a <= 10; a++) for (let b = a; b <= 10; b++) for (let d = b; d <= 10; d++) {
    const e = 20 - a - b - d;
    if (e >= d && e <= 10) storst = Math.max(storst, sx([a, b, d, e]));
  }
  nara(Math.round(storst * 100) / 100, q('4.2164').rättSvar);
  // 4.2165: sju heltal med lådagrammets fem värden och medelvärdet 10.
  const los = [];
  for (let a = 5; a <= 9; a++) for (let b = 9; b <= 12; b++) if (3 + 5 + a + 9 + b + 12 + 20 === 70) los.push([a, b]);
  lika(los, [q('4.2165').rättSvar]);
});
