// Kvalitetslyftet omgång 238: meningen om magnituder står bara där den behövs, och tre värden är rimliga.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const bank = fil => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter(q => !q.historisk);
};
const FY2 = bank('uppgifter2.js');
const MENING = /Magnituderna gäller all strålning från stjärn(?:an|orna)[^.<]*\./g;
const ren = s => (s || '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' ');

test('delfrågor utan magnituder har inte meningen', () => {
  const fel = [];
  let antal = 0;
  for (const q of FY2) for (const d of q.spelDelar || []) {
    const t = ren(d.t);
    if (!t.match(MENING)) continue;
    antal++;
    if (!/magnitud/i.test(t.replace(MENING, '') + ren(d.s))) fel.push(q.id + d.etikett);
  }
  assert.ok(antal > 5);
  assert.deepEqual(fel, []);
});

test('två stjärnor: "från stjärnorna"', () => {
  for (const id of ['5.35', '5.36', '5.37', '5.363']) {
    assert.match(FY2.find(q => q.id === id).t, /Magnituderna gäller all strålning från stjärnorna\./, id);
  }
});

test('svaren följer av de rimliga värdena', () => {
  const q = FY2.find(x => x.id === '3.312');
  assert.match(q.t, /1,2 mT/);
  assert.ok(Math.abs(q.rättSvar / (1.602e-19 * 3e6 * 1.2e-3) - 1) < 1e-9);
  const g = bank('uppgiftermato2.js').find(x => x.id === '3.529');
  const T = (60 / (5.67e-8 * 2.0e-5)) ** 0.25;
  assert.ok(T > 2000 && T < 3400);
  assert.ok(Math.abs(g.rättSvar - T / 240 * 0.1) < 1e-9);
  assert.match(g.s, /cirka 1,1 K\/s\./);
});
