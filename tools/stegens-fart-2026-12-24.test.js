// Kvalitetslyftet omgång 234: en stege som glider rör sig i rimlig fart, och svaren stämmer med talen i frågan.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const w = {};
new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgiftermatf1.js'), 'utf8'))(w);
const BANK = Object.values(w).find(Array.isArray);
const kort = id => BANK.find(q => q.id === id);
const text = q => q.t.replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]*>/g, ' ');

test('stegar glider med högst 1 m/s', () => {
  let antal = 0;
  for (const q of BANK) {
    if (q.historisk || q.omr !== 'forandringshastigheter' || !/\bstege/i.test(text(q))) continue;
    for (const m of text(q).matchAll(/([\d,]+)\s*m\/s/g)) {
      antal++;
      assert.ok(Number(m[1].replace(',', '.')) <= 1, `${q.id}: ${m[0]}`);
    }
  }
  assert.ok(antal >= 6);
});

test('svaren följer av talen', () => {
  assert.ok(Math.abs(kort('3.309').rättSvar - -(3 * 1.0) / 4) < 1e-12);
  assert.match(kort('3.309').t, />1,0 m\/s</);
  assert.ok(Math.abs(kort('3.244').rättSvar - -(0.5 / 13) / (5 / 13)) < 1e-12);
  const y = 1.8 * 0.82 / 0.76;
  assert.ok(Math.abs(kort('3.310').rättSvar - Math.hypot(1.8, y)) < 1e-9);
});
