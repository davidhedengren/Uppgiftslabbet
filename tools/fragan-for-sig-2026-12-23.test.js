// Omgång 161: frågan står i en egen mening, inte efter en bisats som börjar med "Om".
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const bank = (f) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray).filter((q) => !q.historisk); };
test('Ingen fråga har formen "Om ..., bestäm/hur/vilken ..."', () => {
  const fel = [];
  for (const f of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) for (const q of bank(f)) {
    const t = (q.t || '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
    if (/(^|\. )Om [^.?]*, (bestäm|beräkna|visa|avgör|ange|hur|vilke[tn]|vad)[^.?]*/.test(t)) fel.push(`${f} ${q.id}`);
  }
  assert.deepEqual(fel, []);
});
