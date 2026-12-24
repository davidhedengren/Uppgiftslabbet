// Omgång 166: flervalskort ber inte om en motivering som eleven inte kan skriva. SGD/MGM skrivs lika.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const bank = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter((q) => !q.historisk); };
const ren = (x) => (x || '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]+>/g, ' ');
test('Ett flervalskort säger inte Motivera eller Förklara', () => {
  // Ma1 3.461 är ett pilotkort vars lydelse är låst i kvalitetslyft-pilot-2026-12-16.
  const fel = [];
  for (const f of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) for (const q of bank(f)) {
    if (f + q.id !== 'uppgifterma13.461' && q.alternativ && !q.spelDelar && /(?:^|[.?!]\s+)(?:Motivera|Förklara)/.test(ren(q.t).trim())) fel.push(`${f} ${q.id}`);
  }
  assert.deepEqual(fel, []);
});
test('Matf1 skriver SGD och MGM med versaler och säger summatecken', () => {
  const fel = bank('uppgiftermatf1').filter((q) => /\\(?:mathrm|operatorname)\{(?:sgd|mgm)\}|\b(?:sgd|mgm)\b|sigma-notation/i.test([q.t, q.s, q.ledtrad, q.kgInstruktion].map((x) => ren(x).replace(/SGD|MGM/g, '')).join(' '))).map((q) => q.id);
  assert.deepEqual(fel, []);
});
