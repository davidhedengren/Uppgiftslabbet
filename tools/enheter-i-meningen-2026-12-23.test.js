// Omgång 163: enheterna till en funktion skrivs ut i meningen, inte som "(meter, sekunder)" efter formeln.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const bank = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter((q) => !q.historisk); };
test('Inga enhetspar i parentes efter en formel', () => {
  const fel = [];
  for (const f of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) for (const q of bank(f)) {
    for (const t of [q.t, q.spelIntro, ...(q.spelDelar || []).map((d) => d.t)]) if (/\\\) \((meter|m\/s|m|cm), (sekunder|s|minuter|h)\)/.test(t || '')) fel.push(`${f} ${q.id}`);
  }
  assert.deepEqual([...new Set(fel)], []);
});
