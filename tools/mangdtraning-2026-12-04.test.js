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

test('Ma 3 ger rätt optimum för de antal och tider som modellen tillåter', () => {
  const bank = uppgifter('uppgiftermato1.js');
  const svar = id => bank.find(t => t.id === id).rättSvar;
  const heltal = (min, max) => Array.from({length: max - min + 1}, (_, i) => min + i);
  const extraKostnader = [120, 210, 340, 450];
  const vinst = heltal(0, 4).map(n =>
    n * 300 - extraKostnader.slice(0, n).reduce((summa, kr) => summa + kr, 0)
  );
  assert.equal(svar('3.1274'), vinst.indexOf(Math.max(...vinst)));
  const styckkostnader = heltal(10, 60).map(x => 12 + x / 5 + 180 / x);
  assert.equal(svar('3.1275'), Math.min(...styckkostnader));
  const tider = [0, 2, 6, 7];
  const overskott = tider.map(t => t ** 3 - 12 * t ** 2 + 36 * t + 60);
  assert.equal(svar('3.1276'), tider[overskott.indexOf(Math.max(...overskott))]);
  const hyra = [10, 20, 30, 40].map(n => 1900 - 4 * (n - 25) ** 2);
  assert.equal(svar('3.1277'), Math.max(...hyra));
  const kostnader = heltal(0, 24).map(x => {
    const y = 24 - x;
    return x * x + 4 * x + 2 * y * y + 4 * y;
  });
  assert.equal(svar('3.1278'), kostnader.indexOf(Math.min(...kostnader)));
  const bastaVinst = kapacitet => Math.max(...heltal(0, kapacitet).map(x => 72 * x - 2 * x * x - 300));
  assert.equal(svar('3.1279'), bastaVinst(22) - bastaVinst(14));
});

test('LC-kretsens energi och reaktans ger rätt maskinsvar i angivna enheter', () => {
  const bank = uppgifter('uppgifter2.js');
  const strom = bank.find(t => t.id === '3.601');
  const spole = bank.find(t => t.id === '3.602');
  assert.equal(strom.svarEnhet, '%');
  assert.ok(Math.abs((strom.rättSvar / 100) ** 2 - 0.64) < 1e-12);
  assert.equal(spole.svarEnhet, 'mH');
  assert.ok(Math.abs(2 * Math.PI * 400 * spole.rättSvar / 1000 - 50) < 1e-12);
});

test('De 24 nya nivå 3-uppgifterna kan väljas som egna träningsuppgifter', () => {
  const serier = [
    ['uppgifterma1.js', 2, 651, 655],
    ['uppgifterma2.js', 4, 2156, 2159],
    ['uppgiftermato2.js', 2, 738, 743],
    ['uppgiftermatf1.js', 2, 726, 731],
    ['uppgifter2.js', 4, 542, 544]
  ];
  for (const [fil, prefix, forsta, sista] of serier) {
    const bank = uppgifter(fil);
    for (let i = forsta; i <= sista; i++) {
      const id = prefix + '.' + i;
      const task = bank.find(q => q.id === id);
      assert.equal(task.traningsniva, 3, id);
      assert.equal(task.spel, true, id);
      assert.equal(task.självrättning, true, id);
    }
  }
});

test('Ma 2 räknar om kvartilavståndet efter att det ändrade värdet sorterats om', () => {
  const task = uppgifter('uppgifterma2.js').find(q => q.id === '4.2158');
  function kvartilavstand(varden) {
    const sorterade = [...varden].sort((a, b) => a - b);
    const undre = (sorterade[1] + sorterade[2]) / 2;
    const ovre = (sorterade[6] + sorterade[7]) / 2;
    return ovre - undre;
  }
  const ovriga = [10, 12, 14, 16, 18, 20, 25, 30];
  assert.equal(task.rättSvar, kvartilavstand([...ovriga, 35]) - kvartilavstand([...ovriga, 21]));
  assert.equal(task.geogebra, true);
  assert.equal(task.miniräknare, true);
});

test('Ma 2b tar med provprenumerationer som löper ut vid första månadsskiftet', () => {
  const task = uppgifter('uppgifterma2.js').find(q => q.id === '5.184');
  let antal = 2500;
  let manad = 0;
  while (antal < 3000) {
    manad++;
    antal *= 1.08;
    if (manad === 1) antal -= 200;
  }
  assert.equal(task.rättSvar, manad);
  assert.deepEqual([...task.kurs], ['2b']);
  assert.equal(task.traningsniva, 3);
});

test('PET-kamerans tidsskillnad ger dubbla avståndet från mittpunkten', () => {
  const task = uppgifter('uppgifter.js').find(q => q.id === '9.589');
  const avstandMeter = task.rättSvar / 100;
  const tidsskillnadNs = 2 * avstandMeter / 299792458 * 1e9;
  assert.ok(Math.abs(tidsskillnadNs - 0.40) < 1e-10);
  assert.equal(task.svarEnhet, 'cm');
  assert.equal(task.traningsniva, 3);
});

test('Ma 5 räknar sammanfallande element bara en gång i mängden {a, a², 2}', () => {
  const kort = uppgifter('uppgiftermatf1.js').find(q => q.id === '1.815');
  const losningar = [];
  for (let a = -10; a <= 10; a++) {
    if (new Set([a, a * a, 2]).size === 2) losningar.push(a);
  }
  assert.equal(kort.rättSvar, '{' + losningar.join(',') + '}');
  assert.equal(kort.svarFormat, 'mängd');
});

test('Vändningen vid fotocellen använder hastigheter med motsatta tecken', () => {
  const kort = uppgifter('uppgifter.js').find(q => q.id === '3.750');
  const sluthastighet = 2.4 + kort.rättSvar * 2;
  assert.ok(Math.abs(sluthastighet + 0.8) < 1e-12);
  assert.equal(kort.svarEnhet, 'm/s²');
  assert.equal(kort.traningsniva, 3);
});

test('Konjugeringens inverkan på produktens realdel är oberoende av realdelen hos w', () => {
  const kort = uppgifter('uppgiftermato2.js').find(q => q.id === '4.661');
  for (const a of [-5, 0, 7]) {
    const realdelMedKonjugat = 3 * a - 2 * (-4);
    const realdelUtanKonjugat = 3 * a - 2 * 4;
    assert.equal(kort.rättSvar, realdelMedKonjugat - realdelUtanKonjugat);
  }
});

test('Vagnens båda fjädrar bidrar till den återförande kraften', () => {
  const kort = uppgifter('uppgifter.js').find(q => q.id === '4.1214');
  assert.equal(kort.svarEnhet, 'cm');
  const meter = kort.rättSvar / 100;
  const ursprungligDragkraft = 5;
  const vanster = ursprungligDragkraft + 24 * meter;
  const hoger = ursprungligDragkraft - 36 * meter;
  assert.ok(Math.abs(vanster - hoger - 1.8) < 1e-12);
});
