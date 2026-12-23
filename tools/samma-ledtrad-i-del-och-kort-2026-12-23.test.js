'use strict';
// Omgång 116: varje del i en samlad ledtråd ställer en fråga, och riktningar "räknas som positiva".
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const las = (fil) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w); return Object.values(w)[0].filter((q) => !q.historisk); };

for (const b of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
  test(b + ': varje del i ledtråden frågar något', () => {
    for (const q of las(b)) for (const [i, bit] of (q.ledtrad || '').split(/<strong>[a-h]\)<\/strong>/).slice(1).entries()) assert.match(bit, /\?/, `${b} ${q.id} ${'abcdefgh'[i]}`);
  });
  test(b + ': räknas som positiv', () => {
    for (const q of las(b)) assert.doesNotMatch(JSON.stringify([q.t, q.s, q.ledtrad, q.spelIntro, q.kgInstruktion, q.spelDelar || [], q.alternativ || []]), /räknas (?:positiv|negativ)/, `${b} ${q.id}`);
  });
}
