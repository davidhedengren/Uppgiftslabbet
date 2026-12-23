'use strict';
// Omgång 113: svarsraden börjar med stor bokstav, och den som "har sprungit" s(t) meter har inte sprungit något vid start.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const las = (fil) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w); return Object.values(w)[0].filter((q) => !q.historisk); };
const ENHET = /^(?:gray|sievert|becquerel|km|cm|mm|kg|uud|udd|mol|min|ms|ml|kr)$/;

for (const b of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) test(b + ': svarsraden börjar med stor bokstav', () => {
  for (const q of las(b)) for (const s of [q.s, ...(q.spelDelar || []).map((d) => d.s)]) {
    for (const m of String(s || '').matchAll(/<strong>Svar:<\/strong>[ \u00a0]*([a-zåäö]{2,})(?![a-zåäöA-Z/³²])/g)) assert.match(m[1], ENHET, `${b} ${q.id}`);
    assert.doesNotMatch(String(s || ''), /facit-rubrik">(?:Och|Eller|Samt)\b/, `${b} ${q.id}`);
  }
});
test('sträckan sedan start är 0 vid t=0', () => {
  for (const q of las('uppgiftermato1')) assert.doesNotMatch(q.t, /har (?:åkt|cyklat|sprungit|kört|gått) \\\(s\(t\)=[^)]*\+\d+\\\)/, q.id);
});
test('ett avrundat värde står efter ≈ i fysikkorten', () => {
  const rad = { uppgifter: { '3.30': '\\approx496{,}1', '4.244': '\\approx50\\ ', '4.731': '\\approx2{,}4', '5.110': '\\approx8{,}90\\ ', '5.564': '\\approx17\\,751', '5.599': '\\approx450' }, uppgifter2: { '2.99': '\\approx73{,}0' } };
  for (const b in rad) for (const q of las(b)) if (rad[b][q.id]) assert.ok(q.s.includes(rad[b][q.id]), q.id);
});
