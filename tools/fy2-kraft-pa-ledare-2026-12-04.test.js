'use strict';

const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const context = { window: {} };
for (const name of ['struktur2.js', 'uppgifter2.js']) {
  vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', name), 'utf8'), context);
}
const bank = context.window.BANK2;
const get = id => bank.find(q => q.id === '3.' + id);
const rad = degrees => degrees * Math.PI / 180;

test('Området behåller sin nyckel och de nya uppgifterna kan väljas i kapitel 3', () => {
  assert.equal(context.window.OMR2[3].magnetism, 'Kraft på ledare i magnetfält');
  for (let id = 568; id <= 584; id++) {
    const matches = bank.filter(q => q.id === '3.' + id);
    assert.equal(matches.length, 1, String(id));
    const [q] = matches;
    assert.equal(q.kap, 3);
    assert.equal(q.omr, id <= 581 ? 'magnetism' : 'orsted');
    assert.ok(q.spel && q.självrättning && q.miniräknare);
    assert.equal(q.geogebra, false);
    assert.ok(q.ledtrad && q.s.includes('facit-svar'));
  }
});

test('Talvärden, enheter och avrundade svar stämmer för kraft, mätserier och vektorsummor', () => {
  const cases = [
    [575, 1.02e-3 * 9.82 / (.032 * .080), 3.9, 'A'],
    [576, (.538 - .462) * 1000 / (2 * 3.8 * .10), 100, 'mT'],
    [577, (44 - 8) / (3 * .15), 80, 'mT'],
    [578, 350 * 2.6 * .12 * Math.sin(rad(65)), 99, 'mN'],
    [584, Math.hypot(30, 15), 34, 'mT'],
  ];
  for (const [id, exact, rounded, unit] of cases) {
    const q = get(id);
    assert.ok(Math.abs(q.rättSvar - exact) < 1e-8, String(id));
    assert.ok(Math.abs(q.rättSvar - rounded) <= q.tolerans, String(id));
    assert.equal(q.svarEnhet, unit);
  }
  const both = get(571);
  assert.deepEqual(Array.from(both.svarEnhet), ['mN', 'A']);
  for (const [i, expected] of [38 * 3.4 * .095, 21 / (38 * .095)].entries()) {
    assert.ok(Math.abs(both.rättSvar[i] - expected) < 1e-9);
  }
  assert.equal(both.spelDelar.length, 2);
  assert.ok(both.spelIntro.includes('<svg') && both.spelIntro.includes('38 mT'));
});

test('Riktnings- och jämförelsefrågorna har ett korrekt, synligt svarsalternativ', () => {
  const correct = new Map([
    [568, 'A uppåt, B snett nedåt åt höger'], [569, 'A åt höger, B nedåt'],
    [570, 'Lodrätt uppåt'], [572, '59 mN åt väster'], [573, '0,10 mN uppåt'],
    [574, 'Kraften på PQ går ut ur papperet och kraften på RS in i papperet. Nettokraften är noll.'],
    [579, '6,0 mN uppåt'], [580, 'Den ökar med 2,0 g'], [581, '140°'],
    [582, 'A snett uppåt åt vänster, B åt höger, C nedåt'], [583, '15 mT snett uppåt åt vänster'],
  ]);
  assert.equal(Math.round(52e-3 * 12 * 100 * Math.sin(rad(71))), 59);
  assert.equal((1.7 * 2 * .03).toFixed(2), '0.10');
  assert.equal(Math.round(3 * (30 * .12 - 20 * .08)), 6);
  for (const [id, expected] of correct) {
    const q = get(id);
    assert.deepEqual(Array.from(q.alternativ.filter(o => o.ratt), o => o.txt), [expected]);
    assert.ok(q.visaAlternativ && q.alternativ.filter(o => !o.ratt).every(o => o.kommentar));
  }
});
