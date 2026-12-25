'use strict';
// Kvalitetslyftet omgång 310: facit namnger det som friläggs, och värdena sätts in i formeln.
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

function las(fil) {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter((q) => !q.historisk);
}
const FY1 = las('uppgifter.js');
const FY2 = las('uppgifter2.js');
const kort = (bank, id) => bank.find((q) => q.id === id);
const facit = (q) => [q.s, ...(q.spelDelar || []).map((d) => d.s)].filter(Boolean);

test('rubriken säger vad som ska friläggas', () => {
  for (const q of FY1) for (const s of facit(q)) {
    assert.doesNotMatch(s, /Frilägg (kroppen|föremålet)/, q.id);
    for (const [, r] of s.matchAll(/<p class="facit-rubrik">(Frilägg[^<]*)<\/p>/g)) {
      assert.doesNotMatch(r, /verkar på (den|det|dem|personen) och /, `${q.id}: ${r}`);
      if (/\\\(f\\\)$/.test(r)) assert.fail(`${q.id}: ${r}`);
    }
  }
});

test('det frilagda föremålet finns i frågan', () => {
  for (const q of FY1) for (const [, namn] of (q.s || '').matchAll(/<p class="facit-rubrik">Frilägg ([a-zåäö ]+): rita/g)) {
    const text = q.t.toLowerCase();
    const sist = namn.split(' ').pop();
    const stam = sist.replace(/(orna|arna|erna|en|et|n|t)$/, '').slice(0, 5);
    assert.ok(text.includes(stam), `${q.id}: ${namn}`);
  }
});

test('formeln följs av insatta värden', () => {
  assert.match(kort(FY1, '2.129').s, /\\sqrt\{\\frac\{1\{,\}7634/);
  assert.match(kort(FY1, '2.184').s, /\\sqrt\[3\]\{152\{,\}4\}/);
  assert.match(kort(FY1, '9.147').s, /\\frac\{143\{,\}6\}\{44\{,\}2\+143\{,\}6\}/);
  assert.match(kort(FY2, '6.343').s, /1\{,\}6726\\cdot10\^\{-27\}/);
  assert.ok(Math.abs(Math.sqrt(1.7634e-6 / Math.PI) - 7.492e-4) < 1e-7);
  assert.ok(Math.abs(Math.cbrt(152.4) - 5.34) < 0.005);
  assert.ok(Math.abs(143.6 / (44.2 + 143.6) - 0.765) < 0.0005);
  assert.ok(Math.abs(1.6726e-27 * 2.998e8 ** 2 - 1.503e-10) < 1e-13);
  assert.ok(Math.abs(9.109e-31 * 2.998e8 ** 2 - 8.187e-14) < 1e-17);
});

test('rörelseenergin heter E_k i Fysik 2, också i uppställda rader', () => {
  for (const q of FY2) for (const s of facit(q)) assert.doesNotMatch(s, /(?:\\\\|\\\[|\})K&?=/, q.id);
});
