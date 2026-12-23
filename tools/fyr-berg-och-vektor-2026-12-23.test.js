// Omgång 177: fyren i Ma1 4.573 är inte orimligt hög, och figur, fråga och svar har samma tal.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const kort = (f, id) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f), 'utf8'))(w); return Object.values(w).find(Array.isArray).find((q) => q.id === id); };
test('Fyren', () => {
  const q = kort('uppgifterma1.js', '4.573');
  const T = (g) => Math.tan(g * Math.PI / 180);
  const h = 90 * T(12) * T(20) / (T(20) - T(12));
  assert.ok(Math.abs(q.rättSvar - h) < 1e-9 && h < 60);
  assert.match(q.s, /Fyren är cirka 46 m hög/);
  assert.doesNotMatch(q.t + q.s + q.ledtrad, /200(?!0)/);
});
test('Vektorkortet använder skilda bokstäver för faktorn och den sökta koordinaten', () => {
  assert.doesNotMatch(kort('uppgifterma1.js', '4.564').s, /=k\\vec/);
});
