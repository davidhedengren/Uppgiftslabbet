// Kvalitetslyftet omgång 236: rimliga värden i Fy2 1.101 och 2.536, och svaren följer av talen.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const w = {};
new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgifter2.js'), 'utf8'))(w);
const BANK = Object.values(w).find(Array.isArray);
const kort = id => BANK.find(q => q.id === id);

test('kraften på bilen i kurvan är rimlig', () => {
  const q = kort('1.101');
  assert.match(q.t, /1,30 kN/);
  assert.equal(q.svarEnhet, 'kN');
  assert.ok(Math.abs(q.rättSvar - 1.3 * (18 / 14) ** 2) < 1e-9);
  assert.match(q.s, /Kraften blir 2,15 kN\./);
});

test('klossen dras ut 30 cm och inte 3 m', () => {
  const q = kort('2.536');
  assert.match(q.t, /x=30\{,\}0\\\) cm/);
  assert.ok(Math.abs(q.rättSvar - Math.sqrt(46 / 0.4 * (0.3 ** 2 - 0.1 ** 2))) < 1e-9);
  assert.match(q.s, /Farten är 3,03 m\/s\./);
});
