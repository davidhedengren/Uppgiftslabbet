'use strict';
// Kvalitetslyftet fas 5 i Ma1a (2026-12-16). Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md.
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const c = {window: {}};
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../uppgifterma1.js'), 'utf8'), c);
const bank = JSON.parse(JSON.stringify(c.window.BANKMA1));
const id = x => bank.find(q => q.id === x);
const text = h => String(h || '').replace(/<[^>]+>/g, ' ').replace(/\u00a0/g, ' ').replace(/\s+/g, ' ');
const nara = (a, b) => assert.ok(Math.abs(a - b) < 1e-9, `${a} != ${b}`);

test('procent: provvarianterna av uppgift 22 och 24 frågar efter något annat än originalet', () => {
  nara(id('3.548').rättSvar, 28000 * 0.77);
  assert.equal(id('3.548').svarEnhet, 'kr');
  nara(id('3.549').rättSvar, 24000 / 0.75);
  nara(id('3.551').rättSvar, 0.3 * 20000 / 80000 * 100);
  assert.equal(id('3.551').svarEnhet, '%');
  nara(id('3.552').rättSvar, (65000 - 62000) / 0.2);
  // Originalet (variant 0) är lärarens provuppgift och står kvar.
  assert.match(text(id('3.547').t), /Hur många procent/);
  assert.match(text(id('3.550').t), /arbetskostnad/);
  for (const x of ['3.548', '3.549', '3.551', '3.552']) {
    const q = id(x);
    assert.match(q.s, /facit-steglista/, x);
    assert.match(text(q.s), /Svar:/, x);
    assert.ok(text(q.ledtrad).length > 30, x);
  }
});

test('procent: enkla prisuppgifter har egna sammanhang och oförändrade svar', () => {
  const svar = {'3.79': 2040, '3.445': 460, '3.446': 220, '3.447': 15, '3.69': 15, '3.449': 25, '3.450': 25,
    '3.235': 8, '3.236': 13, '3.237': 25, '3.239': 20};
  for (const [x, v] of Object.entries(svar)) nara(Number(id(x).rättSvar), v);
  const sammanhang = {'3.79': /diskmaskin/, '3.445': /gymkort/, '3.446': /hörlurar/, '3.447': /skor/,
    '3.69': /jeans/, '3.449': /skolkör/, '3.450': /innebandylag/, '3.235': /cyklar/, '3.236': /fast telefon/,
    '3.237': /ekologiska/, '3.239': /dieselmotor/};
  for (const [x, r] of Object.entries(sammanhang)) assert.match(text(id(x).t), r, x);
  // Två jackor i rad och ”Ett antal ökar” är borta ur området.
  const omr = bank.filter(q => q.omr === 'procent');
  assert.equal(omr.filter(q => /En jacka kostar/.test(text(q.t))).length, 1);
  assert.equal(omr.some(q => /^\s*(Ett antal|En andel|Andelen) (ökar|minskar|sjunker)/.test(text(q.t))), false);
});

test('procent: den allmänna procentledtråden är ersatt av ledtrådar för just uppgiften', () => {
  for (const x of ['3.445', '3.446', '3.447', '3.449', '3.450'])
    assert.doesNotMatch(text(id(x).ledtrad), /Procent betyder hundradelar/, x);
});
