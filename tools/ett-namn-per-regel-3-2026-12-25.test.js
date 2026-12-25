'use strict';
// Kvalitetslyftet omgång 311: samma formel har samma namn i facitrubrikerna.
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

function rubriker(fil) {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'))(w);
  const ut = [];
  for (const q of Object.values(w).find(Array.isArray)) {
    if (q.historisk) continue;
    for (const s of [q.s, ...(q.spelDelar || []).map((d) => d.s)]) {
      const r = [...String(s || '').matchAll(/<p class="facit-rubrik">([\s\S]*?)<\/p>/g)].map((m) => m[1]);
      for (const x of r) ut.push([q.id, x]);
    }
  }
  return ut;
}
const FORBJUDET = {
  'uppgifter.js': [/^Densitet: \\\([mV]=/, /^Lodrät kraftjämvikt/, /^(Tid|Sträcka) med konstant fart: /, /^Hastighet vid konstant acceleration: \\\(v=v_0/,
    /^Tyngdkraften: \\\(F_g=mg\\\)/, /^Effekt: \\\((P=UI|E=)/],
  'uppgifter2.js': [/^Vågekvationen: \\\(v=/],
  'uppgiftermato1.js': [/^Punkt–riktningsformen/, /fundamentalsats/, /^Integralens värde: \\\(\\displaystyle/, /^Definitionen: \\\(\\(sin|cos|tan) v/, /^Derivera: \\\(D\(e/],
  'uppgiftermato2.js': [/^Integralens värde: \\\(\\displaystyle/, /Enpunktsformeln/, /[Aa]ndra kvadreringsregeln/, /^(Produkt|Kvot)regeln:?.*(fg'|f'g)/, /^Kvotregeln \\\(/],
};
for (const [fil, regler] of Object.entries(FORBJUDET)) {
  test(`${fil}: ett namn per regel`, () => {
    const alla = rubriker(fil);
    assert.ok(alla.length > 1000);
    for (const [id, r] of alla) for (const re of regler) assert.doesNotMatch(r, re, `${id}: ${r}`);
  });
}
