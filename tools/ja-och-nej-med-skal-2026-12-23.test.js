// Omgång 160: svarsraden säger varför svaret är ja eller nej. Undantag: snabba listor där varje del är en ren ja/nej-kontroll.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const bank = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter((q) => !q.historisk); };
const LISTOR = ['uppgifterma1 0.109', 'uppgifterma1 2.165', 'uppgiftermatf1 4.46'];
test('Ingen svarsrad är bara ja eller nej', () => {
  const fel = [];
  for (const f of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) for (const q of bank(f)) {
    if (/Svar:<\/strong>\s*(Ja|Nej)\.?\s*<\/p>/.test([q.s, ...(q.spelDelar || []).map((d) => d.s)].join('')) && !LISTOR.includes(`${f} ${q.id}`)) fel.push(`${f} ${q.id}`);
  }
  assert.deepEqual(fel, []);
});
