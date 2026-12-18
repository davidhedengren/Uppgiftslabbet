'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const {uppgift, kontroll} = require('./fy2-fas5-kontroll.cjs');

test('Wiens lag i båda riktningarna, temperaturkvoter och Stefan–Boltzmanns lag', () => {
  const b = 2.898e-3, sigma = 5.670374419e-8;
  const fall = [
    ['4.68',b/4500*1e9,'nm',1],['4.69',604*4800/7200,'nm',1],
    ['4.321',b/5800*1e9,'nm',1],['4.349',b/966e-9,'K',1],
    ['4.350',b/3200*1e9,'nm',1],['4.351',580/1.25,'nm',1],
    ['4.352',sigma*450**4,'W/m²',1],['4.353',7.35*(900/600)**4,'kW/m²',1]
  ];
  kontroll(fall);
  for (const [id] of fall) {
    const q = uppgift(id);
    assert.equal((q.s.match(/class="facit-v2/g)||[]).length,1,id);
    if (q.svarTabell) {
      assert.equal(q.svarTabell.length,1,id);
      for (const n of q.svarTabell[0]) assert.ok(Math.abs(n/q.rättSvar-1)<.001,id);
    }
  }
  assert.match(uppgift('4.349').t,/966 nm.*temperatur/);
  assert.match(uppgift('4.351').t,/580 nm.*25 %/);
  assert.match(uppgift('4.353').t,/7,35 kW.*600 K.*900 K/);
});
