'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const {uppgift, kontroll} = require('./fy2-fas5-kontroll.cjs');

const vinkel = x => Math.asin(x)*180/Math.PI;
test('Gitter med given linjetäthet, uppmätt vinkel och känd gitterkonstant', () => {
  kontroll([['4.64',vinkel(600*500/1e6),'°',2],['4.65',1e3*Math.sin(23.9*Math.PI/180),'nm',2],
    ['4.66',vinkel(2*650*300/1e6),'°',2],['4.319',.6/Math.sin(17.5*Math.PI/180),'µm',2],
    ['4.332',vinkel(632/2000),'°',2],['4.333',2*vinkel(450*1200/1e6),'°',2]]);
  assert.match(uppgift('4.333').t,/mellan strålarna/);
  assert.match(uppgift('4.65').t,/23,9°.*våglängd/);
});
test('Dubbelspalt med rätt antal bandavstånd och relevanta ledtrådar', () => {
  kontroll([['4.318',2*.5/.25,'mm',1],['4.329',150*.60/20,'cm',1],
    ['4.330',4*200*.520/25,'cm',2],['4.331',15000*3.6/120,'nm',1]]);
  assert.match(uppgift('4.330').t,/andra ordningens båda/);
  assert.match(uppgift('4.330').t,/−2, −1, 0, 1 och 2/);
  for (const [id,x] of [['4.318',4/Math.sqrt(1-.002**2)],['4.329',4.5/Math.sqrt(1-.03**2)],
    ['4.330',16.64/Math.sqrt(1-.0416**2)],['4.331',450/Math.sqrt(1+.03**2)]]) {
    assert.ok(Math.abs(uppgift(id).svarTabell[0][0]-x)<1e-10,id);
  }
  for(const id of ['4.318','4.319','4.329','4.330','4.331','4.332','4.333']) {
    assert.match(uppgift(id).t,/<svg/);
    assert.doesNotMatch(uppgift(id).ledtrad,/fjärdedels|randvillkor/);
  }
});
