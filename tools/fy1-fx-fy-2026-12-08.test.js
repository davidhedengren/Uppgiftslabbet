'use strict';
// Användarbeslut 2026-12-08: komposanter vid lutande plan och liknande heter F_x och F_y (R_x och R_y för resultanten).
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../uppgifter.js'), 'utf8'), c);
const BANK = c.window.BANK;
const strs = (o, ut = []) => {
  if (typeof o === 'string') ut.push(o);
  else if (o && typeof o === 'object') Object.values(o).forEach((v) => strs(v, ut));
  return ut;
};

test('Fy1 har inga F_∥, F_⊥, R_∥ eller R_⊥ kvar', () => {
  const fel = BANK.filter((t) => strs(t).some((s) => /[FR]_\{?g?\\(?:parallel|perp)/.test(s))).map((t) => t.id);
  assert.deepEqual([...fel], []);
});

test('Lutande plan och normalkraft använder F_x, F_y och F_{gy}', () => {
  const q = (id) => BANK.find((t) => t.id === id);
  assert.match(q('4.59').s, /Tyngdkraftens komposant längs planet: \\\(F_x=mg\\sin\\alpha\\\)/);
  assert.match(q('4.1451').s, /F_y=mg\\cos\\alpha/);
  assert.match(q('4.1365').s, /N=F_\{gy\}\+F_y/);
  assert.match(q('4.233').s, /F_x=F\\cos\\alpha/);
  assert.match(q('3.366').s, /R\^2=R_x\^2\+R_y\^2/);
});

test('Byggskripten skriver den nya beteckningen', () => {
  for (const fil of ['mangd_2026_12_04/fy1_lutande_plan.py', 'bygg-fy1-fjadrar-lutande-2026-12-04.py', 'bygg-fy1-n3-normalkraft-2026-12-06.py']) {
    const s = fs.readFileSync(path.join(__dirname, fil), 'utf8');
    assert.doesNotMatch(s, /[FR]_\{?g?\\+(?:parallel|perp)/, fil);
  }
});
