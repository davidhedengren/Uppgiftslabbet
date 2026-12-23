// Omgång 156: svaren till de omskrivna Ma3c-korten räknas om från talen i frågan.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '../uppgiftermato1.js'), 'utf8'))(w);
const kort = (id) => Object.values(w).find(Array.isArray).find((q) => q.id === id);
test('Tangentens skärning med axlarna', () => {
  assert.equal(kort('3.870').rättSvar, 25 / 10);
  assert.equal(kort('3.856').rättSvar, 15 - 12 * 3);
  const x = -10 / 10;
  assert.equal(kort('2.743').rättSvar, 5 * x * x + 10 * x);
});
test('Största och minsta värdet är konstanten i uttrycket', () => {
  for (const id of ['3.848', '3.920']) {
    const q = kort(id);
    assert.match(q.t, /Hur stort är det (största|minsta) värdet/);
    assert.equal(q.rättSvar, Number(q.t.match(/\^2\+(\d+)/)[1]));
  }
  assert.equal(kort('3.867').rättSvar, 10);
});
