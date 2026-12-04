'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

function uppgifter(fil) {
  const context = {window: {}};
  vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'), context);
  return Object.values(context.window)[0];
}

test('Ma 2 kräver strikt mindre Sx och ger tillgång till GeoGebra', () => {
  const q = uppgifter('uppgifterma2.js').find(item => item.id === '4.2155');
  function sx(extra) {
    const data = [6, 10, 14, ...Array(extra).fill(10)];
    const medel = data.reduce((a,b) => a+b, 0) / data.length;
    return Math.sqrt(data.reduce((a,b) => a+(b-medel)**2, 0) / (data.length-1));
  }
  assert.equal(q.geogebra, true);
  assert.equal(q.miniräknare, true);
  assert.equal(sx(q.rättSvar-1), 2);
  assert.ok(sx(q.rättSvar) < 2);
});

test('Urval med villkor stämmer vid uppräkning av alla tillåtna delmängder', () => {
  const bank = uppgifter('uppgiftermatf1.js');
  const cases = [
    ['1.809', 7, 3, val => val.filter(i => i < 4).length === 1],
    ['1.810', 8, 5, val => val.includes(0) && !val.includes(1)],
    ['1.811', 10, 3, val => !(val.includes(0) && val.includes(1))],
    ['1.812', 7, 2, val => val[1]-val[0] > 1],
    ['1.814', 9, 4, val => [1,2].includes(val.filter(i => i >= 5).length)]
  ];
  for (const [id, n, k, tillatet] of cases) {
    let antal = 0;
    for (let mask = 0; mask < 2**n; mask++) {
      const val = Array.from({length:n}, (_,i) => i).filter(i => mask & (1 << i));
      if (val.length === k && tillatet(val)) antal++;
    }
    assert.equal(bank.find(t => t.id === id).rättSvar, antal, id);
  }
  const n = bank.find(q => q.id === '1.813').rättSvar;
  assert.equal((n-1)*(n-2)/2, 15);
});

test('Fy 2 skiljer mellan spänningsomsättning, minskad förlust och verkningsgrad', () => {
  const bank = uppgifter('uppgifter2.js');
  const expected = [[600*6/24, null], [0.8*((12000/300)**2-(12000/600)**2), 'W'], [100*(18*3)/(120*.5), '%']];
  for (const [index,[value,unit]] of expected.entries()) {
    const q = bank.find(t => t.id === '3.'+(595+index));
    assert.equal(q.rättSvar, value);
    assert.equal(q.svarEnhet ?? null, unit);
    assert.equal(q.miniräknare, true);
  }
});
