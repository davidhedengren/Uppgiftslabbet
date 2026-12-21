'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs'), path = require('node:path'), vm = require('node:vm');
const ctx = {window: {}};
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), ctx);
const bank = JSON.parse(JSON.stringify(ctx.window.BANKMATO1)).filter(t => t.omr === 'deriverbarhet');
const q = id => {const t = bank.find(t => t.id === id); assert.ok(t, id); return t;};
const urval = '3.1143 3.1159 3.1162 3.1163 3.1190 3.1191 3.1192 3.1193 3.1194 3.1213 3.1269 3.1270 3.1285 3.1287 3.1391 3.1392 3.1394 3.1397 3.1399 3.1402 3.1540 3.1541 3.1542 3.1544 3.1545 3.1546 3.1548 3.1549 3.1551 3.1552 3.1554 3.1556 3.1557 3.1558 3.1559 3.1560 1.1579 1.1679 1.1687'.split(' ').map(q);

test('Spår, hjälpmedel, läsbara villkor och egna ledtrådar på 39 kort', () => {
  assert.equal(new Set(urval.map(t => t.ledtrad)).size, 39);
  for (const t of urval) {
    const id = t.id;
    assert.ok(t.spel && t.självrättning && !t.spelDelar, id);
    assert.deepEqual(t.kurs, ['3.1270','3.1548'].includes(id) ? ['1c'] : ['1b','1c'], id);
    assert.equal(t.miniräknare, ['3.1143','3.1191','3.1213'].includes(id), id);
    assert.equal(t.geogebra, false, id);
    assert.doesNotMatch(t.t, /För funktionen .* gäller att/, id);
    assert.match(t.t.replace(/<svg[\s\S]*?<\/svg>/g, ''), /Bestäm|\?/, id);
    assert.match(t.s, /facit-svar/, id);
  }
  assert.equal(urval.filter(t => /\\begin\{cases\}.*&amp;.*\\\\.*&amp;.*\\end\{cases\}/.test(t.t)).length, 32);
  assert.equal(urval.filter(t => t.t.includes('<svg')).length, 7);
});

test('Återkopplingen skiljer på hopp, hörn och medelvärde', () => {
  const kort = urval.filter(t => t.alternativ?.length);
  assert.equal(kort.length, 6);
  assert.equal(new Set(kort.flatMap(t => t.alternativ.map(a => a.kommentar))).size, 24);
  for (const t of kort) {
    assert.equal(t.alternativ.filter(a => a.ratt).length, t.id === '3.1159' ? 2 : 1);
    if (t.id !== '3.1159') assert.equal(t.visaAlternativ, true);
    for (const a of t.alternativ) assert.ok(a.kommentar?.length > 30, t.id);
  }
  const rätt = id => q(id).alternativ.filter(a => a.ratt);
  assert.deepEqual(rätt('3.1159').map(a => a.txt).sort(), ['B','D']);
  assert.match(rätt('3.1190')[0].txt, /saknar derivata/);
  assert.match(q('3.1190').alternativ.find(a => a.txt.includes('2,5')).kommentar, /medelvärdet/);
  assert.match(rätt('3.1191')[0].kommentar, /2 från vänster och −1 från höger/);
  assert.match(rätt('3.1287')[0].kommentar, /\(1,2\).*\(1,3\)/);
  assert.match(q('3.1193').t, /berg- och dalbana/);
  assert.doesNotMatch(q('3.1193').t, /vägprofil/);
});

test('Lutning vid gränsen, ordnade svar och tillämpningarnas enheter', () => {
  for (const id of ['3.1162','3.1269']) {
    assert.match(q(id).t, /närmar sig.*från vänster.*från höger/);
    assert.deepEqual(q(id).rättSvar.slice(-2), [2*1,3]);
  }
  assert.deepEqual(q('3.1269').rättSvar, [3*1-1-1,2,3]);
  assert.equal(q('3.1270').svarsstruktur, 'mängd');
  assert.deepEqual(q('3.1270').rättSvar, [-1,3]);
  assert.doesNotMatch(q('3.1270').s, /Ett belopp får ett hörn/);
  assert.deepEqual(q('3.1394').svarEnhet, ['kr/kg','kr/kg']);
  assert.deepEqual(q('3.1542').svarEnhet, ['m/s','m/s']);
  const skatt = x => x<=50000 ? 0.32*x : 0.52*x-10000;
  assert.equal(skatt(50000), 0.52*50000-10000);
  assert.deepEqual(q('3.1546').rättSvar, [40000,60000].map(x => (skatt(x+100)-skatt(x))/100));
});

test('Motiveringen bedöms först efter sista talet', () => {
  for (const id of ['3.1143','1.1687']) assert.deepEqual(q(id).manuellKomplettering, [false,true]);
  for (const id of ['3.1397','3.1402']) assert.equal(q(id).manuellKomplettering, true);
  assert.equal(urval.filter(t => t.manuellKomplettering).length, 4);
  const [a,b] = q('3.1143').rättSvar;
  assert.equal(a, 2*1);
  assert.equal(a+b, 1**2);
  assert.match(q('3.1143').s, /\(x-t\)\^2\\ge0/);
  assert.equal(2*2+q('3.1397').rättSvar, 0.5*2**2);
  assert.equal(5+q('3.1402').rättSvar, 0.1*5**2);
  assert.deepEqual(q('1.1687').rättSvar, [2+2,2-3]);
  assert.match(q('1.1687').s, /Gränsvärdet finns inte/);
});

test('Höjd och lutning stämmer vid skarvarna, även med bråksvar', () => {
  const [a,b,c] = q('3.1213').rättSvar;
  assert.equal(q('3.1213').kgInstruktion, 'Svara exakt.');
  for (const fel of [a-b-2,2*a+b-3,a+b-(1+c)]) assert.ok(Math.abs(fel)<1e-12);
  const [u,v] = q('3.1163').rättSvar;
  assert.equal(4*u,8);
  assert.equal(u*2**2,8*2+v);
  const [k,m] = q('3.1554').rättSvar;
  assert.equal(k,3*2**2-3);
  assert.equal(2*k+m,2**3-3*2);
  const [p,r] = q('3.1557').rättSvar;
  assert.equal(-4*p,0.5);
  assert.equal(p*(2-4)**2+r,0.5*2);
});
