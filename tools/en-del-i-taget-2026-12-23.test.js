'use strict';
// Omgång 112: en del som visas ensam talar om ett uttryck eller en ekvation, och säger vad den syftar på.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const las = (fil) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w); return Object.values(w)[0].filter((q) => !q.historisk); };
const fraga = (q, d) => String(d.t || (q.spelIntro || '') + (d.fraga || '')).replace(/<[^>]+>/g, ' ');

for (const b of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) test(b + ': en del i taget', () => {
  for (const q of las(b)) for (const d of q.spelDelar || []) {
    assert.doesNotMatch(fraga(q, d), /(?:Lös|Förenkla|Beräkna|Utveckla|Derivera|Faktorisera|Bestäm) (?:ekvationerna|uttrycken|följande uttryck|integralerna|gränsvärdena|olikheterna)\b/, `${b} ${q.id} ${d.etikett}`);
    assert.doesNotMatch(fraga(q, d), /samma avstånd nu/, `${b} ${q.id} ${d.etikett}`);
  }
});
test('t i t-tröja är ingen variabel', () => {
  for (const b of ['uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) for (const q of las(b)) assert.doesNotMatch(q.t + q.s, /\\\(t\\\)-(?:tröj|shirt)/i, b + ' ' + q.id);
});
