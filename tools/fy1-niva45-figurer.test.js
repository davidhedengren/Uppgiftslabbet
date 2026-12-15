'use strict';

const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const context = {window: {}};
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../uppgifter.js'), 'utf8'), context);
const bank = context.window.BANK;
const kort = id => bank.find(t => t.id === id);

test('Varje nytt fysikkort är spelbart med egen figur och svarsenhet', () => {
  const grupper = [
    ['vt_diagram', '3.954', '3.955', '3.956'],
    ['arbete', '5.886', '5.887', '5.888'],
    ['seriekoppling', '8.984', '8.985', '8.986'],
    ['falt', '8.987', '8.988', '8.989']
  ];
  const figurer = new Set();
  for (const [omr, ...ids] of grupper) {
    assert.deepEqual(new Set(ids.map(id => kort(id).traningsniva)), new Set([4,5]));
    for (const id of ids) {
      const t = kort(id);
      assert.equal(t.omr, omr, id);
      assert.ok(t.spel && t.självrättning && t.miniräknare && t.svarEnhet, id);
      assert.match(t.s, /facit-svar/, id);
      const bild = t.t.match(/<svg[\s\S]+?<\/svg>/)[0];
      assert.match(bild, /aria-label="[^"]+"/, id);
      assert.equal(fs.readFileSync(path.join(__dirname, '../agent/fy1-niva45', id + '.svg'), 'utf8').trim(), bild, id);
      assert.equal(t.geogebra, omr === 'vt_diagram' || id === '5.886', id);
      figurer.add(bild);
    }
  }
  assert.equal(figurer.size, 12);
});

test('Ledarnas spänningsfall, de två effektgränserna och båda voltmeterutslagen', () => {
  const ledare = kort('8.984').rättSvar;
  assert.equal(24 * 9 / (9 + 2 * ledare), 18);
  const strom = kort('8.985').rättSvar / (100 + 400);
  assert.ok(strom ** 2 * 100 < .25);
  assert.equal(strom ** 2 * 400, .64);
  const U = kort('8.986').rättSvar;
  assert.equal(120 * 6 / (U - 6), 360 * 3 / (U - 3));
});

test('Fältstyrka, kraftjämvikt, laddningens tecken och avståndet till nollfältet', () => {
  const g = 9.82;
  assert.ok(Math.abs((g - kort('8.987').rättSvar) / g - 12 / 18) < 1e-10);
  const q = kort('8.988').rättSvar * 1e-9;
  assert.ok(q < 0);
  assert.ok(Math.abs(Math.atan(-q * 30000 / (.00020 * g)) * 180 / Math.PI - 37) < 1e-9);
  const x = kort('8.989').rättSvar;
  assert.ok(x > 0);
  assert.equal(4 / x ** 2, 9 / (x + 20) ** 2);
});
