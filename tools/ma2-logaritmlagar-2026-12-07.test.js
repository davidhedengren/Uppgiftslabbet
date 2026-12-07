// Ma2 logaritmlagar, påfyllnad 2026-12-07. Logg: agent/MA2_LOGARITMLAGAR_2026-12-07.md
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const vm = require('vm');

const c = {window: {}};
vm.runInNewContext(fs.readFileSync('uppgifterma2.js', 'utf8'), c);
const bank = c.window.BANKMA2;
const nya = bank.filter((q) => q.tillagd === 'ma2 logaritmlagar 2026-12-07');
const id = (x) => nya.find((q) => q.id === x);

test('35 kort 2.1291–2.1325, nivå 1/2/3 = 12/18/5, tre delmoment', () => {
  assert.strictEqual(nya.length, 35);
  assert.strictEqual(nya[0].id, '2.1291');
  assert.strictEqual(nya.at(-1).id, '2.1325');
  assert.ok(nya.every((q) => q.omr === 'logaritmlagar' && q.kap === 2 && JSON.stringify(q.kurs) === '["2b","2c"]'));
  const niv = [1, 2, 3].map((n) => nya.filter((q) => q.traningsniva === n).length);
  assert.strictEqual(JSON.stringify(niv), JSON.stringify([12, 18, 5]));
  const fam = ['Förenkla med logaritmlagarna', 'Lösa logaritmekvationer', 'Tillämpa logaritmlagarna']
    .map((f) => nya.filter((q) => q.familj === f).length);
  assert.strictEqual(JSON.stringify(fam), JSON.stringify([12, 10, 13]));
});

test('svar stämmer (räknat om)', () => {
  const lg = Math.log10;
  assert.ok(Math.abs(lg(500) + lg(2) - id('2.1294').rättSvar) < 1e-12);
  assert.ok(Math.abs(lg(0.5) + lg(20) - id('2.1297').rättSvar) < 1e-12);
  assert.ok(Math.abs(lg(8) + 3 * lg(5) - id('2.1298').rättSvar) < 1e-12);
  for (const [i, f] of [['2.1306', (x) => lg(x) + lg(5) - 2], ['2.1307', (x) => lg(4 * x) - lg(2) - 2],
    ['2.1308', (x) => lg(x) + lg(4 * x) - 2], ['2.1310', (x) => lg(x + 2) + lg(x - 1) - 1],
    ['2.1311', (x) => lg(x + 6) - lg(x - 3) - 1], ['2.1312', (x) => 2 * lg(x - 1) - lg(x + 11)]]) {
    assert.ok(Math.abs(f(id(i).rättSvar)) < 1e-12, i);
  }
  assert.ok(Math.abs(id('2.1315').rättSvar - lg(3.5)) < 0.0005);
  assert.ok(Math.abs(id('2.1317').rättSvar - lg(300)) < 0.01);
  assert.strictEqual(id('2.1300').svarFormat, 'en_logaritm');
  assert.strictEqual(id('2.1318').rättSvar, '2a+b');
});

test('regler: facitmall, inga förbjudna ord, pq-formeln, figurer har etikett', () => {
  for (const q of nya) {
    assert.match(q.s, /facit-svar/, q.id);
    assert.match(q.s, /facit-rubrik">[^<]*\\\(/, q.id);
    const txt = q.t.replace(/<svg[\s\S]*?<\/svg>/g, '') + q.ledtrad;
    assert.ok(!/\b(alltså|ungefär|vågrät|lodrät|Avrunda)\b|Svara exakt|Använd GeoGebra/.test(txt), q.id);
    assert.ok(!/abc-formel|4ac/.test(q.s), q.id);
    if (q.t.includes('<svg')) assert.match(q.t, /aria-label="/, q.id);
  }
});
