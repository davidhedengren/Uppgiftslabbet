// Omgång 339: i triangelfacit bestäms varje vinkel innan den sätts in i en uträkning.
const test = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), path = require('path');
const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', 'uppgiftermato1.js'), 'utf8'))(w);
const Q = new Map(Object.values(w).find(Array.isArray).map(q => [q.id, q]));
const S = g => Math.sin(g * Math.PI / 180), A = x => Math.asin(x) * 180 / Math.PI;
const EXAKT = {
  '4.533': 60 * 60 * S(75) * S(55) / S(50) / 2, '4.535': 36 * S(75) / (S(45) + S(60) + S(75)),
  '4.538': 35 * S(180 - 30 - A(5 / 7)), '4.539': (40 / (2 + S(40) / S(70))) ** 2 * S(40) / 2,
  '4.540': 30 * S(115) / S(25) * S(40), '4.541': 10 * S(80) / S(40) * S(60) / S(100),
  '4.543': 10 * S(180 - 35 - (180 - A(1.4 * S(35)))) / S(35), '4.544': 130 - A(S(50) / 2),
  '4.547': 2 * S(80) / (1 - S(80)), '4.548': Math.sqrt(120 * S(35) / S(70) / S(75)), '4.556': Math.sqrt(57) - 6,
};
test('svaren stämmer med exakta värden och står i facit', () => {
  for (const [id, v] of Object.entries(EXAKT)) {
    const q = Q.get(id); assert.ok(Math.abs(q['rättSvar'] - v) < 1e-6, id);
    const tal = v.toFixed(id === '4.544' ? 1 : 2).replace('.', '{,}');
    const svar = q.s.split('<strong>Svar:</strong>')[1].replace(',', '{,}').replace('{{,}}', '{,}');
    assert.ok(svar.includes(tal), id + ' ' + tal); assert.ok(q.s.split('Svar:')[0].includes(tal), id);
  }
});
test('ingen uträkning använder sin C, sin B eller B utan att vinkeln först har ett värde', () => {
  for (const id of ['4.533', '4.538', '4.540', '4.541', '4.543', '4.544', '4.548'])
    for (const m of Q.get(id).s.matchAll(/\\\[([\s\S]*?)\\\]/g)) assert.doesNotMatch(m[1].split('=').slice(1).join('='), /\\sin [BC]|-B|-A/, id);
});
test('Ma3c skriver invers cosinus på samma sätt överallt', () => { for (const q of Q.values()) assert.doesNotMatch(q.s || '', /\\arccos/, q.id); });
