'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const {uppgift, kontroll} = require('./fy2-fas5-kontroll.cjs');

test('Faradays lag för flödesändring, mätvärden och fördubblad tid', () => {
  kontroll([['3.130',250*.30e-3/.040,'V',1],['3.131',500*(.2-.08)/15,'V',1],['3.132',2.4*40/80,'V',1]]);
  assert.match(uppgift('3.130').t,/varje varv.*0,30 mWb/);
  assert.match(uppgift('3.131').t,/0,08 mWb till 0,20 mWb/);
  assert.match(uppgift('3.132').t,/40 ms.*80 ms.*samma värden/);
});
