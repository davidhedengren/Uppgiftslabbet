// Omgång 155: reaktanskorten söker olika storheter, och kollisionerna med nya föremål nämner inga vagnar.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const bank = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const fy1 = bank('uppgifter'), fy2 = bank('uppgifter2');
test('Fy2 3.142 och 3.143: svaret ger tillbaka reaktansen i frågan', () => {
  const f = fy2.find((q) => q.id === '3.142'), c = fy2.find((q) => q.id === '3.143');
  assert.ok(Math.abs(1 / (2 * Math.PI * f.rättSvar * 100e-6) - 8) < 1e-9);
  assert.ok(Math.abs(1 / (2 * Math.PI * 1000 * c.rättSvar * 1e-6) - 34) < 1e-9);
  assert.equal(f.svarEnhet, 'Hz');
  assert.equal(c.svarEnhet, 'µF');
});
test('Fråga, facit och ledtråd nämner samma föremål', () => {
  for (const id of ['5.179', '5.180', '5.416', '5.729']) { const q = fy1.find((x) => x.id === id); assert.doesNotMatch(q.t + q.s + q.ledtrad, /vagn/i, id); }
  for (const id of ['2.175', '2.538']) { const q = fy2.find((x) => x.id === id); assert.doesNotMatch(q.t + q.s + q.ledtrad, /högtalar/i, id); }
});
