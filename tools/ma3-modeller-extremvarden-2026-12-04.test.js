'use strict';

const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const context = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../uppgiftermato1.js'), 'utf8'), context);
const bank = new Map(context.window.BANKMATO1.map(task => [task.id, task]));

test('NP-frågan om längd kan lösas fristående för en E-poäng', () => {
  const task = bank.get('2.545');
  assert.match(task.t, /åldern i år/);
  assert.match(task.t, /längden i centimeter/);
  assert.equal(task.poang, '1/0/0');
  assert.equal(task.niva, 'E');
  assert.equal(task.miniräknare, true);
  assert.match(task.s, new RegExp(String(Math.round(78 * Math.exp(0.07 * 16)))));
});

test('Biljettförsäljningens delkort ger sammanhang, eget facit och samma verktyg', () => {
  const task = bank.get('2.415');
  const [a, b] = task.spelDelar;
  for (const card of [a, b]) {
    assert.ok(card.t.startsWith(task.spelIntro));
    assert.equal(card.miniräknare, task.miniräknare);
    assert.equal(card.geogebra, task.geogebra);
  }
  assert.equal(task.rättSvar[0], 80 * 2 ** (3 - 1));
  assert.doesNotMatch(a.s, /640/);
  assert.equal(b.alternativ.filter(option => option.ratt).length, 1);
  assert.match(b.alternativ.find(option => option.ratt).txt, /fyra timmar.*640/);
});

test('Ändpunkter, diskreta optimum och numerisk integration', () => {
  const flows = [9, 10, 11, 12];
  const saving = q => 48 * q - 3 * q ** 2;
  assert.equal(bank.get('3.1048').rättSvar, Math.max(...flows.map(saving)));
  const sizes = [10, 16, 25, 50];
  const cost = n => 2 + n / 8 + 50 / n;
  assert.deepEqual(sizes.filter(n => cost(n) === Math.min(...sizes.map(cost))), [16, 25]);
  assert.match(bank.get('3.1076').s, /Både 16 och 25/);

  const price = bank.get('3.1085');
  for (const cents of [1899, 1900, 2000, 2100, 2101]) {
    const profits = Array.from({ length: 101 }, (_, n) => 100 * (120 * n - n * n) - cents * n);
    assert.equal(profits[50] === Math.max(...profits), cents >= 1900 && cents <= 2100);
  }
  assert.match(price.s, /19 kr till och med 21 kr/);

  const digital = bank.get('3.1088');
  const h = 3 / 10000;
  let volume = 0;
  for (let i = 0; i < 10000; i++) {
    const t = (i + 0.5) * h;
    volume += h * (6 + 4 * Math.exp(-t * t));
  }
  assert.equal(digital.rättSvar, Number((30 - volume).toFixed(1)));
  assert.ok(digital.geogebra && digital.miniräknare);
});

test('De fyra tidigare likadana integralkorten prövar fyra skilda uppgifter', () => {
  const tasks = ['3.948', '3.967', '3.1030', '3.1097'].map(id => bank.get(id));
  assert.equal(new Set(tasks.map(task => task.t)).size, tasks.length);
  assert.equal(tasks[0].rättSvar, 72);
  assert.match(tasks[1].t, /<svg/);
  assert.equal(tasks[1].rättSvar, 2 * 4 / 2 + 2 * 4);
  assert.equal(tasks[2].rättSvar, (6 + 2) / 2);
  assert.equal(tasks[3].rättSvar ** 3, 27);
});
