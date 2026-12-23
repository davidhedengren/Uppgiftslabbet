// Ma3c: raka nivå 1-kort i tangenter, primitiva och integralberakning (tools/mato1-niva1-grundfardigheter-2026-12-17.py).
// Användaren 2026-12-17 om gränsvärden: ”vi behöver några rakt på enkla” på nivå 1.
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), vm = require('vm'), path = require('path');
const c = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'), c);
const B = JSON.parse(JSON.stringify(c.window.BANKMATO1));
const Q = (id) => { const t = B.find((q) => q.id === id); assert.ok(t, id); return t; };
const TILL_1 = {
  tangenter: ['3.857', '3.1033', '2.83', '2.79', '2.11', '2.75', '2.59', '2.93', '2.774', '2.406'],
  primitiva: ['3.283', '3.126', '3.305', '3.307', '3.357', '3.745', '3.551', '3.727'],
  integralberakning: ['3.846', '3.764', '3.839', '3.847', '3.886', '3.942', '3.964', '3.286'],
};

test('raka grundkort ligger på nivå 1 med nivå 1-metadata', () => {
  for (const [omr, ids] of Object.entries(TILL_1)) for (const id of ids) {
    const q = Q(id);
    assert.equal(q.omr, omr, id); assert.equal(q.traningsniva, 1, id); assert.equal(q.niva, 'E', id);
    assert.equal(q.poang, '1/0/0', id); assert.equal(q.arbetsinsats, 1, id); assert.equal(q.geogebra, false, id);
  }
});

test('punkter med given tangentlutning ligger på nivå 2', () => {
  for (const id of ['2.27', '2.35']) { assert.equal(Q(id).traningsniva, 2, id); assert.equal(Q(id).arbetsinsats, 2, id); }
});

test('varje grundområde har minst tretton nivå 1-kort', () => {
  for (const omr of Object.keys(TILL_1)) assert.ok(B.filter((q) => q.omr === omr && q.traningsniva === 1).length >= 13, omr);
});

test('svaren är oförändrade', () => {
  const svar = { '3.857': 0, '3.1033': -6, '2.83': 'y=4x-4', '2.11': 'y=2x', '2.774': 4, '2.406': 2, '3.307': 'x^5-3x+C', '3.305': 'x^3-2x^2+x+C',
    '3.846': 63, '3.764': 18, '3.839': 45, '3.847': 200, '3.886': 63, '3.942': 16, '3.964': 81, '3.286': 14 };
  for (const [id, v] of Object.entries(svar)) assert.deepEqual(Q(id).rättSvar, v, id);
  assert.equal((6 ** 3 - 3 ** 3) / 3, Q('3.846').rättSvar); assert.equal(4 ** 3 - 1, Q('3.886').rättSvar); assert.equal(3 ** 4, Q('3.964').rättSvar);
});
