'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const {uppgift} = require('./fy2-fas5-kontroll.cjs');

test('Fy2 visar alternativen och behåller fysiska riktningar på bladet', () => {
  for (const id of ['3.568','3.569','3.570','3.572','3.573','3.579','3.580','3.583']) {
    const q = uppgift(id);
    assert.ok(q.visaAlternativ,id);
    assert.equal(q.alternativ.filter(a=>a.ratt).length,1,id);
    assert.doesNotMatch(q.t.split('<svg')[0],/Välj |sammanlagd|vågrät|Använd g/);
    if (id !== '3.580') assert.match(q.t,/<svg/);
  }
  assert.match(uppgift('3.570').t,/österut.*horisontellt mot norr/);
  assert.match(uppgift('3.572').t,/norr och nedåt, 71°/);
  assert.match(uppgift('3.575').t,/höger.*slaka/);
  for (const g of [9.81,9.82]) {
    assert.equal((.00102*g/(.032*.08)).toFixed(1),'3.9');
    assert.equal((19.6/g).toFixed(1),'2.0');
  }
  assert.equal(uppgift('3.575').rättSvar.toFixed(1),'3.9');
  assert.equal(uppgift('3.575').svarTabell[0][0],.00102*9.81/(.032*.08));
  assert.equal(uppgift('3.576').svarEnhet,'mT');
  assert.equal(uppgift('3.576').rättSvar, Math.round((.538-.462)/2/(3.8*.10)*1000));
});

test('5.487 anger riktningen i Kunskapsgymmet och förklarar minustecknet i facit', () => {
  const q = uppgift('5.487');
  assert.doesNotMatch(q.t,/tecken|positiv/);
  assert.match(q.kgInstruktion,/bort från oss.*positiv/);
  assert.match(q.s,/mot oss/);
  assert.equal(q.rättSvar,2500-70*40);
});
