// Omgång 158: frågor om antal sätt, ordningar och riktningar har rätt preposition.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
test('”På hur många sätt kan”, ”I hur många ordningar kan” och ”Åt vilket håll”', () => {
  const fel = [];
  for (const f of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
    const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w);
    for (const q of Object.values(w).find(Array.isArray)) {
      if (q.historisk) continue;
      const text = [q.t, q.ledtrad, ...(q.spelDelar || []).flatMap((d) => [d.t, d.fraga, d.ledtrad])].filter(Boolean).join(' ').replace(/<svg[\s\S]*?<\/svg>/g, ' ');
      if (/(?<!På |I |på |i )[Hh]ur många (olika )?(sätt|ordningar) kan (?!man som mest se)/.test(text) || /Vilket håll (går|pekar|rör|vrider)/.test(text)) fel.push(`${f} ${q.id}`);
    }
  }
  assert.deepEqual(fel, []);
});
