'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const window = {};
for (const file of ['uppgifter.js', 'uppgifter2.js']) {
  vm.runInNewContext(fs.readFileSync(require.resolve('../'+file), 'utf8'), {window});
}
const fy1 = id => window.BANK.find(t => t.id === id);
const fy2 = id => window.BANK2.find(t => t.id === id);
const text = t => t.t.replace(/<svg[\s\S]*?<\/svg>/g,'');

test('Nivå 1 frågar direkt och behåller den fysik eleven behöver', () => {
  assert.doesNotMatch(text(fy1('5.876')), /komposant/);
  assert.match(text(fy1('5.876')), /4,0 m.*arbete/);
  assert.match(text(fy1('4.1444')), /120 N.*30 N/);
  assert.equal(fy1('4.1444').rättSvar,(120-30)/30);
  assert.match(text(fy2('2.100')), /15 kHz.*25 kHz.*höra/);
  assert.match(text(fy2('3.566')), /8,0 cm.*fältlinje.*500 V\/m.*spänningen/);
});

test('Arbete och urladdning har entydiga riktningar och gränsvärden', () => {
  assert.match(fy2('3.565').t, /högre till lägre potential/);
  assert.ok(Math.abs(fy2('3.565').rättSvar-5e-6*120*1000)<1e-12);
  assert.match(fy2('3.350').t, /nå gränsen/);
  assert.ok(Math.abs(fy2('3.350').rättSvar-1000*(.002-4500/3e6))<1e-9); // mm
  assert.match(fy1('5.796').t, /redan.*4,0 cm.*totalt 10 cm/);
  assert.ok(Math.abs(fy1('5.796').rättSvar-500*(.10**2-.04**2)/2)<1e-12);
});

test('Lika bidrag till ljudintensiteten och rätt decibelskillnad', () => {
  for (const [id,n,total] of [['2.337',2,85],['2.341',4,140]]) {
    const t = fy2(id);
    assert.match(t.t,/lika mycket/);
    assert.ok(Math.abs(t.rättSvar-(total-10*Math.log10(n)))<1e-10);
  }
  assert.ok(Math.abs(fy2('2.346').rättSvar-10**(19/10))<1e-10);
});
