// Felrapporter 2026-12-08 08:35. Logg: agent/FELRAPPORTER_2026-12-08_0835.md
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const vm = require('vm');

const c = {window: {}};
vm.runInNewContext(fs.readFileSync('uppgifter.js', 'utf8'), c);
const q = c.window.BANK.find((u) => u.id === '8.72');
const [, b, cc] = q.spelDelar;

test('Fy1 8.72: b och c säger vilket avstånd som gäller', () => {
  for (const d of [b, cc]) {
    assert.match(d.fraga, /^Vid avståndet 3,0 cm är kraften 5,4·10⁻⁴ N\./);
    assert.strictEqual(d.t, q.spelIntro + '<p>' + d.fraga + '</p>');
    assert.doesNotMatch(d.t, /5,394|ändras inte/);
  }
  assert.match(b.fraga, /avståndet 6,0 cm/);
  assert.match(cc.fraga, /\+12 nC och \+18 nC\. Avståndet är fortfarande 3,0 cm/);
  assert.match(q.t, /<p>c\) Avståndet är 3,0 cm igen\./);
});

test('Fy1 8.72: svaren är oförändrade och räknas lika från formeln och från a-svaret', () => {
  const k = 8.99e9, F = (q1, q2, r) => k * q1 * q2 / r ** 2;
  const a = F(6e-9, 9e-9, 0.03);
  assert.ok(Math.abs(q.rättSvar[0] - a) < 1e-12);
  for (const [d, v] of [[b, F(6e-9, 9e-9, 0.06)], [b, 5.4e-4 / 4], [cc, F(12e-9, 18e-9, 0.03)], [cc, 4 * 5.4e-4],
    [cc, 9.0e9 * 12e-9 * 18e-9 / 0.03 ** 2]]) {
    assert.ok(Math.abs(d.rättSvar - v) <= d.tolerans, `${d.etikett}: ${v}`);
  }
  // Med dubbla laddningar och 6,0 cm från del b blir kraften 5,4·10⁻⁴ N, vilket är fel i c.
  assert.ok(Math.abs(cc.rättSvar - F(12e-9, 18e-9, 0.06)) > cc.tolerans);
  assert.match(b.s, /\\frac\{5\{,\}4\\cdot10\^\{-4\}\}\{4\}(?:=|\\approx)1\{,\}35\\cdot10\^\{-4\}/);
  assert.match(cc.s, /F(?:_\{\\mathrm\{ny\}\})?(?:=4\\cdot5\{,\}4\\cdot10\^\{-4\}=|\\approx)2\{,\}16\\cdot10\^\{-3\}/);
});
