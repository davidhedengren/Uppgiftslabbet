// Omgång 138: figuren i frågan visar inte det som eleven ska undersöka; den fullständiga figuren står i facit.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const las = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.fromEntries(Object.values(w).find(Array.isArray).map((q) => [q.id, q])); };

test('Sökta punkter ritas bara i facit', () => {
  for (const [fil, ids, p] of [['uppgiftermato1', ['4.47', '4.121'], 'B'], ['uppgiftermato1', ['4.206'], 'C'], ['uppgifterma1', ['4.21'], 'C']]) {
    const Q = las(fil);
    for (const id of ids) {
      const q = Q[id];
      assert.match(q.t, /<svg/, id);
      assert.doesNotMatch(q.t, new RegExp(`${p}[₁₂]|Två möjliga`), id);
      for (const n of '₁₂') assert.ok(q.s.includes(`>${p}${n}</text>`), id + n);
    }
  }
});

test('Ma3c: frågor om antalet trianglar visar inte trianglarna', () => {
  const fel = Object.values(las('uppgiftermato1')).filter((q) => /hur många (olika )?trianglar|vilka trianglar som är möjliga/i.test(q.t) && /[ABC][₁₂]<\/text>/.test(q.t)).map((q) => q.id);
  assert.deepEqual(fel, []);
});
