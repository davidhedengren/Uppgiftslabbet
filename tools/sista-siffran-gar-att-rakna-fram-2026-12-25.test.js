'use strict';
// Kvalitetslyftet omgång 313: varje talled i facit går att räkna fram med de siffror som står där.
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { avvikelser, tolka } = require('./talled.js');

// Kort där ledet med flit inte är en ren avrundning
const UNDANTAG = {
  uppgifter: ['4.85', '5.395', '6.442'], // 666,67 · 4,5 = 3000,0; halva sista siffran
  uppgifter2: ['6.366', '6.373'], // samma bråk med nämnaren uträknad
  uppgiftermatf1: ['2.699', '3.07', '3.26', '3.192', '3.42', '3.313'], // linjär approximation
  uppgiftermato1: ['2.1135', '4.213', '4.216', '4.609'], // givna närmevärden
  uppgiftermato2: [],
};

test('räknaren förstår skrivsättet i facit', () => {
  const varde = (s) => tolka(s).v;
  assert.equal(varde('\\frac{6\\cdot8}{2}+1{,}5'), 25.5);
  assert.equal(varde('3{,}0\\cdot10^{2}\\ \\mathrm{m}'), 300);
  assert.ok(Math.abs(varde('2\\sin30^\\circ') - 1) < 1e-12);
  assert.equal(tolka('mg\\sin30^\\circ'), null);
});

for (const [fil, undantag] of Object.entries(UNDANTAG)) {
  test(`${fil}: nästa led är det föregående avrundat`, () => {
    const w = {};
    new Function('window', fs.readFileSync(path.join(__dirname, '..', `${fil}.js`), 'utf8'))(w);
    const { led, ut } = avvikelser(Object.values(w).find(Array.isArray));
    assert.ok(led > 3000, `bara ${led} led lästes`);
    assert.deepEqual(ut.filter(([id]) => !undantag.includes(id)), []);
  });
}
