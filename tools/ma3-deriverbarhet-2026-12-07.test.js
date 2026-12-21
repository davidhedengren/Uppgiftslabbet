// Ma3 deriverbarhet, påfyllnad 2026-12-07. Logg: agent/MA3_DERIVERBARHET_2026-12-07.md
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const vm = require('vm');

const c = {window: {}};
vm.runInNewContext(fs.readFileSync('uppgiftermato1.js', 'utf8'), c);
const bank = c.window.BANKMATO1;
const nya = bank.filter((q) => q.tillagd === 'ma3 deriverbarhet 2026-12-07');
const id = (x) => nya.find((q) => q.id === x);

test('25 kort 3.1380–3.1404, nivå 1/2/3 = 8/11/6, två delmoment', () => {
  assert.strictEqual(nya.length, 25);
  assert.strictEqual(nya[0].id, '3.1380');
  assert.strictEqual(nya.at(-1).id, '3.1404');
  assert.ok(nya.every((q) => q.omr === 'deriverbarhet' && q.kap === 3));
  const niv = [1, 2, 3].map((n) => nya.filter((q) => q.traningsniva === n).length);
  assert.strictEqual(id('3.1383').traningsniva, 2);
  assert.strictEqual(JSON.stringify(niv), JSON.stringify([8, 11, 6]));
  const fam = ['Deriverbarhet', 'Deriverbarhet i grafer, tabeller och tillämpningar'].map((f) => nya.filter((q) => q.familj === f).length);
  assert.strictEqual(JSON.stringify(fam), JSON.stringify([11, 14]));
});

test('absolutbelopp bara i 1c (Ma3b saknar absolutbelopp)', () => {
  for (const q of nya) {
    const harAbs = /\|/.test(q.t.replace(/<svg[\s\S]*?<\/svg>/g, ''));
    assert.strictEqual(JSON.stringify(q.kurs), harAbs ? '["1c"]' : '["1b","1c"]', q.id);
  }
  assert.strictEqual(JSON.stringify(id('3.1403').rättSvar), '[0,4]');
});

test('svar stämmer (räknat om)', () => {
  // kontinuitet och lika lutning
  assert.strictEqual(3 * id('3.1391').rättSvar, 3 ** 2 - 3);
  assert.strictEqual(id('3.1392').rättSvar * 3 - 9, 3 ** 2);
  assert.strictEqual(0.5 * 2 ** 2, 2 * 2 + id('3.1397').rättSvar);
  const [a, b] = id('3.1399').rättSvar;
  assert.strictEqual(2 * 2 + a, 3);
  assert.strictEqual(4 + 2 * a, 6 + b);
  assert.ok(Math.abs(0.1 * 25 - (5 + id('3.1402').rättSvar)) < 1e-12);
  assert.strictEqual(id('3.1401').rättSvar, 4 + 3 * 3);
  assert.strictEqual(JSON.stringify(id('3.1394').rättSvar), '[12,6]');
  assert.strictEqual(JSON.stringify(id('3.1396').rättSvar), '[2,-1]');
});

test('regler: facitmall, inga förbjudna ord, figurer har etikett', () => {
  for (const q of nya) {
    assert.match(q.s, /facit-svar/, q.id);
    assert.match(q.s, /facit-rubrik">[^<]*\\\(/, q.id);
    const txt = q.t.replace(/<svg[\s\S]*?<\/svg>/g, '') + q.ledtrad;
    assert.ok(!/\b(alltså|ungefär|vågrät|lodrät|Avrunda)\b|Svara exakt|Använd GeoGebra/.test(txt), q.id);
    if (q.t.includes('<svg')) assert.match(q.t, /aria-label="/, q.id);
  }
});
