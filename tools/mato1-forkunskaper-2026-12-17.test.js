'use strict';
/* Ma3c: uppgifterna använder bara det som eleverna redan har gått igenom (användarbeslut 2026-12-17).
   Talet e kommer i talet_e, naturliga logaritmer i naturliga_logaritmer, derivata i kapitel 2 och vänster- och
   högergränsvärden i deriverbarhet. tools/mato1-kap1-forkunskaper-2026-12-17.py, tools/mato1-kap2-forkunskaper-2026-12-17.py, agent/MA3C_FORKUNSKAPER_2026-12-17.md. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const KAP1 = ['algebra_polynom', 'polynom', 'faktorisera_polynom', 'polynomekvationer', 'absolutbelopp', 'funktioner', 'polynomfunktioner',
  'rationella_uttryck', 'forkorta_rationella', 'rationella_ekvationer', 'rakna_rationella', 'tangent_sekant', 'gransvarde', 'kontinuitet'];
const synligt = (q) => JSON.stringify([q.t, q.s, q.ledtrad, q.alternativ, q.spelDelar, q.spelIntro]).replace(/<svg[\s\S]*?<\/svg>/g, '');
const REGLER = {
  'talet e': /(?<![a-zA-Zåäö\\])e\^|\\mathrm\{e\}|e⁰|talet e\b|\be upphöjt/,
  'ln': /\\\\ln\b|\bln\s*\(/,
  'derivata': /f'\(|f′|\\\\prime|[Dd]erivat/,
  'vänster- och högergränsvärden': /\\\\to\s*-?[\d.,{}a-c]+\^\{?[-+]|vänstergränsvärde|högergränsvärde/,
};

for (const [namn, rx] of Object.entries(REGLER)) {
  test(`kapitel 1 använder inte ${namn}`, () => {
    const traffar = B.filter((q) => KAP1.includes(q.omr) && rx.test(synligt(q))).map((q) => q.id);
    assert.deepEqual(traffar, []);
  });
}

test('omskrivna lösningar har kvar sina svar', () => {
  const Q = (id) => B.find((q) => q.id === id);
  assert.equal(Q('1.1605').rättSvar, -9); assert.equal(Q('1.1612').rättSvar, 0.375); assert.deepEqual(Q('1.1621').rättSvar, [2, 3]);
  assert.equal(Q('1.866').rättSvar, 0.8); assert.equal(Q('1.981').rättSvar, 2.5); assert.deepEqual(Q('1.982').rättSvar, [2, 3]);
  assert.equal(Q('3.33').rättSvar, 1); assert.equal(Q('1.430').rättSvar, 3000); assert.equal(Q('1.434').rättSvar, 2.5);
  assert.match(Q('3.33').s, /\(x-1\)\^2\(x\+3\)/);
  assert.match(Q('1.261').s, /1\+3h\+h\^2/);
  const mc = Q('1.484').alternativ; assert.equal(mc.filter((a) => a.ratt).length, 1); assert.equal(mc[0].ratt, false);
});

const KAP2_FORE_EXP = ['andringskvoter', 'begreppet_derivata', 'numerisk_derivering', 'derivatans_definition', 'deriveringsregler',
  'derivata_polynom', 'derivata_potens', 'tangenter'];
for (const namn of ['talet e', 'ln']) {
  test(`kapitel 2 före derivata_exponential använder inte ${namn}`, () => {
    const traffar = B.filter((q) => KAP2_FORE_EXP.includes(q.omr) && REGLER[namn].test(synligt(q))).map((q) => q.id);
    assert.deepEqual(traffar, []);
  });
}

test('kort med e och ln ligger i områdena där innehållet gås igenom', () => {
  const Q = (id) => B.find((q) => q.id === id);
  const flytt = { '2.113': 'talet_e', '2.323': 'talet_e', '2.118': 'derivata_a_x', '2.209': 'derivata_a_x', '2.255': 'derivata_a_x', '2.1254': 'exp_tillampningar' };
  for (const [id, omr] of Object.entries(flytt)) { assert.equal(Q(id).omr, omr, id); assert.equal(Q(id).kap, 2, id); assert.ok(Q(id).omrTidigare.length, id); }
  assert.doesNotMatch(Q('2.323').s, /\\ln/);
});

test('omskrivna modeller i numerisk_derivering har omräknade svar', () => {
  const Q = (id) => B.find((q) => q.id === id).rättSvar, nara = (a, b, e = 1e-9) => assert.ok(Math.abs(a - b) < e, `${a} ≠ ${b}`);
  nara(1200 * Math.log(1.08) * 1.08 ** Q('2.321'), 150);
  nara(Q('2.346'), 9 * Math.log(3) ** 2);
  nara(Q('2.713'), Math.round(100 * Math.log(2 / Math.log(3)) / Math.log(3)) / 100);
  const x0 = Math.log(3 / Math.log(2)) / Math.log(2); assert.deepEqual(Q('2.1278'), [Math.round(x0 * 100) / 100, Math.round((2 ** x0 - 3 * x0) * 100) / 100]);
  nara(Q('2.1306'), 50 * 0.82 ** 5 * Math.log(0.82));
  nara(Q('2.1847'), 2000 * 1.03 ** 10 * Math.log(1.03));
  nara(Q('2.1850'), 2 - 1 / Math.log(1.5));
});


// 2026-12-17, användaren: ”a^x, e flyttas” (tools/mato1-exponential-ordning-2026-12-17.py och bygg-mato1-derivata-exponential-ax-2026-12-17.py).
const LN2 = /\\ln(?![a-zA-Z])|\bln\s*\(/;
const E2 = /(?<![\\a-zA-Zåäö]{2})(?<!\\)e\^|\\mathrm\{e\}|e⁰|talet e\b|\be upphöjt|\\exp/;
test('derivata_exponential handlar om a^x: ingen e och ingen ln', () => {
  const U = B.filter((q) => q.omr === 'derivata_exponential');
  assert.ok(U.length >= 60, U.length);
  assert.deepEqual(U.filter((q) => E2.test(synligt(q)) || LN2.test(synligt(q))).map((q) => q.id), []);
  for (const n of [3, 4, 5]) assert.ok(U.filter((q) => q.traningsniva === n).length >= 2, `nivå ${n}`);
});
test('talet_e använder inte ln, och de flyttade korten minns sitt gamla område', () => {
  assert.deepEqual(B.filter((q) => q.omr === 'talet_e' && LN2.test(synligt(q))).map((q) => q.id), []);
  const Q = (id) => B.find((q) => q.id === id);
  const flytt = { '2.1116': 'talet_e', '2.1135': 'talet_e', '2.1123': 'naturliga_logaritmer', '2.1633': 'naturliga_logaritmer', '2.820': 'exp_tillampningar',
    '2.1627': 'derivata_a_x', '2.56': 'derivata_a_x', '2.1199': 'derivata_a_x', '2.826': 'naturliga_logaritmer', '2.1504': 'naturliga_logaritmer' };
  for (const [id, omr] of Object.entries(flytt)) { assert.equal(Q(id).omr, omr, id); assert.equal(Q(id).kap, 2, id); assert.ok(Q(id).omrTidigare.length, id); }
  const mc = Q('2.1605').alternativ; assert.equal(Q('2.1605').omr, 'derivata_exponential'); assert.equal(mc.filter((a) => a.ratt).length, 1); assert.equal(mc[0].ratt, false);
  assert.match(mc.find((a) => a.ratt).txt, /0\{,\}5\^x/);
});
test('nya a^x-kort har omräknade svar', () => {
  const Q = (id) => B.find((q) => q.id === id), nara = (a, b, e = 1e-9) => assert.ok(Math.abs(a - b) < e, `${a} ≠ ${b}`);
  nara(Q('2.1922').rättSvar, 9.9); nara(Q('2.1923').rättSvar, -6 / 40 * 10); nara(Q('2.1924').rättSvar, 784 / 20000 * 30000);
  nara(Q('2.1925').rättSvar, 3.47 / 5 * 20); nara(Q('2.1926').rättSvar, Math.SQRT2); nara(Q('2.1927').rättSvar, 50 / (29.1 / 500));
  nara(Q('2.1928').rättSvar, Math.log10(5 / (23 / 80) / 80) / Math.log10(0.75)); nara(Q('2.1929').rättSvar, 1.5);
  // räknarens avrundade f'(0) ger samma svar som den exakta derivatan inom toleransen
  for (const [id, exakt] of [['2.1922', 9 * Math.log(3)], ['2.1924', 30000 * Math.log(1.04)], ['2.1925', 20 * Math.log(2)], ['2.1927', 50 / Math.log(1.06)],
    ['2.1928', Math.log(5 / -Math.log(0.75) / 80) / Math.log(0.75)]]) assert.ok(Math.abs(exakt - Q(id).rättSvar) <= Q(id).tolerans, `${id} ${exakt}`);
});

// 2026-12-17: andraderivata, primitiva funktioner och integraler först där de gås igenom (tools/mato1-kap3-forkunskaper-2026-12-17.py).
const ORDNING = [...KAP1, 'andringskvoter', 'begreppet_derivata', 'numerisk_derivering', 'derivatans_definition', 'deriveringsregler', 'derivata_polynom',
  'derivata_potens', 'tangenter', 'derivata_exponential', 'talet_e', 'naturliga_logaritmer', 'derivata_a_x', 'exp_tillampningar', 'derivatan_och_grafen',
  'andraderivatan', 'extrempunkter', 'storsta_minsta', 'problemlosning_derivata', 'extremvarde_modellering', 'fler_extremvarde', 'deriverbarhet', 'primitiva',
  'primitiva_villkor', 'integral_area', 'integralberakning', 'integral_tillampningar'];
for (const [namn, rx, fran] of [['andraderivata', /f''|f″|\\\\prime\\\\prime|[Aa]ndraderivat|y''/, 'andraderivatan'],
  ['primitiv funktion', /[Pp]rimitiv/, 'primitiva'], ['integral', /\\\\int|∫|[Ii]ntegral/, 'integral_area']]) {
  test(`ingen ${namn} före ${fran}`, () => {
    const fore = ORDNING.slice(0, ORDNING.indexOf(fran));
    assert.deepEqual(B.filter((q) => fore.includes(q.omr) && rx.test(synligt(q))).map((q) => q.id), []);
  });
}
test('kort med andraderivata, primitiva och integraler flyttade dit innehållet gås igenom', () => {
  const Q = (id) => B.find((q) => q.id === id);
  const flytt = { '2.344': 'andraderivatan', '2.1229': 'andraderivatan', '2.1200': 'andraderivatan', '2.378': 'primitiva_villkor', '3.340': 'primitiva_villkor',
    '3.775': 'integralberakning', '3.1243': 'integral_area', '5.11': 'integralberakning', '3.1199': 'integralberakning' };
  for (const [id, omr] of Object.entries(flytt)) { assert.equal(Q(id).omr, omr, id); assert.equal(Q(id).kap, 3, id); assert.ok(Array.isArray(Q(id).omrTidigare), id); }
  assert.deepEqual(Q('5.11').omrTidigare, ['np_repetition', 'primitiva_villkor']);
  for (const id of ['3.618', '3.620', '3.622']) { assert.match(Q(id).s, /facit-svar/, id); assert.doesNotMatch(Q(id).s, /\\int/, id); }
});
