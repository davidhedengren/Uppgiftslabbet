// Omgång 157: förklaringen står före uträkningen i 2.14 och 2.18, och kulor heter kulor hela kortet.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const bank = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
test('Ma3c 2.14 och 2.18: inget stycke efter uträkningen', () => {
  for (const q of bank('uppgiftermato1').filter((x) => ['2.14', '2.18'].includes(x.id))) assert.doesNotMatch(q.s, /\\\]<\/div><p>/, q.id);
});
test('Fy1: en fråga om kulan talar om kulor från början', () => {
  for (const q of bank('uppgifter')) if (/(Två|Tre) (positiva |negativa )?laddningar (är|ligger)/.test(q.t || '')) assert.doesNotMatch(q.t, /kulan/, q.id);
});
