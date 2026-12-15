'use strict';
// Kvalitetsrapporten i Kunskapsgymmet 2026-12-15 (agent/KVALITETSRAPPORT_2026-12-15.md, tools/kvalitetsrapport-2026-12-15.py).
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

function bank(fil, namn) {
  const c = { window: {} };
  vm.runInNewContext(fs.readFileSync(fil, 'utf8'), c);
  return c.window[namn];
}
const FY1 = bank('uppgifter.js', 'BANK'), FY2 = bank('uppgifter2.js', 'BANK2');
const MATO1 = bank('uppgiftermato1.js', 'BANKMATO1'), MATO2 = bank('uppgiftermato2.js', 'BANKMATO2');
const MATF1 = bank('uppgiftermatf1.js', 'BANKMATF1');
const q = (b, id) => b.find((x) => x.id === id);

test('Fysik har alltid miniräknare (användarbeslut 2026-10-09)', () => {
  for (const [namn, b] of [['Fy1', FY1], ['Fy2', FY2]]) {
    const fel = b.filter((x) => x['miniräknare'] === false || (x.spelDelar || []).some((d) => d['miniräknare'] === false));
    assert.deepEqual([...fel.map((x) => x.id)], [], namn);
  }
  const bygg = fs.readFileSync('tools/bygg-mangdtraning-2026-12-04.py', 'utf8');
  assert.match(bygg, /raknare = True if m\.BANK in FYSIKBANKER/);
});

test('Fy2 3.638: vinkeln rättas med värdesiffror, inte med formatet grader', () => {
  const t = q(FY2, '3.638');
  assert.equal(t.svarFormat, 'numeriskt');
  assert.equal(t.svarVardesiffror, 2);
  assert.ok(Math.abs(t.rättSvar - (Math.atan(4.0e6 / 2.0e7) * 180) / Math.PI) < 1e-9);
});

test('Enheter som Kunskapsgymmets enhetsjämförelse läser', () => {
  for (const id of ['2.1424', '2.1440', '2.1680']) assert.equal(q(MATO1, id).svarEnhet, 'kr/år', id);
  assert.equal(q(MATO1, '1.1262').svarEnhet, 'tkr');
  for (const id of ['3.374', '4.693']) assert.equal(q(MATF1, id).svarEnhet, 'mg/(l·h)', id);
  for (const b of [MATO1, MATF1]) {
    const kvar = b.filter((x) => /^(kr per år|tusen kronor|mg\/l per timme)$/.test(String(x.svarEnhet)));
    assert.deepEqual([...kvar.map((x) => x.id)], []);
  }
});

test('Etiketter som en linje går igenom har vit kant', () => {
  const fall = [[FY2, '2.643', ['12 m']], [MATO1, '4.621', ['180°', '720°']], [MATO1, '3.1032', ['x = 2']],
    [MATO2, '1.725', ['90°', '360°']], [MATO2, '4.656', ['gräs']], [MATO2, '4.675', ['5i']],
    [MATO2, '4.677', ['−2i']], [MATO2, '4.697', ['2i']]];
  for (const [b, id, et] of fall) {
    for (const e of et) assert.ok(q(b, id).t.includes(`paint-order="stroke">${e}</text>`), `${id} ${e}`);
  }
});
