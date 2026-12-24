// Kvalitetslyftet omgång 258: facit säger vad som gäller i stället för "enligt uppgiften" och "frågans regel".
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const bank = fil => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', fil + '.js'), 'utf8'))(w);
  return Object.values(w).find(Array.isArray).filter(q => !q.historisk);
};
const BANKER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];

test('facit hänvisar inte till uppgiftens modell eller frågans regel', () => {
  const fel = [];
  for (const fil of BANKER) for (const q of bank(fil)) for (const x of [q, ...(q.spelDelar || [])]) {
    const s = (x.s || '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]*>/g, ' ');
    const m = s.match(/enligt (?:frågan|uppgiften)|(?:frågan|uppgiften) (?:anger|antar|ber)(?!\p{L})|(?:frågans|uppgiftens) (?:regel|uppskattning|modell|alternativ|antagande|förenklad|vätske|parallellogram)/iu);
    if (m) fel.push(`${fil} ${q.id}${x === q ? '' : x.etikett}: ${m[0]}`);
  }
  assert.deepEqual(fel, []);
});
