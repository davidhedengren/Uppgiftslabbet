'use strict';
// Kvalitetslyftet omgång 321: tretton kort som ställde samma fråga om samma tal som ett annat kort har fått egna tal.
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const FIL = { fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', ma3c: 'uppgiftermato1', ma4: 'uppgiftermato2' };
const BANK = Object.fromEntries(Object.entries(FIL).map(([kurs, fil]) => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', `${fil}.js`), 'utf8'))(w);
  return [kurs, new Map(Object.values(w).find(Array.isArray).map((q) => [q.id, q]))];
}));
const ren = (h) => String(h || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\{,\}/g, ',')
  .replace(/\\,|\u00a0/g, ' ').replace(/(\d) (?=\d{3}(?!\d))/g, '$1').replace(/\s+/g, ' ');
const tal = (q) => [...new Set(ren(q.t).replace(/\\[a-z]+/gi, ' ').match(/\d+(?:,\d+)?/g) || [])].sort().join(' ');
const nara = (a, b, tol = 1e-6) => assert.ok(Math.abs(a - b) <= tol, `${a} skiljer sig från ${b}`);

test('paren har inte samma tal', () => {
  for (const [kurs, a, b] of [['fy1', '4.8', '4.1179'], ['fy2', '2.310', '2.515'], ['ma1', '1.478', '1.1027'], ['ma1', '3.101', '6.109'], ['ma1', '2.649', '2.711'],
    ['matf1', '2.563', '2.529'], ['ma3c', '2.225', '2.1127'], ['ma3c', '3.389', '3.413'], ['ma3c', '2.612', '2.725'], ['ma3c', '2.598', '2.741'], ['ma3c', '2.1376', '2.143'],
    ['ma3c', '1.1174', '3.1347'], ['ma4', '3.19', '3.506']]) assert.notEqual(tal(BANK[kurs].get(a)), tal(BANK[kurs].get(b)), `${kurs} ${a} och ${b}`);
});

test('svaren räknas om', () => {
  const R = (kurs, id) => BANK[kurs].get(id).rättSvar;
  nara(R('fy1', '4.1179'), 1 / (1 / 60 + 1 / 30));
  nara(R('fy2', '2.515'), 100 * 0.010 * 9.82 / (2 * Math.PI * 0.30) ** 2);
  nara(R('ma1', '1.1027'), (45 / 3 - 45 / 5) / 2);
  nara(R('ma1', '6.109'), (180 - 153) / 180 * 100);
  nara(R('ma1', '2.711'), 90 - 3 * 4);
  nara(R('matf1', '2.529'), (5 + 6) % 8);
  nara(R('ma3c', '2.1127'), (6.51 - 5.51) / 0.2);
  nara(2 * R('ma3c', '2.725') * 3, 30);
  nara(2 * R('ma3c', '2.741'), -14);
  nara(2 * 4 + R('ma3c', '2.143'), 3);
  nara(R('ma4', '3.506'), 0.3 ** 2);
  const storst = (f, b) => { let m = -Infinity; for (let i = 0; i <= 12000; i++) m = Math.max(m, f(b * i / 12000)); return m; };
  nara(R('ma3c', '3.1347'), storst((x) => x * (12 - 4 * x), 3));
  const [uttryck, volym] = R('ma3c', '3.413');
  nara(volym, storst(new Function('x', `return ${uttryck}`), 12));
  assert.match(ren(BANK.ma3c.get('3.413').t), /45 cm × 24 cm/);
});

test('svarsraden i facit har det nya svaret', () => {
  for (const [kurs, id, rad] of [['fy1', '4.1179', '20 N/m.'], ['fy2', '2.515', 'Amplituden är 2,8 cm.'], ['ma1', '1.1027', '3 km/h.'], ['ma1', '6.109', 'Förbrukningen har minskat med 15 %.'],
    ['ma1', '2.711', '78.'], ['matf1', '2.529', 'Resten är 3.'], ['ma3c', '2.1127', "\\(f'(3)\\approx5\\)."], ['ma3c', '3.413', '2450 cm³'], ['ma3c', '2.725', '\\(a=5\\)'], ['ma3c', '2.741', '\\(x=-7\\)'],
    ['ma3c', '2.143', '\\(a=-5\\)'], ['ma3c', '3.1347', 'Den största arean är 9 areaenheter.'], ['ma4', '3.506', '\\(P(X\\le0,3)=0,09\\)']]) {
    assert.ok(ren(BANK[kurs].get(id).s).trim().endsWith(`Svar: ${rad}`) || ren(BANK[kurs].get(id).s).replace(/\s+/g, ' ').trim().endsWith(rad), `${kurs} ${id}: ${ren(BANK[kurs].get(id).s).slice(-60)}`);
  }
});
