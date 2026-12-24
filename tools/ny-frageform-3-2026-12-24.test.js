// Omgång 184: korten om lokala extrempunkter har inte alltid maximipunkten i det minsta nollstället, och svaren stämmer med derivatan.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'))(w);
const kort = (id) => Object.values(w).find(Array.isArray).find((q) => q.id === id);
const teckenbyte = (g, x) => [Math.sign(g(x - 0.01)), Math.sign(g(x + 0.01))].join();
test('Svaren är extrempunkter av rätt sort', () => {
  const max = '1,-1', min = '-1,1';
  for (const [id, g, sort] of [
    ['2.602', (x) => (x + 3) * (x - 3), max], ['2.613', (x) => (5 - x) * (x - 7), max], ['2.666', (x) => 3 * (x + 2) * (x - 1), min],
    ['3.969', (x) => x * x + 3 * x - 4, max], ['3.973', (x) => -(x + 3) * (x + 2), max], ['3.1018', (x) => x * x - x - 30, min],
  ]) {
    const q = kort(id);
    assert.equal(teckenbyte(g, q.rättSvar), sort, id);
    assert.match(q.t, sort === max ? /maximipunkt/ : /minimipunkt/, id);
  }
});
test('Konstanterna ger rätt lutning och area', () => {
  assert.equal(12 * kort('2.714').rättSvar, 6);
  assert.equal(3 + kort('2.715').rättSvar, -2);
  assert.equal(3 * kort('3.951').rättSvar ** 2, 48);
  assert.equal(kort('3.1098').rättSvar, 20 * 5 - 2 * 5 ** 2);
  assert.equal(kort('3.837').rättSvar, 3);
});
