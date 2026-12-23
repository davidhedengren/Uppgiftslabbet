'use strict';
/* Omgång 120: facit räknar inte "funktionsvärdena i nollställena" när derivatans nollställen menas,
   och frågor om största och minsta värde har funktionen i meningen. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
for (const [kurs, fil] of [['mato1', 'uppgiftermato1.js'], ['mato2', 'uppgiftermato2.js']]) {
  test(`${kurs}: extremvärden räknas där derivatan är noll`, () => {
    for (const q of bank(fil)) for (const s of [q.s, ...(q.spelDelar || []).map(d => d.s)]) {
      assert.doesNotMatch(s || '', /<p class="facit-rubrik">(?:Beräkna|Jämför) [^<]*? i nollställe/, q.id);
    }
  });
  test(`${kurs}: största och minsta värde frågas med funktionen i meningen`, () => {
    for (const q of bank(fil)) assert.doesNotMatch(q.t, /största och minsta värde[^<]*(?: för|:)<\/p><p>\\\[/, q.id);
  });
}
test('3.02 har kvar funktion och intervall, 3.337 har en egen funktion', () => {
  const m = new Map(bank('uppgiftermato1.js').map(q => [q.id, q]));
  assert.match(m.get('3.02').t, /f\(x\)=x\^3-3x\^2\+2\\\) då \\\(-1\\le x\\le3/);
  assert.match(m.get('3.337').t, /f\(x\)=x\^3-27x\\\) då \\\(-2\\le x\\le6/);
  const v = [-2, 3, 6].map(x => x ** 3 - 27 * x);
  assert.deepEqual([...m.get('3.337').rättSvar], [Math.max(...v), Math.min(...v)]);
});
