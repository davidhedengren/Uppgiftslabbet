'use strict';
// Mängdträning i tunna områden 2026-12-04 (agent/MANGDTRANING_OMRADEN_2026-12-04.md).
// Svaren räknas om oberoende av byggskriptet tools/bygg-mangdtraning-2026-12-04.py.
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

function bank(fil, namn) {
  const c = { window: {} };
  vm.runInNewContext(fs.readFileSync(fil, 'utf8'), c);
  return c.window[namn];
}
const rad = (v) => (v * Math.PI) / 180;
const deg = (x) => (x * 180) / Math.PI;
const near = (a, b, t, m) => assert.ok(Math.abs(a - b) <= t, `${m}: ${a} != ${b}`);

// Antal trianglar när A, b = AC och a = BC är givna (A spetsig).
function antal(A, b, a) {
  const h = b * Math.sin(rad(A));
  if (a < h - 1e-9) return 0;
  if (Math.abs(a - h) < 1e-9 || a >= b) return 1;
  return 2;
}

const MATO1 = bank('uppgiftermato1.js', 'BANKMATO1');
const q1 = (id) => MATO1.find((x) => x.id === id);

test('Ma3c sinussatsen_tva_fall: 4.611–4.618 finns med rätt område, nivå och markering', () => {
  for (let n = 611; n <= 618; n++) {
    const q = q1(`4.${n}`);
    assert.ok(q, `4.${n}`);
    assert.equal(q.omr, 'sinussatsen_tva_fall');
    assert.equal(q.tillagd, 'mängdträning 2026-12-04');
    assert.ok([1, 2].includes(q.traningsniva), q.id);
    assert.ok(q.ledtrad && q.s.includes('facit-steglista'), q.id);
    for (const k of ['t', 's', 'ledtrad']) {
      assert.ok(!q[k].includes('<p></p>'), `${q.id} ${k}`);
      // Råa < och > i matematik bryter HTML (t.ex. "h<a<b" blir en <a>-tagg).
      for (const m of q[k].matchAll(/\\\((.+?)\\\)|\\\[(.+?)\\\]/g)) assert.ok(!/[<>]/.test(m[0]), `${q.id} ${k} ${m[0]}`);
    }
  }
});

test('Ma3c sinussatsen_tva_fall: svaren stämmer', () => {
  assert.equal(q1('4.611').rättSvar, 180 - 58);
  assert.equal(q1('4.612').rättSvar, 12 * Math.sin(rad(30)) > 5.999 ? 6 : NaN);
  assert.equal(q1('4.613').rättSvar, antal(35, 8, 6));
  assert.equal(q1('4.614').rättSvar, antal(40, 5, 3));
  const B = deg(Math.asin((6.2 * Math.sin(rad(48))) / 11));
  near(q1('4.615').rättSvar, Math.round(B * 10) / 10, 1e-9, '4.615');
  assert.ok(48 + 180 - B > 180, 'den trubbiga vinkeln får inte plats');
  assert.deepEqual([...q1('4.616').rättSvar].sort((a, b) => a - b), [180 - 35 - 110, 180 - 35 - 70]);
  near(q1('4.617').rättSvar, Math.round(9 * Math.sin(rad(42)) * 10) / 10, 1e-9, '4.617');
  const ratt = q1('4.618').alternativ.filter((a) => a.ratt);
  assert.equal(ratt.length, 1);
  assert.match(ratt[0].txt, /30\^\\circ.*10.*7/);
  assert.equal(q1('4.618').rättSvar, ratt[0].txt);
  assert.equal(antal(30, 10, 7), 2);
  for (const a of q1('4.618').alternativ) assert.ok(a.kommentar, a.txt);
});

test('Ma3c sinussatsen_tva_fall: miniräknare bara där sinusvärdet inte är exakt', () => {
  for (const id of ['4.611', '4.612', '4.616']) assert.equal(q1(id).miniräknare, false, id);
  for (const id of ['4.613', '4.614', '4.615', '4.617']) assert.equal(q1(id).miniräknare, true, id);
});
