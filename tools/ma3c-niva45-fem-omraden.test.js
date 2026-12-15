'use strict';

const {test} = require('node:test');
const assert = require('node:assert/strict');
const path = require('node:path');
const fs = require('node:fs');
const vm = require('node:vm');
const context = {window: {}};
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../uppgiftermato1.js'), 'utf8'), context);
const bank = context.window.BANKMATO1;
function svar(id) {
  const kort = bank.filter(t => t.id === id);
  assert.equal(kort.length, 1, id);
  const [t] = kort;
  assert.ok(t.kurs.includes('1c') && t.spel && t.självrättning, id);
  assert.ok([4, 5].includes(t.traningsniva), id);
  assert.ok(!t.geogebra || t.miniräknare, id);
  assert.match(t.s, /class="facit-svar"/, id);
  return t.rättSvar;
}

test('Primitiva funktioner, tangent och tre skilda nollställen', () => {
  const bas = x => x ** 3 - 4 * x;
  assert.equal(svar('3.1593'), (6 - bas(1)) - (5 - bas(-1)));
  const b = svar('3.1594');
  for (const a of [-5, 0, 7]) {
    const F = x => x ** 3 + a * x * x / 2 + b * x;
    assert.equal(F(3), F(-3));
  }
  assert.equal(2 ** 3 - 3 * 2 + svar('3.1595'), 9 * 2 - 4);
  const heltal = Array.from({length: 41}, (_, i) => i - 20);
  const H = x => x ** 3 - 12 * x;
  assert.equal(svar('3.1596'), heltal.filter(c => H(-2) + c > 0 && H(2) + c < 0).length);
});

test('Derivatans tecken, förändringar och gränsfall vid öppen ändpunkt', () => {
  const hojd = [1];
  const lutning = [2, 1, 0, -2, 0, 2, 4];
  for (let i = 1; i < lutning.length; i++) {
    hojd.push(hojd.at(-1) + (lutning[i - 1] + lutning[i]) / 2);
  }
  assert.equal(svar('3.1597'), hojd.slice(1).filter((y, i) => y === 2 || (y - 2) * (hojd[i] - 2) < 0).length);
  const inflode = t => 68 - 2 * (t - 3) ** 2;
  const timmar = Array.from({length: 8}, (_, i) => i);
  assert.equal(svar('3.1598'), timmar.filter(t => inflode(t) > inflode(t+1) && inflode(t + 0.5) > 36).length);
  const giltiga = [];
  for (let k = 1; k < 6; k++) {
    const rot = Math.sqrt(6 - k);
    if ([2 - rot, 2 + rot].filter(x => x > 0 && x < 5).length === 1) giltiga.push(k);
  }
  assert.equal(svar('3.1599'), Math.max(...giltiga));
});

test('Absolutbelopp, överlappande intervall och sammanfallande lösningar', () => {
  const mittpunkter = Array.from({length: 24}, (_, i) => i / 2 + 0.25);
  assert.equal(svar('1.1624'), mittpunkter.filter(x => Math.abs(x-6) <= 5 && Math.abs(x-4) >= 1.5).length / 2);
  const heltal = Array.from({length: 41}, (_, i) => i - 20);
  assert.deepEqual(heltal.filter(x => Math.abs(Math.abs(x - 2) - 3) === svar('1.1625')), [-4, 2, 8]);
  const avstand = heltal.map(x => Math.abs(x-1) + Math.abs(x-5)).sort((a,b) => a-b);
  assert.equal(svar('1.1626'), avstand[7]);
});

test('Nollställen och två olika sätt att få en gemensam eller dubbel rot', () => {
  assert.deepEqual([...svar('1.1627')].sort((a,b) => a-b), [-1, 3]);
  const parametrar = [...svar('1.1628')].sort((a,b) => a-b);
  assert.deepEqual(parametrar, [-(2 ** 2 + 9) / 2, -2 * Math.sqrt(9), 2 * Math.sqrt(9)]);
  for (const a of parametrar) {
    const d = Math.sqrt(a * a - 36);
    assert.equal(new Set([2, (-a + d) / 2, (-a - d) / 2]).size, 2);
  }
});

test('Geometrisk area och integral har olika teckenbidrag', () => {
  const under = svar('3.1600');
  assert.equal((17 - under) - under + 2 * 6, 15);
  const a = svar('3.1601');
  assert.ok(a > 2);
  assert.equal(a * a / 2 - 2 * a, 3 / 5 * (2 + (a - 2) ** 2 / 2));
});

test('Det inre och yttre absolutbeloppet visas i samma matematikuttryck', () => {
  const kort = bank.find(q => q.id === '1.1625');
  assert.match(kort.t, /\\lvert[^<]*\|x-2\|-3[^<]*\\rvert=a/);
});
