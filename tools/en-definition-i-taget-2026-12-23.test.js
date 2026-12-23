// Omgång 149: en rubrik som ger både sinus och cosinus hör till ett steg som använder båda.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
test('Rubriken ger bara den definition som steget använder', () => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'))(w);
  const fel = [];
  for (const q of w.BANKMATO1) for (const s of [q.s, ...(q.spelDelar || []).map((d) => d.s)]) {
    for (const m of (s || '').matchAll(/<p class="facit-rubrik">Definitionerna: \\\(\\sin([\s\S]*?)<\/p>([\s\S]*?)<\/li>/g)) if (!/\\sin/.test(m[2]) || !/\\cos/.test(m[2])) fel.push(q.id);
  }
  assert.deepEqual(fel, []);
});
