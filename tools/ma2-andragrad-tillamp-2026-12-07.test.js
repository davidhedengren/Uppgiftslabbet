// Ma2 andragradsfunktioner_tillampningar, påfyllnad 2026-12-07. Logg: agent/MA2_ANDRAGRAD_TILLAMP_2026-12-07.md
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const vm = require('vm');

const c = {window: {}};
vm.runInNewContext(fs.readFileSync('uppgifterma2.js', 'utf8'), c);
const bank = c.window.BANKMA2;
const nya = bank.filter((q) => q.tillagd === 'ma2 andragrad tillämpningar 2026-12-07');
const id = (x) => nya.find((q) => q.id === x);

test('29 kort i området, nivå 1/2/3 = 10/12/7, tre delmoment', () => {
  assert.strictEqual(nya.length, 29);
  assert.ok(nya.every((q) => q.omr === 'andragradsfunktioner_tillampningar' && q.kap === 2));
  const niv = [1, 2, 3].map((n) => nya.filter((q) => q.traningsniva === n).length);
  assert.strictEqual(JSON.stringify(niv), JSON.stringify([10, 12, 7]));
  const fam = ['Rörelse- och höjdmodeller', 'Optimering', 'Olikheter och intervall'].map((f) => nya.filter((q) => q.familj === f).length);
  assert.strictEqual(JSON.stringify(fam), JSON.stringify([13, 9, 7]));
});

test('facit och svar stämmer (stickprov räknat om)', () => {
  const h = (t) => -5 * t * t + 10 * t;
  assert.strictEqual(id('2.1262').rättSvar, h(0.5));
  assert.strictEqual(id('2.1270').rättSvar, -5 * 9 + 30 * 3);
  const x2 = 4.5 + Math.sqrt(4.5 ** 2 - 10.5);
  assert.ok(Math.abs(id('2.1274').rättSvar - x2) < 0.05);
  assert.strictEqual(id('2.1281').rättSvar, 30 + (-30 + 40) / 2);
  assert.strictEqual(JSON.stringify(id('2.1282').rättSvar), '[10,200]');
  assert.strictEqual(JSON.stringify(id('2.1287').rättSvar), '[4,12]');
  assert.ok(Math.abs(id('2.1290').rättSvar - 2 * Math.sqrt(500)) < 0.05);
  for (const q of nya) {
    assert.match(q.s, /facit-svar/, q.id);
    assert.match(q.s, /facit-rubrik">[^<]*\\\(/, q.id);
  }
});

test('regler: inga förbjudna ord, pq-formeln aldrig abc, figurer har etikett', () => {
  for (const q of nya) {
    const txt = q.t.replace(/<svg[\s\S]*?<\/svg>/g, '') + q.ledtrad;
    assert.ok(!/\b(alltså|ungefär|vågrät|lodrät|Avrunda)\b|Svara exakt|Använd GeoGebra/.test(txt), q.id);
    assert.ok(!/abc-formel|4ac/.test(q.s), q.id);
    if (q.t.includes('<svg')) assert.match(q.t, /aria-label="/, q.id);
  }
});
