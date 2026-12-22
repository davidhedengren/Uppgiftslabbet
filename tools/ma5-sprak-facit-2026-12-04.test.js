'use strict';

const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const context = {window: {}};
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../uppgiftermatf1.js'), 'utf8'), context);
const bank = new Map(context.window.BANKMATF1.map(task => [task.id, task]));

test('Räknar de sju omarbetade dubbletterna från uppgifternas villkor', () => {
  const numbers = Array.from({length: 120}, (_, i) => i + 1);
  assert.equal(bank.get('1.493').rättSvar, numbers.filter(n => n % 4 && n % 6).length);
  assert.equal(bank.get('1.544').rättSvar, 6 * 2 ** 2);
  assert.equal(bank.get('1.559').rättSvar, '3/16');
  const favourable = Array.from({length: 32}, (_, n) => n.toString(2))
    .filter(outcome => [...outcome].filter(digit => digit === '1').length <= 1);
  assert.equal(favourable.length / 32, 3 / 16);
  assert.equal(bank.get('2.554').rättSvar, numbers.find(d => d < 10 && (11 + 2*d) % 9 === 0));
  assert.equal(bank.get('2.523').rättSvar, Math.max(...numbers.filter(n => 90 % n === 0 && 150 % n === 0)));
  const seconds = Array.from({length: 180}, (_, i) => i + 1);
  assert.equal(bank.get('2.524').rättSvar, seconds.filter(n => n % 8 === 0 && n % 14 === 0).length);
  assert.equal(bank.get('2.552').rättSvar, Math.max(...seconds.filter(n => n > 50 && n < 150 && n % 6 === 0 && n % 8 === 0)));
});

test('Exakta och avrundade sannolikheter och gränsfallet för potensintegralen', () => {
  assert.match(bank.get('1.198').s, /14\}\{95\}\\\), cirka 14,7 %/);
  assert.match(bank.get('1.108').s, /frac14\\\), alltså 25 %/);
  assert.match(bank.get('3.62').s, /p=1/);
  assert.match(bank.get('3.62').s, /-\\ln a/);
});

test('Den andra delfrågan röjer inte den första på papper och fungerar fristående', () => {
  const task = bank.get('4.523');
  assert.doesNotMatch(task.t, /48[,.]75/);
  assert.match(task.spelDelar[1].t, /48,75/);
  const K = 1 / 0.005;
  assert.equal(bank.get('4.525').rättSvar[0], K);
  assert.match(bank.get('4.525').spelDelar[0].s, /närmar sig/);
});
