// Omgång 154: Ma3c 3.1073 söker gränsen, och momentet i Fy1 4.301 anges med riktning.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const kort = (f, id) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).find((q) => q.id === id); };
test('Ma3c 3.1073: arean 40 under y=5x ger b=4', () => {
  const q = kort('uppgiftermato1', '3.1073');
  assert.equal(q.rättSvar, 4);
  assert.equal(5 * q.rättSvar ** 2 / 2, 40);
  assert.match(q.t, /arean 40 areaenheter/);
  assert.ok(q.s.includes('\\(b=4\\)'));
});
test('Fy1 4.301: svaret har en riktning', () => assert.match(kort('uppgifter', '4.301').s, /17 Nm moturs/));
test('Ma3c 4.100: alla stora tal är grupperade', () => { const q = kort('uppgiftermato1', '4.100'); assert.doesNotMatch(q.t + q.s, /\d{4}/); });
