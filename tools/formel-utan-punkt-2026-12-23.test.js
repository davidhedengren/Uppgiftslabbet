'use strict';
// Omgång 115: fristående formler i frågorna slutar utan punkt, och punkter och sidor (A, B, AB) som är
// matematik i frågan är det också i lösningen.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const las = (fil) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w); return Object.values(w)[0].filter((q) => !q.historisk); };
const utanTaggar = (s) => (s || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ');

for (const b of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) test(b + ': frågornas formler slutar utan punkt', () => {
  for (const q of las(b)) for (const s of [q.t, q.spelIntro, ...(q.spelDelar || []).flatMap((d) => [d.t, d.fraga])]) {
    for (const m of (s || '').matchAll(/\\\[([\s\S]*?)\\\]/g)) assert.doesNotMatch(m[1].trim(), /(?<!\.\.)(?<!\\ldots)(?<!\\right)\.$/, `${b} ${q.id}`);
  }
});

for (const b of ['uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) test(b + ': punktnamn är matematik även i lösningen', () => {
  for (const q of las(b)) {
    const namn = [...(q.t || '').matchAll(/\\\(([A-Z]{1,4})\\\)/g)].map((m) => m[1]);
    const text = utanTaggar(q.s).replace(/\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]/g, '¤');
    for (const n of namn) assert.doesNotMatch(text, new RegExp(`(?:från|till|punkten|vinkeln|sidan|vid|emot) ${n} `, 'u'), `${b} ${q.id} ${n}`);
  }
});

test('de fyra språkfelen är rättade', () => {
  const allt = ['uppgifter2', 'uppgifterma1', 'uppgiftermato2'].map((b) => JSON.stringify(las(b))).join('');
  assert.doesNotMatch(allt, /labbbänk|en sken|ett hjärter|efter en kvarts varv/);
});
