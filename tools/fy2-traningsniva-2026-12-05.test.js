'use strict';
// Fy2: uttrycklig träningsnivå på alla kort som visas i Kunskapsgymmet
// (agent/FY2_TRANINGSNIVA_2026-12-05.md).
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

const c = { window: {} };
vm.runInNewContext(fs.readFileSync('uppgifter2.js', 'utf8'), c);
const BANK = c.window.BANK2;
const q = (id) => BANK.find((x) => x.id === id);
const visas = Array.from(BANK).filter((x) => x.spel !== false);

test('alla Fy2-uppgifter som visas i Kunskapsgymmet har träningsnivå 1–5', () => {
  const saknar = visas.filter((x) => ![1, 2, 3, 4, 5].includes(x.traningsniva)).map((x) => x.id);
  assert.deepEqual(saknar, []);
});

// Delkort utan egen nivå ärver huvuduppgiftens nivå i Kunskapsgymmet
// (del?.traningsniva ?? t.traningsniva). De uppgifter som fick nivå 2026-12-05 har nivå på varje delkort.
test('delkort som fick nivå 2026-12-05 har egen nivå, och huvudnivån är den högsta', () => {
  for (const id of ['1.1', '3.2', '4.31', '4.49', '3.18', '1.34']) {
    const x = q(id);
    assert.equal(x.traningsniva, Math.max(...x.spelDelar.map((p) => p.traningsniva)), id);
  }
});

test('stickprov av bedömningarna 2026-12-05', () => {
  const del = (id, e) => q(id).spelDelar.find((p) => p.etikett === e).traningsniva;
  assert.equal(q('3.133').traningsniva, 1); // e = Blv direkt
  assert.equal(q('3.91').traningsniva, 5); // gränsfart vid fall ut ur fält
  assert.equal(del('4.49', 'a'), 1); // t = L/v
  assert.equal(del('4.49', 'd'), 4);
  assert.equal(del('4.17', 'b'), 2);
  assert.equal(del('1.34', 'b'), 4); // tidigare satt nivå står kvar
  assert.equal(q('2.45').traningsniva, 5);
});
