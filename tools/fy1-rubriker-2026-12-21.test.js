'use strict';
// Rubriker i facit för områdena i tools/fy1-rubriker-<område>-2026-12-21.txt (agent/FY1_RUBRIKER_2026-12-21.md).
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const { spawnSync } = require('node:child_process');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifter.js'), 'utf8'), c);
const filer = fs.readdirSync(__dirname).filter((f) => /^fy1-rubriker-.*-2026-12-21\.txt$/.test(f));
const ids = filer.flatMap((f) => [...fs.readFileSync(path.join(__dirname, f), 'utf8').matchAll(/^## (\S+)/gm)].map((m) => m[1]));
const kort = ids.map((id) => c.window.BANK.find((q) => q.id === id));

test('varje steg har en rubrik, och varje kort med räkning har minst en formel i en rubrik', () => {
  assert.ok(filer.length >= 1);
  const fel = [];
  for (const q of kort) {
    for (const s of [q.s, ...(q.spelDelar || []).map((d) => d.s)]) {
      const steg = (s.match(/<li>/g) || []).length;
      const rubriker = [...s.matchAll(/<li><p class="facit-rubrik">(.*?)<\/p>/g)].map((m) => m[1]);
      if (!steg || rubriker.length !== steg) fel.push(q.id + ' steg utan rubrik');
      if (/\\\[[^\]]*\d,\d/.test(s)) fel.push(q.id + ' decimalkomma utan klamrar');
    }
    const utanFormel = /\\\(/.test([...q.s.matchAll(/facit-rubrik">(.*?)<\/p>/g)].map((m) => m[1]).join(' '));
    if (!utanFormel && /facit-matte/.test(q.s)) fel.push(q.id + ' ingen formel i rubrik');
  }
  assert.deepEqual(fel, []);
});

test('likheterna i formelraderna stämmer', () => {
  const r = spawnSync('python', ['-X', 'utf8', path.join(__dirname, 'fy1-rubriker-rakna-2026-12-21.py')], { encoding: 'utf8' });
  assert.match(r.stdout, /likheter, 0 avviker/, r.stdout);
});

test('svar som räknas vidare från ett avrundat delsvar godtar även det oavrundade', () => {
  const q = (id) => c.window.BANK.find((x) => x.id === id);
  assert.ok(Math.abs(q('5.381').svarTabell[1][0] - 0.35 * (-3.1 - 5) / 0.055) < 1e-9);
  assert.ok(Math.abs(q('5.397').svarTabell[2][0] - (75 * 24 / (1 / 12) + 75 * 9.82)) < 1e-9);
  assert.equal(q('5.591').svarFormat[1], 'numeriskt');
  assert.equal(q('5.591').svarVardesiffror[1], 3);
});
