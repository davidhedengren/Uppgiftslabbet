// Omgång 146: mängdkort i Ma3c med ny frågeform. Svaren räknas ut på nytt ur uppgiftens tal.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const w = {};
new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'))(w);
const kort = (id) => w.BANKMATO1.find((q) => q.id === id);
const nara = (id, v, tol = 1e-9) => assert.ok(Math.abs(kort(id).rättSvar - v) <= tol, `${id}: ${kort(id).rättSvar} mot ${v}`);
const pa = (f, a, b) => Array.from({ length: 1001 }, (_, i) => a + (b - a) * i / 1000).map((x) => [x, f(x)]);

test('Största och minsta värde', () => {
  nara('3.910', Math.min(...pa((x) => -((x - 6) ** 2) + 8, 1, 4).map((p) => p[1])));
  nara('3.938', Math.max(...pa((x) => -((x - 5) ** 2) + 3, 2, 6).map((p) => p[1])));
  nara('3.1075', pa((x) => -((x - 4) ** 2) + 10, 0, 3).sort((a, b) => b[1] - a[1])[0][0]);
});
test('Integralens gräns ger arean 24', () => assert.equal(3 * kort('3.1022').rättSvar ** 2 / 2, 24));
test('Geometriska summor', () => {
  const summa = (a, k, n) => Array.from({ length: n }, (_, i) => a * k ** i).reduce((x, y) => x + y, 0);
  nara('4.152', summa(4, -2, 5));
  nara('4.155', summa(120, 0.8, 6), 0.005);
});
test('Omkretsen', () => nara('4.115', 6.5 + 9.2 + Math.sqrt(6.5 ** 2 + 9.2 ** 2 - 2 * 6.5 * 9.2 * Math.cos(75 * Math.PI / 180)), 1e-4));
test('Tangenterna', () => {
  nara('2.765', -1 - 1 / -2);
  nara('3.1034', 19 + 8 * (3 - 4));
  for (const id of ['2.651', '3.855', '3.869']) assert.match(kort(id).s, /<strong>Svar:<\/strong> \\\(y\\\)-koordinaten är/);
});
