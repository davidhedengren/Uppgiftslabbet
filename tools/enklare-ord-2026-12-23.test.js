// Omgång 68: enklare ord i frågor, facit och ledtrådar.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const BANKER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const FALT = ['t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion'];

test('befinner sig, utgör och avser används inte', () => {
  const fel = [];
  for (const b of BANKER) {
    const w = {};
    new Function('window', fs.readFileSync(path.join(__dirname, '..', b + '.js'), 'utf8'))(w);
    const ga = (o, id) => {
      for (const f of FALT) if (typeof o[f] === 'string') {
        const s = o[f].replace(/<svg[\s\S]*?<\/svg>/g, ' ');
        const m = s.match(/(?<!\p{L})(?:befinn(?:er|a) sig|utgör(?:s|a)?|avser)(?!\p{L})/u);
        if (m) fel.push(`${b} ${id} ${f}: ${m[0]}`);
      }
      for (const a of ['alternativ', 'spelDelar']) for (const d of o[a] || []) if (d && typeof d === 'object') ga(d, id);
    };
    for (const q of Object.values(w)[0]) ga(q, q.id);
  }
  assert.deepEqual(fel, []);
});
