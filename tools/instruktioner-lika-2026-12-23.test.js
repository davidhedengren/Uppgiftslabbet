// Omgång 175: svarsinstruktionerna använder samma ord för fälten och avrundningen.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
test('Instruktionerna säger svarsfält och var sitt fält, aldrig ruta eller varsitt', () => {
  const fel = [];
  for (const f of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
    const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w);
    for (const q of Object.values(w).find(Array.isArray)) {
      if (q.historisk) continue;
      for (const d of [q, ...(q.spelDelar || [])]) {
        if (/varsitt|i varje ruta|svarsruta|till närmaste|till hela s\.|decimals noggrannhet|decimaler i a\.| i a till/.test(d.kgInstruktion || '')) fel.push(`${f} ${q.id}${d.etikett || ''}: ${d.kgInstruktion}`);
      }
    }
  }
  assert.deepEqual(fel, []);
});
