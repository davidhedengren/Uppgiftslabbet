'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const window = {};
for (const file of ['uppgifter.js', 'uppgifter2.js']) {
  vm.runInNewContext(fs.readFileSync(require.resolve('../'+file), 'utf8'), {window});
}

function solution(bank, n, expected) {
  const t = bank.find(q => q.id === '5.'+n);
  assert.ok(Math.abs(t.rättSvar-expected) < 1e-8, t.id);
  assert.match(t.s, /Givet och sökt/);
  return t.s;
}

test('Impuls och medelkraft skiljer mellan riktning och storlek', () => {
  const fy1 = (n,v) => solution(window.BANK,n,v);
  assert.match(fy1(282,.45*(0-18)), /åt vänster/);
  assert.match(fy1(808,75*15/.15), /-7\\,500.*storlek/);
  assert.match(fy1(809,.046*70/.00050), /0,046 kg.*0,00050 s/);
  assert.match(fy1(810,.60*(8-(-10))), /8\{,\}0-\(-10\)/);
  assert.match(fy1(811,400000*(25-15)/50), /-80\\,000.*storlek/);
  assert.match(fy1(812,1.5+4*.5/2), /\\Delta v=\\dfrac\{I\}\{m\}/);
  assert.match(fy1(813,1200*5/300), /6\\,000.*300/);
});

test('Landningarna använder den oavrundade farten och räknar med tyngdkraften', () => {
  for (const [n,m,h,t] of [[814,70,1.25,.25],[815,.06,1,.10]]) {
    const force = m*(9.82+Math.sqrt(2*9.82*h)/t);
    const s = solution(window.BANK,n,force);
    assert.match(s, /0-\(-v\)=v/);
    assert.match(s, /F=mg.*\\frac\{\\sqrt/);
    const value = s.match(/F\\approx (.*?)\\,\\mathrm N/)[1];
    assert.equal(Number(value.replace('\\,','').replace('{,}', '.')), +force.toFixed(n===814?2:3));
  }
});

test('Hubbles lag visar hur avståndet beräknas och avrundar bara på slutet', () => {
  for (const [n,v] of [[58,3500],[59,14000],[317,7000],[335,9100],[336,21000]]) {
    assert.ok(solution(window.BANK2,n,v/70).includes('d=\\frac{v}{H_0}'));
  }
  for (const [n,d] of [[45,340],[60,180],[316,90],[332,16.5],[333,100],[334,450]]) {
    assert.match(solution(window.BANK2,n,d*70), /70 km\/s för varje megaparsec/);
  }
  assert.match(solution(window.BANK2,332,1155), /1\\,155.*två värdesiffror.*Svar:.*1 200 km\/s/);
});
