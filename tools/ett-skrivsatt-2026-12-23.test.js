'use strict';
/* Omgång 121: "2:3" utan mellanslag mellan tal, \(f'(x)\) utan tomrum, och rättSvar som inte är avrundat till heltal. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const BANKER = { fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2' };
const FALT = new Set(['t', 's', 'ledtrad', 'fraga', 'spelIntro', 'txt', 'kommentar', 'kgInstruktion']);
const bank = kurs => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', BANKER[kurs] + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const texter = (o, nyckel, ut) => {
  if (typeof o === 'string') { if (FALT.has(nyckel)) ut.push(o.replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, '¦')); }
  else if (Array.isArray(o)) o.forEach(x => texter(x, nyckel, ut));
  else if (o && typeof o === 'object') for (const k in o) texter(o[k], k, ut);
  return ut;
};
for (const kurs of Object.keys(BANKER)) {
  test(`${kurs}: förhållanden och derivator skrivs på ett sätt`, () => {
    for (const q of bank(kurs)) for (const h of texter(q, '', [])) {
      assert.doesNotMatch(h, /\d[ \u00a0]:[ \u00a0]\d/, q.id);
      assert.ok(!h.includes("\\,'"), q.id);
      assert.doesNotMatch(h, /derivatatermer|möter vågtopp vågtopp|[Vv]ar var /, q.id);
    }
  });
}
test('Fy1 2.308 b och Fy2 5.382 har det oavrundade värdet', () => {
  assert.ok(Math.abs(bank('fy1').find(q => q.id === '2.308').rättSvar[1] - 3e8 / (2 * Math.PI * 4200)) < 1);
  assert.ok(Math.abs(bank('fy2').find(q => q.id === '5.382').rättSvar - Math.sqrt(0.25 ** 3 / 0.5) * 365) < 0.02);
});
