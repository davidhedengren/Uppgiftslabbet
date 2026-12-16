'use strict';
/* Ma1 2.716: ingen ”Rita av tabellen” när eleven skriver i tabellen (finslipning 2026-12-16, punkt 2,
 * tools/bygg-ma1-2-716-tabelltext-2026-12-16.py). Tabell, graf och rättning är oförändrade.
 *   node --test tools/ma1-2-716-tabelltext-2026-12-16.test.js */
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const ctx = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '..', 'uppgifterma1.js'), 'utf8'), ctx);
const q = ctx.window.BANKMA1.find((x) => x.id === '2.716');

test('2.716 ber eleven fylla i tabellen, inte rita av den', () => {
  assert.ok(q.t.startsWith('<p>Grafen och värdetabellen hör till samma funktion. Fyll i de tal som saknas i tabellen.</p>'));
  assert.doesNotMatch(q.t, /Rita av/);
  assert.equal((q.t.match(/<td>\?<\/td>/g) || []).length, 5);
  assert.match(q.t, /<svg/);
});
