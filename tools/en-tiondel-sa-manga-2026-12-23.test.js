// Omgång 75: "tio gånger färre/kortare" sägs som "en tiondel så många/lång". Frågorna "Hur många gånger …?" får stå.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

test('inga påståenden med "gånger färre/kortare", och kommentarer börjar med förklaringen', () => {
  const fel = [];
  for (const b of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
    const w = {};
    new Function('window', fs.readFileSync(path.join(__dirname, '..', b + '.js'), 'utf8'))(w);
    const ga = (o, id) => {
      for (const [n, v] of Object.entries(o)) {
        if (typeof v === 'string') {
          if (/^(t|s|fraga|txt|kommentar|rättSvar)$/.test(n) && /(?<!Hur många )gånger (färre|kortare)\b/i.test(v)) fel.push(`${b} ${id} ${n}`);
          if (n === 'kommentar' && /^Rätt\. /.test(v)) fel.push(`${b} ${id} "Rätt."`);
        } else if (v && typeof v === 'object') ga(v, id);
      }
    };
    for (const q of Object.values(w)[0]) ga(q, q.id);
  }
  assert.deepEqual([...new Set(fel)], []);
});
