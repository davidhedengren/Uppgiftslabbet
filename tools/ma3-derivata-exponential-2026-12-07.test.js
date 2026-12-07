// Ma3 derivata_exponential, påfyllnad 2026-12-07. Logg: agent/MA3_DERIVATA_EXPONENTIAL_2026-12-07.md
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const vm = require('vm');

const c = {window: {}};
vm.runInNewContext(fs.readFileSync('uppgiftermato1.js', 'utf8'), c);
const bank = c.window.BANKMATO1;
const nya = bank.filter((q) => q.tillagd === 'ma3 derivata exponential 2026-12-07');
const id = (x) => nya.find((q) => q.id === x);

test('28 kort 2.1318–2.1345, nivå 1/2/3 = 12/11/5, två delmoment', () => {
  assert.strictEqual(nya.length, 28);
  assert.strictEqual(nya[0].id, '2.1318');
  assert.strictEqual(nya.at(-1).id, '2.1345');
  assert.ok(nya.every((q) => q.omr === 'derivata_exponential' && q.kap === 2 && JSON.stringify(q.kurs) === '["1b","1c"]'));
  const niv = [1, 2, 3].map((n) => nya.filter((q) => q.traningsniva === n).length);
  assert.strictEqual(JSON.stringify(niv), JSON.stringify([12, 11, 5]));
  const fam = ['Derivatan är proportionell mot funktionsvärdet', 'Proportionalitet i grafer och tabeller']
    .map((f) => nya.filter((q) => q.familj === f).length);
  assert.strictEqual(JSON.stringify(fam), JSON.stringify([18, 10]));
});

test('svar stämmer (räknat om)', () => {
  assert.strictEqual(id('2.1320').rättSvar, 0.3 * 500);
  assert.ok(Math.abs(id('2.1332').rättSvar - 7.2 * Math.log(1.2)) < 0.01);
  const d3 = (2 ** 3.001 - 8) / 0.001;
  assert.ok(Math.abs(id('2.1337').rättSvar[0] - d3) < 0.001 && Math.abs(id('2.1337').rättSvar[1] - d3 / 8) < 0.001);
  assert.ok(Math.abs(id('2.1338').rättSvar - 125 * Math.log(5)) < 0.3);
  assert.strictEqual(JSON.stringify(id('2.1339').rättSvar), '[2.4,30]');
  assert.ok(Math.abs(id('2.1342').rättSvar - 1600 * Math.log(2)) < 10);
  assert.strictEqual(id('2.1344').rättSvar, 3 - 4 / (0.5 * 4));
});

test('regler: facitmall, inga förbjudna ord, inget ln, figurer har etikett', () => {
  for (const q of nya) {
    assert.match(q.s, /facit-svar/, q.id);
    assert.match(q.s, /facit-rubrik">[^<]*\\\(/, q.id);
    const txt = q.t.replace(/<svg[\s\S]*?<\/svg>/g, '') + q.ledtrad;
    assert.ok(!/\b(alltså|ungefär|vågrät|lodrät|Avrunda)\b|Svara exakt|Använd GeoGebra/.test(txt), q.id);
    assert.ok(!/\\ln/.test(q.t + q.s), q.id);
    if (q.t.includes('<svg')) assert.match(q.t, /aria-label="/, q.id);
  }
});
