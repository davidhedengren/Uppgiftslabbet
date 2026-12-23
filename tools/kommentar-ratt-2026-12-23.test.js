// Omgång 76 och 77: när de felaktiga alternativen har kommentarer har också det rätta en.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

for (const b of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
  test(`${b}: rätt alternativ har en kommentar`, () => {
    const w = {};
    new Function('window', fs.readFileSync(path.join(__dirname, '..', b + '.js'), 'utf8'))(w);
    const fel = [];
    for (const q of Object.values(w)[0]) for (const o of [q, ...(q.spelDelar || [])]) {
      const A = Array.isArray(o.alternativ) ? o.alternativ : [];
      const ratt = A.filter((a) => a.ratt);
      if (ratt.length !== 1 || !A.some((a) => !a.ratt && a.kommentar)) continue;
      if (!ratt[0].kommentar) fel.push(`${q.id}: saknas`);
      else if (A.filter((a) => a.kommentar === ratt[0].kommentar).length > 1) fel.push(`${q.id}: samma som ett annat alternativ`);
    }
    assert.deepEqual(fel, []);
  });
}

test('Ma3c: decimaltal i talpar skrivs med {,} och mellanrum efter semikolonet', () => {
  const s = fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8');
  assert.deepEqual(s.match(/\(\d+,\d+;\d+,\d+\)/g) || [], []);
});
