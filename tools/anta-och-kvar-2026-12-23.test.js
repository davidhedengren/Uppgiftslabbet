// Omgång 71: "Anta", inte "Antag", och inga formler mitt i en enhet.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const FALT = ['t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion'];

for (const b of ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2']) {
  test(b, () => {
    const w = {};
    new Function('window', fs.readFileSync(path.join(__dirname, '..', b + '.js'), 'utf8'))(w);
    const antag = [], enhet = [];
    const ga = (o, id) => {
      for (const f of FALT) if (typeof o[f] === 'string') {
        if (/(?<!\p{L})antag(?!\p{L})/iu.test(o[f])) antag.push(`${id} ${f}`);
        if (/\d °\\\([A-Z]/.test(o[f])) enhet.push(`${id} ${f}`);
      }
      for (const l of ['alternativ', 'spelDelar']) for (const d of o[l] || []) if (d && typeof d === 'object') ga(d, id);
    };
    for (const q of Object.values(w)[0]) ga(q, q.id);
    assert.deepEqual(antag, []);
    assert.deepEqual(enhet, []);
  });
}
