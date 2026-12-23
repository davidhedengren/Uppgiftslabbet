// Felrapporter Ma3 2026-12-07 14:55. Logg: agent/FELRAPPORTER_2026-12-07_1455.md
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const vm = require('vm');

const c = {window: {}};
vm.runInNewContext(fs.readFileSync('uppgiftermato1.js', 'utf8'), c);
const bank = Object.values(c.window).find((v) => Array.isArray(v) && v.length > 100);
const id = (x) => bank.find((q) => q.id === x);
const texter = (q) => [q.t, q.spelIntro, q.ledtrad, ...(q.spelDelar || []).flatMap((d) => [d.t, d.fraga, d.ledtrad])].filter(Boolean);
const utanSvg = (t) => t.replace(/<svg[\s\S]*?<\/svg>/g, '');

test('inga ”Funktionen (f) ges av” eller ”Tangenten dras vid” kvar (1.65, 1.54)', () => {
  for (const q of bank) for (const t of texter(q)) {
    assert.ok(!/Funktionen (\\\(\w\\\) )?ges av/.test(t), q.id);
    assert.ok(!/Tangenten dras vid/.test(t), q.id);
  }
});

test('”Förenkla eller faktorisera” borta, a) börjar med Förenkla (1.51)', () => {
  for (const q of bank) for (const t of texter(q)) assert.ok(!t.includes('Förenkla eller faktorisera'), q.id);
  for (const x of ['1.36', '1.46', '1.51']) {
    assert.match(id(x).t, /^<p>a\) Förenkla \\\(/, x);
    assert.match(id(x).spelDelar[0].t, /Förenkla \\\(/, x);
    for (const d of id(x).spelDelar) assert.ok(!/exponenter/.test(d.ledtrad), x + d.etikett);
  }
  assert.strictEqual(JSON.stringify(id('1.51').rättSvar), JSON.stringify(['2x^2+2x-12', '(x+1)(x+3)', '2(x-2)(x+3)']));
});

test('intervallhalveringen borttagen (1.31, 1.91, 1.96)', () => {
  for (const x of ['1.31', '1.91', '1.96']) assert.strictEqual(id(x), undefined, x);
  for (const q of bank) for (const t of texter(q)) assert.ok(!/intervallhalvering|Halvera intervallet/i.test(t), q.id);
  assert.strictEqual(JSON.parse(fs.readFileSync('agent/BORTTAGNA_INTERVALLHALVERING_2026-12-07.json', 'utf8')).length, 3);
});

test('1.49: ny figur, ledtråd om sekanten och facit med formel', () => {
  const q = id('1.49');
  assert.match(q.t, /<svg/);
  assert.match(q.ledtrad, /från \\\(A\\\) till \\\(B\\\)/);
  assert.match(q.s, /facit-rubrik">Sekantens lutning: \\\(k=/);
  assert.match(q.s, /facit-svar/);
});

test('ledtrådar som inte passade uppgiften är bytta', () => {
  const fel = /^<p>(Tolka absolutbelopp som avstånd|Skriv modellen som|Definitionsmängden beskriver|Skriv situationens kvot|Placera vinkeln i rätt kvadrant|Kontrollera först att alla exponenter|Bestäm tangentpunkten)/;
  const kontroll = {'1.15': 'abcd', '1.93': 'abc', '1.98': 'abc', '2.56': 'abcd', '2.80': 'ab', '2.204': 'ab', '2.220': 'ab',
    '2.03': 'ab', '4.01': 'abc', '4.209': 'ab', '4.212': 'ab', '4.215': 'ab'};
  for (const [x, et] of Object.entries(kontroll)) for (const e of et) {
    const d = id(x).spelDelar.find((d) => d.etikett === e);
    assert.ok(!fel.test(d.ledtrad), x + e);
  }
  for (const x of ['1.70', '1.83', '1.135', '1.153', '1.184', '1.192', '1.205', '1.209', '1.211', '1.212', '1.214', '1.256',
    '1.277', '1.414', '1.415', '2.03', '2.21', '2.39', '2.43', '2.57', '2.201', '2.208', '2.257']) {
    assert.ok(!fel.test(id(x).ledtrad) && !/^<p>(Prova först direkt insättning|Derivera funktionen först)/.test(id(x).ledtrad), x);
  }
});

test('inga ”vågrät/lodrät” i Ma3:s texter och ledtrådar', () => {
  for (const q of bank) for (const t of texter(q)) assert.ok(!/[vV]ågrät|[lL]odrät/.test(utanSvg(t)), q.id);
});
