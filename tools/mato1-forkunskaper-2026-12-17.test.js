'use strict';
/* Ma3c: uppgifterna använder bara det som eleverna redan har gått igenom (användarbeslut 2026-12-17).
   Talet e kommer i talet_e, naturliga logaritmer i naturliga_logaritmer, derivata i kapitel 2 och vänster- och
   högergränsvärden i deriverbarhet. tools/mato1-kap1-forkunskaper-2026-12-17.py, agent/MA3C_FORKUNSKAPER_2026-12-17.md. */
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
