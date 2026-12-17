'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const {uppgift, kontroll} = require('./fy2-fas5-kontroll.cjs');

test('Rak ledare med känt avstånd, flyttad givare, ändrad ström och okänd ström', () => {
  kontroll([['3.123',0.2*8/.04,'µT',1],['3.124',100*5/10,'µT',1],
    ['3.125',40*15/6,'µT',1],['3.126',60*.05/.2,'A',2]]);
  assert.match(uppgift('3.124').t,/5,0 cm.*100 µT.*10 cm/);
  assert.match(uppgift('3.125').t,/40 µT.*6,0 A.*15 A/);
  for (const id of ['3.123','3.124','3.125','3.126']) assert.doesNotMatch(uppgift(id).ledtrad,/högerhand/i);
});
