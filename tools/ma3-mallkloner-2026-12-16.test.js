// Ma3c mallkloner (2026-12-16, användarbeslut): fem tangentkloner och sex gränsvärdeskort borta, 1.1073 figur,
// 1.1075 sammanhang, 1.103 med a)–c). Bygg: tools/bygg-ma3-mallkloner-2026-12-16.py. Logg: agent/SPRAK_TOPPKLASS_2026-12-16.md.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const vm = require('vm');
const path = require('path');

const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const bank = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const Q = (id) => bank.find((q) => q.id === id);
const BORT = ['1.1071', '1.1072', '1.1074', '1.1076', '1.1077', '1.106', '1.109', '1.112', '1.115', '3.03', '1.488'];

test('borttagna kloner finns inte och id:n återanvänds inte', () => {
  for (const id of BORT) assert.equal(Q(id), undefined, id);
  const ids = bank.map((q) => q.id);
  assert.equal(new Set(ids).size, ids.length);
});

test('kvarvarande original står kvar', () => {
  for (const id of ['1.1070', '1.29', '1.09', '1.44', '1.136']) assert.ok(Q(id), id);
  assert.deepEqual(Q('1.1070').rättSvar, [6, 6.1, 'h+6', 6]);
});

test('1.1073: sekanter och tangent avläses i figuren', () => {
  const q = Q('1.1073');
  assert.equal(q.omr, 'tangent_sekant');
  assert.match(q.t, /<svg/);
  assert.deepEqual(q.rättSvar, [1, 1.5, 1]);
  const f = (x) => 0.25 * x * x + 1;
  assert.equal((f(4) - f(0)) / 4, 1);
  assert.equal((f(4) - f(2)) / 2, 1.5);
  assert.equal(q.spelDelar.length, 3);
  for (const d of q.spelDelar) assert.ok(d.s.includes('facit-svar') && d.ledtrad.length > 20);
});

test('1.1075: Linas medelhastighet och hastighet', () => {
  const q = Q('1.1075');
  const s = (t) => t * t + 2 * t;
  assert.deepEqual(q.rättSvar, [6, 10.1, 'h+10', 10]);
  assert.ok(Math.abs((s(4) - s(0)) / 4 - 6) < 1e-12);
  assert.ok(Math.abs((s(4.1) - s(4)) / 0.1 - 10.1) < 1e-9);
  assert.deepEqual(q.svarEnhet, ['m/s', 'm/s', null, 'm/s']);
  assert.match(q.t, /Lina cyklar/);
  assert.doesNotMatch(q.ledtrad, /alltså/);
});

test('1.103: tre gränsvärden med direkt insättning', () => {
  const q = Q('1.103');
  assert.deepEqual(q.rättSvar, [2, -6, 8]);
  assert.equal(q.traningsniva, 1);
  assert.equal(q.niva, 'E');
  assert.deepEqual(q.spelDelar.map((d) => d.etikett), ['a', 'b', 'c']);
});
