'use strict';
/*
 * Kvalitetslyftet fas 5 (2026-12-17): svarsrad i alla Ma3c-facit, plus innehållsfel som hittades på vägen.
 * Bygg: tools/mato1-svarsrader-2026-12-17.py. Logg: agent/MA3C_SVARSRADER_2026-12-17.md.
 */
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const BANK = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const Q = Object.fromEntries(BANK.map((q) => [q.id, q]));
const ren = (s) => String(s || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
const svar = (id) => ren((Q[id].s.match(/<p class="facit-svar">[\s\S]*?<\/p>/g) || []).join(' '));

test('varje Ma3c-facit har en svarsrad', () => {
  const utan = BANK.filter((q) => q.s && !/class="facit-svar"/.test(q.s)).map((q) => q.id);
  assert.deepEqual(utan, []);
});

test('svarsraden står sist i facit eller sist i varje del', () => {
  for (const q of BANK) {
    if (!q.s) continue;
    const delar = q.s.split('<div class="facit-del">').slice(1);
    if (delar.length && delar.every((d) => /class="facit-svar"/.test(d))) {
      for (const d of delar) assert.match(d, /<p class="facit-svar">[\s\S]*?<\/p><\/div><\/div>/, q.id);
    } else {
      assert.match(q.s, /<p class="facit-svar">[\s\S]*?<\/p>(<\/div>)+$/, q.id);
    }
  }
});

test('inga steg ligger lösa mellan två delar', () => {
  const los = BANK.filter((q) => /<\/ol><\/div><\/div><ol class="facit-steglista"/.test(q.s || '')).map((q) => q.id);
  assert.deepEqual(los, []);
});

test('bedömningsanvisningar och inbakade svar finns inte i facit', () => {
  for (const q of BANK) {
    assert.doesNotMatch(q.s || '', /Kommunikation \(1 [AC]-poäng\)/, q.id);
  }
  assert.doesNotMatch(Q['4.248'].s, /<li><p>Svar:/);
});

test('innehållsfel är rättade', () => {
  assert.match(svar('2.342'), /minsta värdet är \\\(-7/);
  assert.match(ren(Q['2.342'].s), /f\(-3\)=-27\+18\+2=-7/);
  assert.match(ren(Q['2.173'].t), /\(3,\\,8\)/);
  assert.doesNotMatch(ren(Q['2.173'].s), /oväntade/);
  assert.match(svar('2.173'), /a=1/);
  assert.match(ren(Q['2.235'].t), /lutning är 9/);
  assert.match(svar('2.235'), /y=9x-32/);
  assert.match(ren(Q['2.315'].s), /\\sqrt2/);
  assert.doesNotMatch(Q['2.329'].s + Q['2.330'].s + Q['2.331'].s, /\\approx/);
  assert.match(ren(Q['1.269'].t), /f\(x\)=0\{,\}5x\+2/);
  assert.doesNotMatch(Q['1.270'].s, /blå|röd/);
  assert.doesNotMatch(ren(Q['3.164'].t), /kör framåt/);
  assert.doesNotMatch(ren(Q['3.111'].t), /positiv respektive negativ riktning/);
  assert.match(Q['3.489'].s, /v_0/);
  assert.match(Q['3.494'].s, /\\frac\{40\\sqrt\{50\}\}\{3\}/);
  assert.equal(Q['3.51'].traningsniva, 3);
});

test('derivering term för term visar utvecklad form', () => {
  const vantat = { '2.286': '6x^2+8x', '2.289': '6x^5+12x^2', '2.292': '24x^3-3x^2+4x' };
  for (const [id, uttryck] of Object.entries(vantat)) {
    assert.ok(Q[id].s.includes(uttryck), id);
    assert.doesNotMatch(Q[id].s, /\\left\(/, id);
  }
});

test('koordinater med decimalkomma skrivs med semikolon', () => {
  for (const id of ['2.352', '2.355']) assert.doesNotMatch(Q[id].s, /\(\d+,\d+,-?\d+,\d+\)/, id);
});
