// Omgång 143: tre mängdkort med ny frågeform.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const kort = (f, id) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).find((q) => q.id === id); };

test('Minst 4 kronor på 5 kast', () => {
  const q = kort('uppgiftermatf1', '1.552');
  let antal = 0;
  for (let i = 0; i < 32; i++) if (i.toString(2).replace(/0/g, '').length >= 4) antal++;
  assert.equal(antal / 32, 3 / 16);
  assert.equal(q.rättSvar, '3/16');
  assert.match(q.t, /minst 4 kronor/);
});

test('Första termen och kvoten läses ur uppgiften', () => {
  const summa = (a, k, n) => Array.from({ length: n }, (_, i) => a * k ** i).reduce((x, y) => x + y, 0);
  const a = kort('uppgiftermato1', '4.297');
  const b = kort('uppgiftermato1', '4.224');
  assert.equal(summa(4, 2, 6), a.rättSvar);
  assert.ok(Math.abs(summa(500, 1.08, 4) - b.rättSvar) < 0.005);
  for (const q of [a, b]) assert.doesNotMatch(q.t, /[akn]=/);
});
