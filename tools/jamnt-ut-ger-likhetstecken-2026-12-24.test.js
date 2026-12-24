// Kvalitetslyftet omgång 227: ”=” när uträkningen går jämnt ut, och sista siffran följer av de tal som står i uträkningen.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const FIL = { fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', mato1: 'uppgiftermato1' };
const bank = Object.fromEntries(Object.entries(FIL).map(([kurs, fil]) => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', `${fil}.js`), 'utf8'))(w);
  return [kurs, Object.fromEntries(Object.values(w).find(Array.isArray).map((q) => [q.id, q]))];
}));

test('Uträkningar som går jämnt ut har likhetstecken', () => {
  let kurs = '';
  let antal = 0;
  for (const rad of fs.readFileSync(path.join(__dirname, 'jamnt-ut-ger-likhetstecken-2026-12-24.txt'), 'utf8').split(/\r?\n/)) {
    if (rad.startsWith('# ')) { kurs = rad.slice(2).trim(); continue; }
    if (!rad.trim()) continue;
    const [id, led] = rad.split(' | ');
    const i = led.lastIndexOf('\\approx');
    for (const s of [bank[kurs][id].s, ...(bank[kurs][id].spelDelar || []).map((d) => d.s || '')]) assert.ok(!s.includes(led), `${kurs} ${id}: ${led}`);
    assert.ok(bank[kurs][id].s.includes(`${led.slice(0, i)}=${led.slice(i + 7)}`), `${kurs} ${id}`);
    antal += 1;
  }
  assert.equal(antal, 61);
});

test('Sista siffran följer av talen i uträkningen', () => {
  assert.match(bank.fy1['3.62'].s, /88\{,\}88-77\{,\}76/);
  assert.match(bank.fy1['5.639'].s, /24,0 − 15,555 = 8,445 m/);
  assert.match(bank.fy2['4.60'].s, /1\{,\}9865\\cdot10\^\{-25\}/);
  assert.match(bank.ma1['3.612'].s, /1\{,\}0297-1\\approx3\{,\}0/);
  assert.match(bank.mato1['2.1855'].s, /4\{,\}006779-3\{,\}993234/);
  assert.ok(Math.abs(2.001 ** 2.001 - 4.006779) < 5e-7 && Math.abs(1.999 ** 1.999 - 3.993234) < 5e-7);
});
